#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pages.py — GitHub Pages(정적 호스팅)용 빌드

serve_rebuild.py 는 파이썬 서버가 /api/* 를 대신 응답해 준다.
Pages 에는 서버가 없으므로, 같은 일을 브라우저 안에서 하도록 바꾼다.

 1. XMLHttpRequest 를 가로채는 mock-api.js 를 만들어 넣는다
    (아카이브에 남은 API 응답을 파일 안에 그대로 품는다)
 2. SPA 라우터에 basename 을 심어 하위 경로(/저장소명/)에서도 동작하게 한다
 3. /assets /js /cdn 같은 루트 절대경로를 하위 경로 기준으로 고친다
 4. 404.html = index.html  (Pages 에서 SPA 새로고침이 되게 하는 표준 방법)
 5. 100MB 넘는 파일은 GitHub 이 거부하므로 제외한다

사용법
    python3 build_pages.py --base /hnvc/         # https://<계정>.github.io/hnvc/
    python3 build_pages.py --base /              # 사용자 사이트 또는 커스텀 도메인
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

GITHUB_MAX = 100 * 1024 * 1024          # 파일 1개 하드 제한
TEXT_EXT = {".js", ".css", ".html"}
ROOT_PATHS = ("/assets/", "/js/", "/cdn/")


def log(m=""):
    print(m, flush=True)


def human(n):
    return f"{n/1048576:.1f} MB" if n >= 1048576 else f"{n/1024:.0f} KB"


# ── 1. 라우터 basename 주입 ───────────────────────────────────────────────

def find_matching(src: str, start: int) -> int:
    """src[start] 가 '[' 일 때, 짝이 되는 ']' 의 인덱스를 반환. 문자열/템플릿 고려."""
    depth = 0
    i = start
    n = len(src)
    quote = None
    while i < n:
        c = src[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        else:
            if c in "\"'`":
                quote = c
            elif c in "[({":
                depth += 1
            elif c in "])}":
                depth -= 1
                if depth == 0:
                    return i
        i += 1
    return -1


def patch_router_dom_chunk(assets: Path) -> bool:
    """
    빌드 당시 basename 을 쓴 적이 없어, 번들러가
        function Ie(e,r){return ae({basename:void 0, ... routes:e ...})}
    처럼 옵션 인자 r 을 통째로 죽여 놨다.
    (createBrowserRouter 의 두 번째 인자가 무시된다)
    그 자리에서 r 을 다시 살려 준다.
    """
    pat = re.compile(
        r"(function\s+[A-Za-z_$][\w$]*\(\s*([A-Za-z_$][\w$]*)\s*,\s*"
        r"([A-Za-z_$][\w$]*)\s*\)\s*\{\s*return\s+[A-Za-z_$][\w$]*\(\{)basename:void 0"
    )
    done = False
    for js in assets.glob("npm.react-router-dom-*.js"):
        src = js.read_text(encoding="utf-8")
        if "__HNVC_ROUTEROPTS__" in src:
            continue
        new, n = pat.subn(
            lambda m: f"{m.group(1)}basename:({m.group(3)}&&{m.group(3)}.basename)"
                      f"||void 0/*__HNVC_ROUTEROPTS__*/",
            src, count=1)
        if n:
            js.write_text(new, encoding="utf-8")
            done = True
    return done


def patch_router_basename(js_path: Path, base: str) -> bool:
    """createBrowserRouter(routes) → createBrowserRouter(routes, {basename})"""
    src = js_path.read_text(encoding="utf-8")
    if "__HNVC_BASENAME__" in src:
        return False
    m = re.search(r"[A-Za-z_$][\w$]*\(\[\{path:", src)
    if not m:
        log("  ! 라우터 호출부를 찾지 못했습니다 — basename 주입 생략")
        return False
    bracket = src.index("[", m.start())
    close = find_matching(src, bracket)
    if close < 0 or src[close + 1] != ")":
        log("  ! 라우터 인자 범위를 특정하지 못했습니다 — basename 주입 생략")
        return False
    inject = ',{basename:"%s"}/*__HNVC_BASENAME__*/' % base.rstrip("/") or "/"
    src = src[: close + 1] + inject + src[close + 1 :]
    js_path.write_text(src, encoding="utf-8")
    return True


# ── 2. 루트 절대경로 → 하위 경로 ──────────────────────────────────────────

def rewrite_paths(root: Path, base: str) -> tuple[int, int]:
    if base == "/":
        return 0, 0
    files = hits = 0
    pats = []
    for p in ROOT_PATHS:
        newp = base.rstrip("/") + p
        for q in ('"', "'", "`"):
            pats.append((q + p, q + newp))
        pats.append(("url(" + p, "url(" + newp))
        pats.append(("(" + p, "(" + newp))
    for r, _, fs in os.walk(root):
        for f in fs:
            fp = Path(r) / f
            if fp.suffix.lower() not in TEXT_EXT:
                continue
            try:
                t = fp.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            orig = t
            c = 0
            for old, new in pats:
                if old in t:
                    c += t.count(old)
                    t = t.replace(old, new)
            if t != orig:
                fp.write_text(t, encoding="utf-8")
                files += 1
                hits += c
    return files, hits


