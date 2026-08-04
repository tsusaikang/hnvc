#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hnvc_archive_rescue.py
======================
hyundai-n-virtualcup.com 및 그 서브도메인에 대해 Wayback Machine에 보존된
원본 파일을 일괄 회수한다.

백엔드가 죽어(api/admin/upload = Cloudflare 522, assets = Cloudflare 1002)
사이트에서 사라진 사진·규정 PDF·차량 모드 파일·뉴스 데이터를,
대행사 협조 없이 지금 확보하기 위한 스크립트다.

- 파이썬 3.8+ 표준 라이브러리만 사용 (macOS 기본 python3로 바로 실행 가능)
- 중단 후 재실행하면 이미 받은 파일은 건너뛴다 (resume)
- Wayback의 `id_` 모드로 받아 배너/링크 재작성이 없는 **원본 바이트** 그대로 저장
- manifest.csv 에 URL·스냅샷 시각·저장 경로·크기·SHA-256 기록 (증적용)

사용법
------
    python3 hnvc_archive_rescue.py                      # 전체 회수
    python3 hnvc_archive_rescue.py --list               # 받지 않고 목록만 확인
    python3 hnvc_archive_rescue.py --only assets        # assets 서브도메인만
    python3 hnvc_archive_rescue.py --out ~/Desktop/hnvc # 저장 위치 지정
    python3 hnvc_archive_rescue.py --delay 1.0          # 요청 간격 늘리기

예상 결과 (2026-08-04 기준 조사값)
---------------------------------
    assets.hyundai-n-virtualcup.com   426 개
      ├ images/hnvc2025/              294 (월드파이널 사진)
      ├ images/adac2024/              129 (ADAC Sim Racing Expo 사진)
      ├ cars/AC_Hyundai_Elantra_n_tc_2024_v1.3.zip
      └ regulations/...Regulations_v1.pdf
    hyundai-n-virtualcup.com          160 개 (프런트엔드 빌드 전체 + 폰트 + 이미지)
    api.hyundai-n-virtualcup.com        2 개 (뉴스·배너 JSON 스냅샷)
                                     ─────
                                      588 개
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

# ─────────────────────────────────────────────────────────────────────────────
# 설정
# ─────────────────────────────────────────────────────────────────────────────

DOMAIN = "hyundai-n-virtualcup.com"
CDX_ENDPOINT = "http://web.archive.org/cdx/search/cdx"
WAYBACK_PREFIX = "https://web.archive.org/web/{ts}id_/{url}"

# 아카이브에 부담 주지 않기 위한 기본값. 급하지 않으면 그대로 두는 편이 안전하다.
DEFAULT_DELAY = 0.5      # 요청 사이 간격(초)
DEFAULT_RETRIES = 4      # 실패 시 재시도 횟수
DEFAULT_TIMEOUT = 120    # 소켓 타임아웃(초)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) hnvc-archive-rescue/1.0"

# 파일명으로 쓸 수 없는 문자
UNSAFE_CHARS = re.compile(r'[\x00-\x1f<>:"\\|?*]')


# ─────────────────────────────────────────────────────────────────────────────
# 유틸
# ─────────────────────────────────────────────────────────────────────────────

def log(msg: str) -> None:
    print(msg, flush=True)


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:,.1f} {unit}" if unit != "B" else f"{n:,} B"
        n /= 1024.0
    return f"{n:.1f} GB"


def _maybe_decompress(data: bytes, encoding: str) -> bytes:
    """
    Wayback의 id_ 모드는 캡처 당시의 응답 바이트를 그대로 준다.
    원본 서버가 gzip/brotli로 눌러 보냈던 JS·CSS·HTML·JSON은 눌린 채로 오므로 여기서 푼다.
    (이미지·PDF·ZIP은 애초에 압축 전송 대상이 아니라 영향 없음)
    """
    if not data:
        return data
    enc = (encoding or "").lower()

    if enc == "gzip" or data[:2] == b"\x1f\x8b":
        try:
            import gzip
            return gzip.decompress(data)
        except Exception:
            return data

    if enc == "deflate":
        try:
            import zlib
            return zlib.decompress(data)
        except Exception:
            try:
                import zlib
                return zlib.decompress(data, -zlib.MAX_WBITS)
            except Exception:
                return data

    if enc == "br":
        try:
            import brotli  # pip3 install brotli
            return brotli.decompress(data)
        except ImportError:
            log("  ! brotli 미설치 — 일부 파일이 압축된 채로 저장됩니다. "
                "pip3 install brotli 후 fix_compressed.py 를 실행하세요.")
        except Exception:
            pass
    return data


