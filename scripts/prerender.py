"""用無頭 Chrome 補上兩樣東西，讓搜尋引擎、AI 助理與聊天軟體的連結預覽看得到內容：

1. 分享圖：每件展品一張 1200×630 PNG（site/og/<slug>.png），首頁一張，另有 apple-touch-icon。
   輸入沒變就不重畫；是否要重畫看 design/og-stamps.json。
2. 預先算好的內文：把每個網址跑一次網站程式，把畫出來的 #app 內容寫回那一頁的 HTML。
   讀者的瀏覽器載入後會用同一份程式重畫，所以畫面一樣。

由 build_site.py 呼叫；設 SIGNATURE_FAST=1 可跳過（只在本機快速預覽時用）。
"""
from __future__ import annotations

import functools
import hashlib
import html
import http.server
import json
import pathlib
import re
import subprocess
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CARD_VERSION = "2"  # 改了卡片版型就加一，全部重畫

CSS = """
* { box-sizing: border-box; margin: 0; }
html, body { width: 1200px; height: 630px; overflow: hidden; background: #FFFFFF; color: #1C1C1E;
  font-family: -apple-system, 'PingFang TC', sans-serif; -webkit-font-smoothing: antialiased; }
.serif { font-family: 'New York', 'Songti TC', serif; }
.left { position: absolute; left: 72px; top: 76px; width: 560px; }
.no { font-size: 26px; color: #B3261E; letter-spacing: 0.02em; font-variant-numeric: tabular-nums; }
h1 { text-wrap: balance; margin-top: 18px; font-size: 64px; line-height: 1.18; font-weight: 600; letter-spacing: -0.01em;
  display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
h1.home { font-size: 76px; line-height: 1.16; }
.sub { text-wrap: balance; margin-top: 24px; font-size: 25px; line-height: 1.5; color: #6C6C70;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.brand { position: absolute; left: 72px; bottom: 64px; display: flex; align-items: baseline; gap: 16px; }
.brand b { font-size: 34px; font-weight: 600; }
.brand span { font-size: 20px; color: #6C6C70; }
.plate { position: absolute; right: 56px; top: 56px; width: 452px; height: 518px; background: #F5F5F7;
  border-radius: 28px; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 36px 36px 20px; }
.plate img { flex: 1; min-height: 0; width: 100%; object-fit: contain; }
.plate small { margin-top: 14px; font-size: 16px; color: #6C6C70; }
.grid { position: absolute; right: 56px; top: 56px; width: 452px; height: 518px; display: grid;
  grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 14px; }
.grid div { background: #F5F5F7; border-radius: 22px; padding: 20px; display: flex; min-height: 0; overflow: hidden; }
.grid img { width: 100%; height: 100%; min-height: 0; object-fit: contain; }
"""


def fmt_date(s: str) -> str:
    s = re.sub(r"(\d{4})-(\d{2})-(\d{2})", lambda m: f"{m[1]} 年 {int(m[2])} 月 {int(m[3])} 日", s)
    return re.sub(r"(\d{4})-(\d{2})(?![\d-])", lambda m: f"{m[1]} 年 {int(m[2])} 月", s)


def page(body: str) -> str:
    return f'<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'


def brand() -> str:
    return '<div class="brand"><b class="serif">Signature</b><span>Apple 細節的署名</span></div>'


def entry_card(e: dict, root: pathlib.Path) -> tuple[str, bytes]:
    from seo import name_of, plain
    cover = e.get("cover")
    svg = root / "design" / "patents" / cover["src"].split("?")[0].removeprefix("/assets/") if cover else None
    ship = fmt_date(plain(e["ship"])).replace("，", "　", 1)
    body = (
        f'<div class="left"><div class="no">{html.escape(e["title"].split(" ")[0])}</div>'
        f'<h1 class="serif">{html.escape(name_of(e))}</h1>'
        f'<p class="sub">首次出貨　{html.escape(ship)}</p></div>{brand()}'
    )
    if svg and svg.exists():
        cap = cover["caption"]
        body += f'<div class="plate"><img src="{svg.as_uri()}"><small>{html.escape(cap)}</small></div>'
    key = (CARD_VERSION + body).encode() + (svg.read_bytes() if svg and svg.exists() else b"")
    return page(body), key


