#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_compressed.py — 회수 파일 압축 해제 보정

Wayback의 `id_` 모드는 캡처 당시의 응답 바이트를 그대로 돌려준다.
원본 서버가 gzip/brotli로 눌러서 보냈던 파일(JS/CSS/HTML/JSON)은
눌린 상태 그대로 저장되므로, 열어도 깨진 것처럼 보인다.
이 스크립트가 그런 파일만 찾아 제자리에서 풀어 준다.

    python3 fix_compressed.py [폴더]      # 기본: ./hnvc-rescue
    python3 fix_compressed.py --dry-run   # 바꾸지 않고 목록만

- 이미지·PDF·ZIP·폰트는 건드리지 않는다
- 원본은 <파일명>.compressed.bak 로 남긴다 (--no-backup 으로 끌 수 있음)
- brotli 미설치 시 gzip만 처리하고 안내한다
"""

import argparse
import gzip
import os
import sys

try:
    import brotli
    HAS_BROTLI = True
except ImportError:
    HAS_BROTLI = False

SKIP_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".ico",
            ".pdf", ".zip", ".otf", ".ttf", ".woff", ".woff2",
            ".mp4", ".mov", ".webm", ".bak"}

TEXTY_START = (b"<", b"{", b"[", b"/", b"*", b"!", b"@", b"\xef\xbb\xbf",
               b"\n", b"\r", b"\t", b" ")


def looks_like_text(data: bytes) -> bool:
    if data.startswith(TEXTY_START):
        return True
    head = data[:1]
    return head.isalpha() or head.isdigit()


def try_decompress(data: bytes):
    """(해제된 데이터, 방식) 또는 (None, None)"""
    if data[:2] == b"\x1f\x8b":
        try:
            return gzip.decompress(data), "gzip"
        except Exception:
            return None, None

    if looks_like_text(data):
        return None, None          # 이미 평문

    if HAS_BROTLI:
        try:
            out = brotli.decompress(data)
            if looks_like_text(out):
                return out, "brotli"
        except Exception:
            pass
    return None, None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default="./hnvc-rescue")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-backup", action="store_true")
    args = ap.parse_args()

    root = os.path.abspath(os.path.expanduser(args.root))
    if not os.path.isdir(root):
        print(f"폴더를 찾을 수 없습니다: {root}")
        return 1

    fixed = skipped = unknown = 0
    saved = 0

    for dirpath, _, files in os.walk(root):
        for name in files:
            if os.path.splitext(name)[1].lower() in SKIP_EXT:
                continue
            path = os.path.join(dirpath, name)
            try:
                data = open(path, "rb").read()
            except Exception:
                continue
            if not data:
                continue

            out, how = try_decompress(data)
            rel = os.path.relpath(path, root)

            if out is None:
                if looks_like_text(data):
                    skipped += 1
                else:
                    unknown += 1
                    print(f"  ? 판별 불가  {rel}")
                continue

            print(f"  + {how:<6} {rel}  ({len(data):,} → {len(out):,} B)")
            if not args.dry_run:
                if not args.no_backup:
                    open(path + ".compressed.bak", "wb").write(data)
                open(path, "wb").write(out)
            fixed += 1
            saved += len(out) - len(data)

    print()
    print(f"  압축 해제 {fixed} · 이미 평문 {skipped} · 판별 불가 {unknown}")
    if fixed and not args.dry_run:
        print(f"  원본은 *.compressed.bak 으로 보관했습니다. 확인 후 지우시면 됩니다.")
    if not HAS_BROTLI:
        print("  ⚠ brotli 미설치 — brotli 압축 파일은 처리하지 못했습니다.")
        print("     pip3 install brotli  후 다시 실행하세요.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