# ── 3. 브라우저 안에서 도는 API 목업 ──────────────────────────────────────

MOCK_TEMPLATE = """/* hnvc mock-api — 정적 호스팅에서 죽은 백엔드를 대신한다.
   아카이브에 남은 응답만 담고 있으며, 없는 엔드포인트는 빈 값을 돌려준다. */
(function () {
  var CONFIG = __CONFIG__;
  var HOME = __HOME__;
  var TOURNAMENTS = __TOURNAMENTS__;

  function route(url) {
    var p = String(url).split("?")[0].replace(/\\/+$/, "");
    if (/globalconfig\\.json$/.test(p)) return CONFIG;
    if (!/\\/api\\//.test(p)) return undefined;
    p = p.slice(p.indexOf("/api/"));

    if (p === "/api/home") return HOME;
    if (p === "/api/home/tournaments") return TOURNAMENTS;

    var news = (HOME && HOME.news) || [];
    if (p.indexOf("/api/news/list") === 0) return news;
    if (p.indexOf("/api/news/") === 0) {
      var id = parseInt(p.split("/").pop(), 10);
      for (var i = 0; i < news.length; i++) if (news[i].id === id) return news[i];
      return news[0] || {};
    }

    var fin = TOURNAMENTS && TOURNAMENTS.finishedTournament;
    if (p === "/api/tournament/list") return fin ? [fin] : [];
    if (p.indexOf("/api/tournament/") === 0) {
      var tail = p.split("/").pop();
      if (/^\\d+$/.test(tail) && fin && fin.id === parseInt(tail, 10)) return fin;
      return [];
    }
    return [];
  }

  var NativeXHR = window.XMLHttpRequest;
  function MockXHR() {
    var xhr = new NativeXHR();
    var self = this;
    var mocked = null;
    var handlers = {};

    this.open = function (method, url) {
      var data = route(url);
      if (data !== undefined) {
        mocked = data;
        self.readyState = 4;
        return;
      }
      mocked = null;
      return xhr.open.apply(xhr, arguments);
    };

    this.send = function () {
      if (mocked !== null) {
        self.status = 200;
        self.readyState = 4;
        self.response = self.responseType === "json" ? mocked : JSON.stringify(mocked);
        self.responseText = JSON.stringify(mocked);
        setTimeout(function () {
          if (typeof self.onreadystatechange === "function") self.onreadystatechange();
          if (typeof self.onload === "function") self.onload();
          (handlers.load || []).forEach(function (f) { f.call(self); });
          (handlers.loadend || []).forEach(function (f) { f.call(self); });
        }, 0);
        return;
      }
      return xhr.send.apply(xhr, arguments);
    };

    this.setRequestHeader = function () {
      if (mocked === null) return xhr.setRequestHeader.apply(xhr, arguments);
    };
    this.getAllResponseHeaders = function () {
      return mocked !== null ? "content-type: application/json" : xhr.getAllResponseHeaders();
    };
    this.getResponseHeader = function (n) {
      if (mocked !== null) return /content-type/i.test(n) ? "application/json" : null;
      return xhr.getResponseHeader(n);
    };
    this.abort = function () { if (mocked === null) xhr.abort(); };
    this.addEventListener = function (t, f) {
      (handlers[t] = handlers[t] || []).push(f);
      xhr.addEventListener(t, f);
    };
    this.removeEventListener = function () { xhr.removeEventListener.apply(xhr, arguments); };

    ["onerror", "ontimeout", "onabort", "onprogress"].forEach(function (k) {
      Object.defineProperty(self, k, {
        set: function (v) { xhr[k] = v; }, get: function () { return xhr[k]; },
      });
    });
    xhr.onreadystatechange = function () {
      if (mocked !== null) return;
      self.readyState = xhr.readyState; self.status = xhr.status;
      self.response = xhr.response; self.responseText = xhr.responseText;
      self.responseURL = xhr.responseURL;
      if (typeof self.onreadystatechange === "function") self.onreadystatechange();
      if (xhr.readyState === 4 && typeof self.onload === "function") self.onload();
    };
  }
  MockXHR.prototype.responseType = "";
  window.XMLHttpRequest = MockXHR;

  var nativeFetch = window.fetch;
  window.fetch = function (input) {
    var url = typeof input === "string" ? input : (input && input.url) || "";
    var data = route(url);
    if (data !== undefined) {
      return Promise.resolve(new Response(JSON.stringify(data), {
        status: 200, headers: { "Content-Type": "application/json" },
      }));
    }
    return nativeFetch.apply(window, arguments);
  };
})();
"""