def home_card(entries: list[dict], root: pathlib.Path) -> tuple[str, bytes]:
    picks = [e for e in entries if e.get("cover")][:4]
    svgs = [root / "design" / "patents" / e["cover"]["src"].split("?")[0].removeprefix("/assets/") for e in picks]
    body = (
        '<div class="left"><h1 class="serif home">每一個細節，<br>都有署名。</h1>'
        '<p class="sub">Apple 已出貨的設計細節，連到背後有名有姓的人。</p></div>' + brand() +
        '<div class="grid">' + "".join(f'<div><img src="{p.as_uri()}"></div>' for p in svgs) + "</div>"
    )
    key = (CARD_VERSION + body).encode() + b"".join(p.read_bytes() for p in svgs)
    return page(body), key


ICON_HTML = ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:180px;height:180px;'
             'background:#B3261E;display:flex;align-items:center;justify-content:center;overflow:hidden}'
             "b{font:600 118px/1 'New York',Georgia,serif;color:#fff;margin-top:-6px}</style></head><body><b>S</b></body></html>")


def stamp_of(key: bytes) -> str:
    return hashlib.sha256(key).hexdigest()[:10]


def cards(entries: list[dict], root: pathlib.Path) -> dict[str, tuple[str, str]]:
    """回傳 {名稱: (html, 雜湊)}；build_site 先用雜湊寫 og:image 網址，再呼叫 render_cards。"""
    out = {}
    for e in entries:
        h, k = entry_card(e, root)
        out[e["slug"]] = (h, stamp_of(k))
    h, k = home_card(entries, root)
    out["home"] = (h, stamp_of(k))
    return out


def shoot(html_text: str, out: pathlib.Path, w: int, h: int) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html_text)
    tmp = pathlib.Path(f.name)
    try:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", "--default-background-color=FFFFFFFF",
                        f"--window-size={w},{h}", f"--screenshot={out}", tmp.as_uri()],
                       check=True, capture_output=True, timeout=60)
    finally:
        tmp.unlink(missing_ok=True)


def render_cards(all_cards: dict[str, tuple[str, str]], site: pathlib.Path, root: pathlib.Path) -> int:
    og = site / "og"
    og.mkdir(parents=True, exist_ok=True)
    stamps_p = root / "design" / "og-stamps.json"
    stamps = json.loads(stamps_p.read_text()) if stamps_p.exists() else {}
    todo = [(n, h, s) for n, (h, s) in all_cards.items() if stamps.get(n) != s or not (og / f"{n}.png").exists()]

    def one(t):
        n, h, s = t
        shoot(h, og / f"{n}.png", 1200, 630)
        return n, s

    with ThreadPoolExecutor(6) as ex:
        for n, s in ex.map(one, todo):
            stamps[n] = s
    for p in og.glob("*.png"):
        if p.stem not in all_cards:
            p.unlink()
    stamps = {k: v for k, v in stamps.items() if k in all_cards}
    stamps_p.write_text(json.dumps(stamps, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    icon = site / "apple-touch-icon.png"
    if not icon.exists():
        shoot(ICON_HTML, icon, 180, 180)
    return len(todo)


def prerender(site: pathlib.Path, paths: list[str]) -> int:
    """跑一次網站程式，把 #app 的內容寫回各頁。"""
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(site))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    main_re = re.compile(r'(<main[^>]*id="app"[^>]*>)(.*?)(</main>)', re.S)

    def one(p: str) -> bool:
        dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--dump-dom", "--virtual-time-budget=800",
                              f"http://127.0.0.1:{port}{p}"], capture_output=True, text=True, timeout=60).stdout
        m = main_re.search(dom)
        f = site / p.strip("/") / "index.html" if p != "/" else site / "index.html"
        if not m or not m.group(2).strip():
            return False
        f.write_text(f.read_text(encoding="utf-8").replace("<!--APP-->", m.group(2).strip(), 1), encoding="utf-8")
        return True

    try:
        with ThreadPoolExecutor(6) as ex:
            ok = list(ex.map(one, paths))
    finally:
        srv.shutdown()
    bad = [p for p, k in zip(paths, ok) if not k]
    if bad:
        raise SystemExit(f"預先算內文失敗：{bad}")
    return len(paths)
