#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rebuild_site.py — 회수 자산으로 hyundai-n-virtualcup.com 로컬 재현본 만들기

hnvc-rescue/ 에 회수해 둔 파일로 site-rebuild/ 를 만든다.

  1. 프런트엔드 빌드(hyundai-n-virtualcup.com/*) 를 www/ 로 복사
  2. 사진·PDF·모드파일(assets.hyundai-n-virtualcup.com/*) 을 www/cdn/ 으로 복사
  3. JS·CSS·HTML 안의 https://assets.hyundai-n-virtualcup.com → /cdn 으로 치환
  4. globalconfig.json 의 API_URL 을 "" 로 바꿔 같은 서버가 API를 받도록
  5. 아카이브된 API 응답을 api-data/ 로 복사

사용법
    python3 rebuild_site.py
    python3 serve_rebuild.py       # 그 다음 이걸 실행하고 브라우저로 접속
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

OLD_CDN = "https://assets.hyundai-n-virtualcup.com"
NEW_CDN = "/cdn"
TEXT_EXT = {".js", ".css", ".html", ".json", ".txt", ".xml", ".svg"}


def log(m=""):
    print(m, flush=True)


def copy_tree(src: Path, dst: Path) -> int:
    """*.compressed.bak 을 제외하고 통째로 복사."""
    n = 0
    for root, _, files in os.walk(src):
        for f in files:
            if f.endswith(".compressed.bak"):
                continue
            s = Path(root) / f
            d = dst / s.relative_to(src)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
            n += 1
    return n


def rewrite_cdn(root: Path) -> tuple[int, int]:
    """텍스트 파일 안의 옛 CDN 주소를 로컬 경로로 치환."""
    files = hits = 0
    for r, _, fs in os.walk(root):
        for f in fs:
            p = Path(r) / f
            if p.suffix.lower() not in TEXT_EXT:
                continue
            try:
                t = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if OLD_CDN not in t:
                continue
            c = t.count(OLD_CDN)
            p.write_text(t.replace(OLD_CDN, NEW_CDN), encoding="utf-8")
            files += 1
            hits += c
    return files, hits


def write_globalconfig(www: Path, rescue: Path) -> None:
    """
    회수한 globalconfig 중 가장 내용이 온전한 것을 골라
    API_URL 을 빈 문자열로 바꾼다. (앱은 API_URL||"" + 경로 로 요청하므로
    빈 값이면 같은 출처의 /api/... 로 요청이 간다)
    """
    cands = sorted(www.glob("globalconfig*.json"), key=lambda p: p.stat().st_size, reverse=True)
    cfg = {}
    for c in cands:
        try:
            cfg = json.loads(c.read_text(encoding="utf-8"))
            break
        except Exception:
            continue

    cfg["API_URL"] = ""
    cfg["UPLOAD_URL"] = ""
    cfg["ALLOW_LOGGING"] = "false"
    cfg["GA_TRACKING_ID"] = ""          # 재현본에서 통계 전송 방지
    cfg["DEV"] = "false"

    (www / "globalconfig.json").write_text(
        json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")

    # 쿼리스트링 붙은 사본들은 정리 (지울 수 없는 환경이면 내용만 덮어씀)
    for c in cands:
        if c.name == "globalconfig.json":
            continue
        try:
            c.unlink()
        except OSError:
            try:
                c.write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
            except OSError:
                pass


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rescue", default="./hnvc-rescue", help="회수 폴더")
    ap.add_argument("--out", default="./site-rebuild", help="재현본 출력 폴더")
    ap.add_argument("--force", action="store_true", help="기존 출력 폴더 덮어쓰기")
    a = ap.parse_args()

    rescue = Path(os.path.expanduser(a.rescue)).absolute()
    out = Path(os.path.expanduser(a.out)).absolute()

    site = rescue / "hyundai-n-virtualcup.com"
    cdn = rescue / "assets.hyundai-n-virtualcup.com"
    api = rescue / "api.hyundai-n-virtualcup.com" / "api"

    if not site.is_dir():
        log(f"  ! 회수 폴더를 찾을 수 없습니다: {site}")
        return 1

    if out.exists():
        if not a.force:
            log(f"  ! 이미 존재합니다: {out}\n    --force 를 주면 덮어씁니다.")
            return 1
        try:
            shutil.rmtree(out)
        except OSError:
            log("  · 기존 폴더를 지울 수 없어 덮어쓰기로 진행합니다.")

    www = out / "www"
    log("\n  Hyundai N Virtual Cup — 로컬 재현본 생성")
    log("  " + "─" * 44)

    n1 = copy_tree(site, www)
    log(f"  [1/5] 프런트엔드 {n1}개 복사")

    n2 = copy_tree(cdn, www / "cdn") if cdn.is_dir() else 0
    log(f"  [2/5] 사진·파일 {n2}개 복사 → /cdn")

    f, h = rewrite_cdn(www)
    log(f"  [3/5] CDN 주소 치환 — {f}개 파일, {h}곳")

    write_globalconfig(www, rescue)
    log("  [4/5] globalconfig.json 재작성 (API_URL → 같은 서버)")

    n3 = copy_tree(api, out / "api-data") if api.is_dir() else 0
    log(f"  [5/5] 아카이브 API 응답 {n3}개 복사")

    log()
    log(f"  완료 → {out}")
    log(f"  다음: python3 serve_rebuild.py --root {out}")
    log()
    return 0


if __name__ == "__main__":
    sys.exit(main())