def http_get(url: str, timeout: int, retries: int, delay: float) -> bytes:
    """재시도 + 지수 백오프가 붙은 단순 GET. 압축 응답은 풀어서 반환."""
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return _maybe_decompress(
                    resp.read(), resp.headers.get("Content-Encoding", ""))
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}"
            # 404/403 은 재시도해도 의미 없음
            if e.code in (403, 404, 410):
                break
        except Exception as e:  # URLError, socket.timeout, http.client.* 등
            last_err = type(e).__name__
        if attempt < retries:
            backoff = delay * (2 ** (attempt - 1)) + 1.0
            time.sleep(backoff)
    raise RuntimeError(last_err or "unknown error")


# ─────────────────────────────────────────────────────────────────────────────
# 1단계: CDX 색인에서 회수 대상 목록 만들기
# ─────────────────────────────────────────────────────────────────────────────

def fetch_index(only: str | None, timeout: int, retries: int, delay: float) -> list[dict]:
    """
    Wayback CDX API에서 도메인 전체 스냅샷 목록을 받아,
    URL 하나당 '가장 최근의 성공(200) 스냅샷' 하나만 남긴다.
    """
    params = {
        "url": DOMAIN,
        "matchType": "domain",
        "fl": "original,timestamp,statuscode,mimetype,length",
        "filter": "statuscode:200",
        "output": "json",
        "limit": "200000",
    }
    query = urllib.parse.urlencode(params)
    log(f"[1/3] CDX 색인 조회 중 …  ({DOMAIN} 전체)")
    raw = http_get(f"{CDX_ENDPOINT}?{query}", timeout, retries, delay)

    rows = json.loads(raw.decode("utf-8", "replace"))
    if not rows:
        return []
    header, records = rows[0], rows[1:]
    idx = {name: i for i, name in enumerate(header)}

    best: dict[str, dict] = {}
    for r in records:
        original = r[idx["original"]]
        ts = r[idx["timestamp"]]
        host = urllib.parse.urlsplit(original).netloc.lower()

        if only and only.lower() not in host:
            continue

        prev = best.get(original)
        if prev is None or ts > prev["timestamp"]:
            best[original] = {
                "original": original,
                "timestamp": ts,
                "host": host,
                "mimetype": r[idx["mimetype"]] if "mimetype" in idx else "",
                "length": r[idx["length"]] if "length" in idx else "",
            }

    items = sorted(best.values(), key=lambda d: (d["host"], d["original"]))
    return items


# ─────────────────────────────────────────────────────────────────────────────
# 2단계: 저장 경로 계산
# ─────────────────────────────────────────────────────────────────────────────

def local_path(out_root: Path, original: str, mimetype: str = "") -> Path:
    """
    https://assets.hyundai-n-virtualcup.com/images/hnvc2025/DRB00001.jpg
      → <out>/assets.hyundai-n-virtualcup.com/images/hnvc2025/DRB00001.jpg

    - %20 등 퍼센트 인코딩은 사람이 읽을 수 있게 디코드
    - 쿼리스트링이 있으면 파일명 뒤에 안전하게 덧붙임
    - 경로 탈출(..) 차단
    """
    parts = urllib.parse.urlsplit(original)
    host = parts.netloc.lower()

    path = urllib.parse.unquote(parts.path)
    if not path or path.endswith("/"):
        path = path + "index.html"

    segments = []
    for seg in path.split("/"):
        if seg in ("", ".", ".."):
            continue
        seg = UNSAFE_CHARS.sub("_", seg).strip()
        segments.append(seg[:180] or "_")

    if not segments:
        segments = ["index.html"]

    if parts.query:
        q = UNSAFE_CHARS.sub("_", urllib.parse.unquote(parts.query))[:60]
        stem, dot, ext = segments[-1].partition(".")
        segments[-1] = f"{stem}__{q}{dot}{ext}" if dot else f"{stem}__{q}"

    # 확장자 없는 JSON/HTML 응답(예: /api/home?region=4)에는 확장자를 붙여 준다
    if "." not in segments[-1]:
        if "json" in mimetype:
            segments[-1] += ".json"
        elif "html" in mimetype:
            segments[-1] += ".html"

    target = out_root.joinpath(host, *segments)

    # 최종 안전장치: out_root 밖으로 나가지 못하게
    try:
        target.resolve().relative_to(out_root.resolve())
    except ValueError:
        target = out_root / host / "_unsafe" / hashlib.sha1(
            original.encode()).hexdigest()
    return target


# ─────────────────────────────────────────────────────────────────────────────
# 3단계: 내려받기
# ─────────────────────────────────────────────────────────────────────────────

