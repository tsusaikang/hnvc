#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
serve_rebuild.py — 로컬 재현본 서버

원본 사이트는 React SPA라서 정적 파일만 열면 동작하지 않는다.
(1) 없는 경로는 index.html 로 넘겨줘야 하고
(2) /api/... 요청에 응답해 줄 무언가가 필요하다.

이 서버가 둘 다 한다. 백엔드가 죽어서 못 받은 부분은
아카이브에 남은 응답으로 채우고, 없는 것은 빈 응답으로 돌려
화면이 깨지지 않게 한다.

    python3 serve_rebuild.py
    python3 serve_rebuild.py --port 8080 --root ./site-rebuild

브라우저로 http://localhost:8080 접속.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import posixpath
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(".")
WWW = Path(".")
APIDATA = Path(".")
QUIET = False

mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("text/css", ".css")
mimetypes.add_type("font/otf", ".otf")
mimetypes.add_type("image/svg+xml", ".svg")


# ─────────────────────────────────────────────────────────────
# API 목업
# ─────────────────────────────────────────────────────────────

def load_json(name: str):
    p = APIDATA / name
    if p.is_file():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return None
    return None


def home_payload():
    return load_json("home__region=4.json") or {
        "banners": [], "news": [],
        "tournamentYoutubeInformation": [], "tournamentStreamingUrl": None,
    }


def tournaments_payload():
    return load_json("home/tournaments__region=4.json") or {
        "inProgressTournament": None, "finishedTournament": None,
        "upcomingTournaments": [],
    }


def api_response(path: str, qs: dict):
    """
    (상태코드, 파이썬객체) 반환.
    아카이브에 남은 것은 그대로, 없는 것은 빈 구조로 응답한다.
    아카이브에는 region=4 응답만 남아 있어 모든 지역에 같은 데이터를 준다.
    """
    p = path.rstrip("/")

    if p == "/api/home":
        return 200, home_payload()

    if p == "/api/home/tournaments":
        return 200, tournaments_payload()

    # 뉴스 목록 / 상세 — 홈 응답에 들어 있는 뉴스 배열을 재활용
    news = home_payload().get("news", [])
    if p.startswith("/api/news/list"):
        return 200, news
    if p.startswith("/api/news/"):
        try:
            nid = int(p.rsplit("/", 1)[-1])
            for n in news:
                if n.get("id") == nid:
                    return 200, n
        except ValueError:
            pass
        return 200, (news[0] if news else {})

    # 대회 목록 / 상세
    tp = tournaments_payload()
    fin = tp.get("finishedTournament")
    if p == "/api/tournament/list":
        return 200, [fin] if fin else []
    if p.startswith("/api/tournament/"):
        tail = p.rsplit("/", 1)[-1]
        if tail.isdigit() and fin and fin.get("id") == int(tail):
            return 200, fin
        return 200, fin if (tail.isdigit() and fin) else []

    # 로그인이 필요했던 것들 — 아카이브에 남을 수 없었던 영역
    if p.startswith("/api/leaderboard"):
        return 200, []
    if p.startswith("/api/user/") or p.startswith("/api/auth/") or p.startswith("/api/connect/"):
        return 401, {"message": "재현본에는 계정 데이터가 없습니다."}
    if p.startswith("/api/options/"):
        return 200, []

    return 200, []


# ─────────────────────────────────────────────────────────────
# 요청 처리
# ─────────────────────────────────────────────────────────────

class Handler(BaseHTTPRequestHandler):
    server_version = "hnvc-rebuild/1.0"

    def log_message(self, fmt, *args):
        if not QUIET:
            sys.stderr.write("  %s\n" % (fmt % args))

    def _send(self, code: int, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def _safe_path(self, url_path: str) -> Path | None:
        rel = urllib.parse.unquote(url_path.lstrip("/"))
        rel = posixpath.normpath(rel) if rel else ""
        if rel.startswith("..") or os.path.isabs(rel):
            return None
        target = (WWW / rel) if rel else (WWW / "index.html")
        try:
            target.resolve().relative_to(WWW.resolve())
        except ValueError:
            return None
        return target

    def do_HEAD(self):
        self.do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlsplit(self.path)
        if parsed.path.startswith("/api/"):
            self._json(401, {"message": "재현본에는 계정 데이터가 없습니다."})
        else:
            self._json(404, {})

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        # 1) API
        if path.startswith("/api/"):
            code, obj = api_response(path, qs)
            return self._json(code, obj)

        # 2) 정적 파일 (쿼리스트링 무시)
        target = self._safe_path(path)
        if target is None:
            return self._send(403, b"forbidden", "text/plain")

        if target.is_dir():
            target = target / "index.html"

        if target.is_file():
            ctype, _ = mimetypes.guess_type(str(target))
            return self._send(200, target.read_bytes(),
                              ctype or "application/octet-stream")

        # 3) SPA 폴백 — 확장자 없는 경로는 index.html
        if not Path(path).suffix:
            idx = WWW / "index.html"
            if idx.is_file():
                return self._send(200, idx.read_bytes(), "text/html; charset=utf-8")

        return self._send(404, b"not found", "text/plain")


def main() -> int:
    global ROOT, WWW, APIDATA, QUIET
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="./site-rebuild")
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    ROOT = Path(os.path.expanduser(a.root)).absolute()
    WWW = ROOT / "www"
    APIDATA = ROOT / "api-data"
    QUIET = a.quiet

    if not (WWW / "index.html").is_file():
        print(f"  ! {WWW}/index.html 이 없습니다. 먼저 rebuild_site.py 를 실행하세요.")
        return 1

    srv = ThreadingHTTPServer((a.host, a.port), Handler)
    print()
    print("  Hyundai N Virtual Cup — 로컬 재현본")
    print("  " + "─" * 44)
    print(f"  http://{a.host}:{a.port}")
    print(f"  자료: {ROOT}")
    print("  중지: Ctrl+C")
    print()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  중지했습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