def write_mock(docs: Path, apidata: Path, base: str) -> None:
    def load(rel, fallback):
        p = apidata / rel
        if p.is_file():
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                pass
        return fallback

    cfg = json.loads((docs / "globalconfig.json").read_text(encoding="utf-8"))
    cfg["API_URL"] = ""
    home = load("home__region=4.json",
                {"banners": [], "news": [], "tournamentYoutubeInformation": [],
                 "tournamentStreamingUrl": None})
    tours = load("home/tournaments__region=4.json",
                 {"inProgressTournament": None, "finishedTournament": None,
                  "upcomingTournaments": []})

    dumps = lambda o: json.dumps(o, ensure_ascii=False)
    js = (MOCK_TEMPLATE
          .replace("__CONFIG__", dumps(cfg))
          .replace("__HOME__", dumps(home))
          .replace("__TOURNAMENTS__", dumps(tours)))
    (docs / "mock-api.js").write_text(js, encoding="utf-8")

    idx = docs / "index.html"
    html = idx.read_text(encoding="utf-8")
    # 번들(type=module)은 defer 되지만, 확실히 하기 위해 <head> 맨 앞에 넣는다
    tag = f'<script src="{base.rstrip("/")}/mock-api.js"></script>'
    if tag not in html:
        m = re.search(r"<head[^>]*>", html)
        if m:
            html = html[: m.end()] + f"\n  {tag}" + html[m.end():]
        else:
            html = tag + html
        idx.write_text(html, encoding="utf-8")


# ── main ─────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="./site-rebuild")
    ap.add_argument("--out", default="./docs")
    ap.add_argument("--base", default="/hnvc/",
                    help='Pages 하위 경로. 예: /hnvc/  (루트면 /)')
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    src = Path(os.path.expanduser(a.src)).absolute()
    out = Path(os.path.expanduser(a.out)).absolute()
    www, apidata = src / "www", src / "api-data"
    base = a.base if a.base.startswith("/") else "/" + a.base
    if not base.endswith("/"):
        base += "/"

    if not (www / "index.html").is_file():
        log(f"  ! {www}/index.html 이 없습니다. rebuild_site.py 를 먼저 실행하세요.")
        return 1
    if out.exists():
        if not a.force:
            log(f"  ! 이미 존재합니다: {out}   (--force 로 덮어쓰기)")
            return 1
        try:
            shutil.rmtree(out)
        except OSError:
            log("  · 기존 폴더를 지울 수 없어 덮어쓰기로 진행합니다.")

    log("\n  GitHub Pages 빌드")
    log("  " + "─" * 44)
    log(f"  base = {base}")

    # 복사 (100MB 초과 제외)
    copied = skipped = 0
    skipped_list = []
    for r, _, fs in os.walk(www):
        for f in fs:
            s = Path(r) / f
            if f.endswith(".compressed.bak"):
                continue
            size = s.stat().st_size
            if size > GITHUB_MAX:
                skipped += 1
                skipped_list.append((s.relative_to(www), size))
                continue
            d = out / s.relative_to(www)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
            copied += 1
    log(f"  [1/5] 파일 {copied}개 복사")
    for rel, size in skipped_list:
        log(f"        제외(100MB 초과): {rel}  {human(size)}")

    # 라우터 basename — index.html 이 실제로 부르는 번들만 손댄다
    # (아카이브에는 여러 배포 버전의 번들이 섞여 있다)
    html = (out / "index.html").read_text(encoding="utf-8")
    entries = [out / m.lstrip("/") for m in
               re.findall(r'src="(/assets/index-[^"]+\.js)"', html)]
    if not entries:
        entries = sorted((out / "assets").glob("index-*.js"))
    ok = False
    for js in entries:
        if js.is_file() and patch_router_basename(js, base):
            ok = True
            log(f"  [2/5] 라우터 basename 주입 → {js.name}")
    if patch_router_dom_chunk(out / "assets"):
        log("        react-router-dom 옵션 인자 복원")
    if not ok:
        log("  [2/5] 라우터 basename 주입 생략")

    f, h = rewrite_paths(out, base)
    log(f"  [3/5] 경로 재작성 — {f}개 파일, {h}곳")

    write_mock(out, apidata, base)
    log("  [4/5] mock-api.js 생성 및 index.html 주입")

    shutil.copy2(out / "index.html", out / "404.html")   # SPA 폴백
    (out / ".nojekyll").write_text("", encoding="utf-8")
    log("  [5/5] 404.html · .nojekyll 생성")

    total = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    log()
    log(f"  완료 → {out}   ({human(total)})")
    log()
    return 0


if __name__ == "__main__":
    sys.exit(main())