def download_all(items: list[dict], out_root: Path, delay: float,
                 retries: int, timeout: int) -> list[dict]:
    total = len(items)
    results = []
    done = skipped = failed = 0
    bytes_new = 0
    width = len(str(total))

    log(f"[3/3] 내려받기 시작 — 총 {total}개, 저장 위치: {out_root}")
    log("")

    for i, item in enumerate(items, 1):
        original = item["original"]
        ts = item["timestamp"]
        target = local_path(out_root, original, item.get("mimetype", ""))
        rel = target.relative_to(out_root)
        prefix = f"  [{i:>{width}}/{total}]"

        if target.exists() and target.stat().st_size > 0:
            skipped += 1
            results.append({**item, "path": str(rel),
                            "bytes": target.stat().st_size,
                            "sha256": "", "status": "skipped(exists)"})
            log(f"{prefix} = {rel}")
            continue

        wb_url = WAYBACK_PREFIX.format(ts=ts, url=original)
        try:
            data = http_get(wb_url, timeout, retries, delay)
        except Exception as e:
            failed += 1
            results.append({**item, "path": str(rel), "bytes": 0,
                            "sha256": "", "status": f"FAILED: {e}"})
            log(f"{prefix} ! 실패  {rel}  ({e})")
            time.sleep(delay)
            continue

        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_suffix(target.suffix + ".part")
        tmp.write_bytes(data)
        tmp.replace(target)

        digest = hashlib.sha256(data).hexdigest()
        done += 1
        bytes_new += len(data)
        results.append({**item, "path": str(rel), "bytes": len(data),
                        "sha256": digest, "status": "downloaded"})
        log(f"{prefix} + {rel}  ({human(len(data))})")

        time.sleep(delay)

    log("")
    log("─" * 64)
    log(f"  받음 {done} · 건너뜀 {skipped} · 실패 {failed}   신규 {human(bytes_new)}")
    log("─" * 64)
    return results


def write_manifest(results: list[dict], out_root: Path) -> Path:
    path = out_root / "manifest.csv"
    cols = ["original", "timestamp", "host", "mimetype",
            "path", "bytes", "sha256", "status"]
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in results:
            w.writerow(r)
    return path


# ─────────────────────────────────────────────────────────────────────────────
# main
# ─────────────────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(
        description="Wayback Machine에서 hyundai-n-virtualcup.com 자산을 회수한다.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--out", default="./hnvc-rescue",
                    help="저장 폴더 (기본: ./hnvc-rescue)")
    ap.add_argument("--only", default=None,
                    help="특정 호스트만. 예: assets, api")
    ap.add_argument("--list", action="store_true",
                    help="받지 않고 대상 목록만 출력")
    ap.add_argument("--delay", type=float, default=DEFAULT_DELAY,
                    help=f"요청 간격 초 (기본 {DEFAULT_DELAY})")
    ap.add_argument("--retries", type=int, default=DEFAULT_RETRIES,
                    help=f"재시도 횟수 (기본 {DEFAULT_RETRIES})")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help=f"타임아웃 초 (기본 {DEFAULT_TIMEOUT})")
    args = ap.parse_args()

    out_root = Path(os.path.expanduser(args.out)).absolute()

    log("")
    log("  Hyundai N Virtual Cup — 웹 아카이브 자산 회수")
    log("  " + "─" * 46)

    try:
        items = fetch_index(args.only, args.timeout, args.retries, args.delay)
    except Exception as e:
        log(f"  ! CDX 색인 조회 실패: {e}")
        log("    인터넷 연결을 확인하고 잠시 후 다시 실행해 보세요.")
        return 1

    if not items:
        log("  대상이 없습니다. --only 필터를 확인해 보세요.")
        return 1

    by_host = Counter(i["host"] for i in items)
    log(f"[2/3] 회수 대상 {len(items)}개")
    for host, n in sorted(by_host.items()):
        log(f"        {host:<42} {n:>5}")
    log("")

    if args.list:
        for i in items:
            log(f"  {i['timestamp']}  {i['original']}")
        return 0

    out_root.mkdir(parents=True, exist_ok=True)
    results = download_all(items, out_root, args.delay,
                           args.retries, args.timeout)
    manifest = write_manifest(results, out_root)

    log(f"  목록 기록: {manifest}")
    log(f"  저장 위치: {out_root}")
    log("")

    fails = [r for r in results if r["status"].startswith("FAILED")]
    if fails:
        log(f"  실패 {len(fails)}건 — 같은 명령을 다시 실행하면 실패분만 재시도합니다.")
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        log("\n  중단됨. 같은 명령을 다시 실행하면 이어서 받습니다.")
        sys.exit(130)
