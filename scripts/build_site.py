#!/usr/bin/env python3
"""將 entries/*.md、topics/calendar.tsv 與設計專利 SVG 編譯成靜態網站 MVP（site/）。

用法：
    python3 scripts/build_site.py
"""
from __future__ import annotations

import csv
import datetime
import os
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import prerender  # noqa: E402
import seo  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENTRIES_DIR = ROOT / "entries"
CAL_PATH = ROOT / "topics" / "calendar.tsv"
PATENT_SVG_DIR = ROOT / "design" / "patents" / "USD656240"
MAGSAFE_SVG_DIR = ROOT / "design" / "patents" / "US7311526"
SITE_DIR = ROOT / "site"


# 原件種類：讓讀者一眼看出這篇靠哪些證據（2026-12-04 同類調查後加入）
SOURCE_KINDS = [
    ("專利", re.compile(r"^(US|EP|JP|CN|TW|WO|KR|GB|HK|BR|IN|RU|DE|AU|CA|FR)\s?D?[\d ,./]")),
    ("政府與監管文件", re.compile(r"FCC|NCC|CCC|fccid|許可|市政府|市議會", re.I)),
    ("論文", re.compile(r"arxiv|machinelearning\.apple\.com|論文|Proceedings", re.I)),
    ("開源", re.compile(r"github\.com|opensource\.apple\.com|webkit|ChangeLog|commit", re.I)),
    ("韌體", re.compile(r"ipsw", re.I)),
    ("Apple 官方", re.compile(r"^Apple|apple\.com", re.I)),
    ("書籍", re.compile(r"《")),
    ("拆解", re.compile(r"iFixit", re.I)),
]


def source_kinds(lines: list[str]) -> list[list]:
    counts: dict[str, int] = {}
    for ln in lines:
        m = re.match(r"^\[\^\d+\]:\s*(.*)", ln.lstrip("- "))
        if not m:
            continue
        kind = next((k for k, rx in SOURCE_KINDS if rx.search(m[1])), "報導與訪談")
        counts[kind] = counts.get(kind, 0) + 1
    order = [k for k, _ in SOURCE_KINDS] + ["報導與訪談"]
    return [[k, counts[k]] for k in order if k in counts]


def last_updated(path: pathlib.Path) -> str:
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
    except OSError:
        out = ""
    return out


def parse_entry(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = ""
    ship = ""
    video = ""
    thesis = []
    editor = ""
    sections: dict[str, list[str]] = {}
    cur = None
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("首次出貨："):
            ship = line.replace("首次出貨：", "").strip()
        elif line.startswith("影片："):
            # 預留給講解影片（design/VIDEO.md）；沒寫就不顯示
            video = line.replace("影片：", "").strip()
        elif line.startswith("> "):
            body = line[2:].strip()
            if body.startswith("編者："):
                editor = body
            elif body:
                thesis.append(body)
        elif line == ">":
            continue
        elif line.startswith("## "):
            cur = line[3:].strip()
            sections[cur] = []
        elif cur and line.strip():
            sections[cur].append(line.strip())

    # 關聯的 SVG 圖版
    svgs = []
    svg_map = {
        "002-": ("US7469381", "US 7,469,381", 3),
        "003-": ("USD656240", "USD656,240", 6),
        "004-": ("US7657849", "US 7,657,849", 3),
        "005-": ("US7864163", "US 7,864,163", 3),
        "007-": ("US8201109", "US 8,201,109", 3),
        "008-": ("US7311526", "US 7,311,526", 4),
        "009-": ("US9961431", "US 9,961,431", 3),
        "010-": ("US10409391", "US 10,409,391", 3),
        "013-": ("US10503388", "US 10,503,388", 3),
        "014-": ("US8633916", "US 8,633,916", 3),
        "015-": ("US10762335", "US 10,762,335", 3),
        "016-": ("US8687359", "US 8,687,359", 3),
        "017-": ("US6819550", "US 6,819,550", 3),
        "018-": ("US11567547", "US 11,567,547", 3),
        "019-": ("US9292310", "US 9,292,310", 3),
        "020-": ("US9990129", "US 9,990,129", 3),
        "021-": ("US11178271", "US 11,178,271", 3),
        "022-": ("US11568731", "US 11,568,731", 3),
        "023-": ("US11842028", "US 11,842,028", 3),
        "024-": ("US9317515", "US 9,317,515", 3),
        "025-": ("USD712067", "US D712,067", 3),
        "026-": ("USD478999", "US D478,999", 3),
        "027-": ("USD797305", "US D797,305", 3),
        "028-": ("USD827154", "US D827,154", 3),
        "029-": ("USD453082", "US D453,082", 3),
        "030-": ("USD695913", "US D695,913", 3),
        "001-": ("US10277829", "US 10,277,829", 3),
        "006-": ("US10255267", "US 10,255,267", 3),
        "011-": ("USD927590", "US D927,590", 2),
        "012-": ("US11340716", "US 11,340,716", 3),
        "031-": ("US8788954", "US 8,788,954", 3),
        "032-": ("US10771422", "US 10,771,422", 4),
        "033-": ("US9213822", "US 9,213,822", 3),
        "034-": ("US10726731", "US 10,726,731", 3),
        "035-": ("US7890778", "US 7,890,778", 3),
        "036-": ("US7345671", "US 7,345,671", 3),
        "037-": ("US9001081", "US 9,001,081", 3),
        "038-": ("US8423911", "US 8,423,911", 3),
        "039-": ("US7958456", "US 7,958,456", 3),
        "040-": ("US7236154", "US 7,236,154", 3),
        "080-": ("US12056325", "US 12,056,325", 3),
        "070-": ("US11699104", "US 11,699,104", 3),
        "071-": ("US11153677", "US 11,153,677", 3),
        "072-": ("US11589183", "US 11,589,183", 3),
        "073-": ("US12262278", "US 12,262,278", 3),
        "074-": ("US11639944", "US 11,639,944", 3),
        "060-": ("US12659392", "US 12,659,392", 3),
        "061-": ("US12666132", "US 12,666,132", 3),
        "062-": ("US11715983", "US 11,715,983", 3),
        "063-": ("US11693529", "US 11,693,529", 3),
        "064-": ("US12485842", "US 12,485,842", 3),
        "065-": ("US12307079", "US 12,307,079", 3),
        "066-": ("US12105940", "US 12,105,940", 3),
        "068-": ("US11693541", "US 11,693,541", 3),
        "069-": ("US11416136", "US 11,416,136", 3),
        "075-": ("US12498895", "US 12,498,895", 3),
        "076-": ("US12099653", "US 12,099,653", 3),
        "077-": ("US11755128", "US 11,755,128", 3),
        "078-": ("US12468883", "US 12,468,883", 3),
        "079-": ("US12602154", "US 12,602,154", 3),
        "049-": ("US9009612", "US 9,009,612", 3),
        "046-": ("US7823054", "US 7,823,054", 3),
        "047-": ("US8977947", "US 8,977,947", 3),
        "048-": ("US7873916", "US 7,873,916", 3),
        "050-": ("US9961239", "US 9,961,239", 3),
        "041-": ("US7434177", "US 7,434,177", 3),
        "042-": ("US7934156", "US 7,934,156", 3),
        "043-": ("US8135392", "US 8,135,392", 3),
        "044-": ("US8116807", "US 8,116,807", 3),
        "045-": ("US9304675", "US 9,304,675", 3),
        "051-": ("US6658577", "US 6,658,577", 3),
        "052-": ("US7307228", "US 7,307,228", 3),
        "053-": ("US8971561", "US 8,971,561", 3),
        "054-": ("US7728316", "US 7,728,316", 3),
        "055-": ("US8913771", "US 8,913,771", 3),
        "056-": ("US10028397", "US 10,028,397", 3),
        "057-": ("US8998632", "US 8,998,632", 3),
        "058-": ("US9894964", "US 9,894,964", 3),
        "059-": ("US8253518", "US 8,253,518", 3),
        "081-": ("US7107442", "US 7,107,442", 3),
        "082-": ("US9407701", "US 9,407,701", 3),
        "083-": ("US12341841", "US 12,341,841", 3),
        "084-": ("US8584031", "US 8,584,031", 3),
        "085-": ("US12425394", "US 12,425,394", 3),
        "086-": ("US8717305", "US 8,717,305", 3),
        "087-": ("US10199051", "US 10,199,051", 3),
        "088-": ("US9706032", "US 9,706,032", 3),
        "089-": ("US12581268", "US 12,581,268", 3),
        "090-": ("US10610157", "US 10,610,157", 3),
        "091-": ("US7233318", "US 7,233,318", 3),
        "092-": ("USD413105", "US D413,105", 3),
        "094-": ("US9792018", "US 9,792,018", 3),
        "095-": ("US11722015", "US 11,722,015", 3),
        "096-": ("USD461187", "US D461,187", 3),
        "097-": ("US9116611", "US 9,116,611", 3),
        "098-": ("US8812994", "US 8,812,994", 3),
        "099-": ("US11895105", "US 11,895,105", 3),
    }
    for prefix, (folder, label, count) in svg_map.items():
        if path.name.startswith(prefix):
            d = ROOT / "design" / "patents" / folder
            if d.exists():
                # 圖說取自 SVG 的 <title>，由 redraw_patent.py 依 manifest 寫入真正的圖號
                for f in sorted(d.glob("fig-*.svg"), key=lambda x: int(x.stem.split("-")[1])):
                    m = re.search(r"<title>([^<]+)</title>", f.read_text(encoding="utf-8"))
                    svgs.append({"src": f"/assets/{folder}/{f.name}?v={hashlib.sha256(f.read_bytes()).hexdigest()[:8]}", "caption": m.group(1) if m else f"依 {label} 重繪"})

    # 卡片封面：挑最能看出那個細節的一張（2026-12-04 由編者在勾選頁逐張挑過）；沒列的用第 1 張。每件都要有圖，不用文字封面
    cover_fig = {
        "001-": 3, "002-": 3, "004-": 1, "005-": 2, "006-": 2, "008-": 2, "014-": 3, "015-": 3,
        "016-": 2, "018-": 3, "019-": 2, "020-": 3, "022-": 2, "027-": 2,
        "031-": 2, "032-": 3, "033-": 2, "034-": 3, "036-": 2, "038-": 2, "040-": 2,
        "060-": 2, "061-": 2, "062-": 3, "063-": 2, "065-": 2, "068-": 2, "075-": 2, "076-": 2, "078-": 3, "079-": 2,
        "049-": 2,
        "050-": 3,
        "083-": 2, "095-": 2, "088-": 3,
        "042-": 2, "044-": 2, "051-": 2, "055-": 2, "056-": 2, "057-": 3, "059-": 2,
    }
    # 第四批起：代表圖與分類記在 design/covers.json，不再改這支程式
    prefix = path.name.split("-")[0] + "-"
    spec = COVERS.get(prefix, {})
    if not svgs and spec.get("folder"):
        d = ROOT / "design" / "patents" / spec["folder"]
        for f in sorted(d.glob("fig-*.svg"), key=lambda x: int(x.stem.split("-")[1])):
            m = re.search(r"<title>([^<]+)</title>", f.read_text(encoding="utf-8"))
            svgs.append({"src": f"/assets/{spec['folder']}/{f.name}?v={hashlib.sha256(f.read_bytes()).hexdigest()[:8]}", "caption": m.group(1) if m else ""})
    if not svgs and spec.get("illustration"):
        f = ROOT / "design" / "illustrations" / spec["illustration"]
        if f.exists():
            svgs.append({"src": f"/assets/illustrations/{f.name}?v={hashlib.sha256(f.read_bytes()).hexdigest()[:8]}", "caption": "示意圖，依原件文字繪製"})
    if spec.get("cover"):
        cover_fig[prefix] = spec["cover"]
    cover = svgs[0] if svgs else None
    for prefix, n in cover_fig.items():
        if path.name.startswith(prefix):
            cover = next((s for s in svgs if s["src"].split("?")[0].endswith(f"fig-{n}.svg")), cover)

    num = path.name.split("-")[0]
    return {
        "slug": path.stem,
        "tier": "card" if len(num) >= 4 else "exhibit",
        "group": spec.get("group", ""),
        "cover": cover,
        "title": title,
        "ship": ship,
        "video": video,
        "thesis": "".join(thesis),
        "editor": editor,
        "svgs": svgs,
        "sections": sections,
        "kinds": source_kinds(sections.get("原件", [])),
        "updated": last_updated(path),
    }


_covers_path = ROOT / "design" / "covers.json"
COVERS = {k: v for k, v in json.loads(_covers_path.read_text(encoding="utf-8")).items() if not k.startswith("_")} if _covers_path.exists() else {}


def load_calendar() -> list[dict]:
    rows = list(csv.DictReader(CAL_PATH.open(encoding="utf-8"), delimiter="\t"))
    out = []
    for r in rows:
        chk = r["出貨查核"].strip()
        has_ship = bool(r["出貨原件"].strip()) and not chk.startswith(("NOTFOUND", "未找到", "待補出貨原件"))
        tier = "featured" if (has_ship and any(chk.startswith(p) for p in ("high", "med", "medium", "med-high"))) else "archive"
        if "條目已收錄" in chk:
            tier = "featured"
        out.append({
            "day": r["月日"],
            "month": int(r["月日"].split("-")[0]),
            "detail": r["細節"],
            "source": r["候選或條目"],
            "anchor": r["錨點事件"],
            "date": r["日期"],
            "patentUrl": r["原件"],
            "shipDate": r["首次出貨"],
            "shipProduct": r["出貨產品或版本"],
            "shipUrl": r["出貨原件"],
            "shipCheck": chk,
            "inventors": [x.strip() for x in r["發明人（USPTO）"].split("、") if x.strip()],
            "tier": tier,
        })
    return out


PATENT_RE = re.compile(r"US\s?(D?\s?\d{1,3}(?:,\d{3})+)")


def patent_ids(text: str) -> set[str]:
    return {re.sub(r"[\s,]", "", m) for m in PATENT_RE.findall(text)}


def _caps(n: str) -> bool:
    return any(t.isalpha() and len(t) > 2 and t.isupper() for t in re.split(r"[\s,.]+", n))


def person_keys(text: str) -> dict[str, str]:
    """從「發明人：A、B」取出拉丁字母人名。key 用名＋姓（小寫），讓 Gregory N. Christie 與 CHRISTIE, Gregory N. 對得上；值保留原件寫法。"""
    out: dict[str, str] = {}
    for grp in re.findall(r"發明人：([^。\[]*)", text):
        for raw in grp.split("、"):
            raw = raw.strip()
            if not raw or not re.fullmatch(r"[A-Za-z .,'\-]+", raw):
                continue
            name = raw
            if "," in name:
                last, first = [x.strip() for x in name.split(",", 1)]
                name = f"{first} {last}"
            toks = [t for t in re.split(r"[\s,.]+", name) if len(t) > 1]
            if len(toks) >= 2:
                k = f"{toks[0]} {toks[-1]}".lower()
                # 同一個人有多種寫法時，顯示一般大小寫、名在前的那一種
                if k not in out or ((_caps(out[k]) or "," in out[k]) and not (_caps(raw) or "," in raw)):
                    out[k] = raw
    return out


def link_kin(entries: list[dict]) -> None:
    """同樣的名字出現在哪些展品的時間線上（只比對拉丁字母寫法）。"""
    keys = {e["slug"]: person_keys("\n".join(e["sections"].get("記錄", []))) for e in entries}
    for e in entries:
        mine = keys[e["slug"]]
        kin = []
        for o in entries:
            if o is e:
                continue
            theirs = keys[o["slug"]]
            odd = lambda n: _caps(n) or "," in n
            shared = [(theirs[k] if odd(mine[k]) and not odd(theirs[k]) else mine[k]) for k in mine if k in theirs]
            if shared:
                kin.append({"slug": o["slug"], "names": shared})
        kin.sort(key=lambda x: -len(x["names"]))
        e["kin"] = kin[:4]


def link_entries(entries: list[dict], cal: list[dict]) -> None:
    """曆日列的錨點專利若出現在某篇條目的時間線或出處，就連到那篇。"""
    index = []
    for e in entries:
        text = " ".join(e["sections"].get("記錄", []) + e["sections"].get("原件", []))
        index.append((e["slug"], patent_ids(text)))
    slugs = {e["slug"][:4]: e["slug"] for e in entries}
    for r in cal:
        ids = patent_ids(r["anchor"])
        r["entry"] = next((slug for slug, pats in index if ids & pats), "")
        # 錨點專利不同、但寫的是同一個細節：連到那篇展品
        if not r["entry"] and r["detail"] in SAME_TOPIC:
            r["entry"] = slugs.get(SAME_TOPIC[r["detail"]], "")
        # 沒有展品的日子，用錨點專利的重繪圖當卡片圖（design/patents/calendar.json 記每件挑哪一張）
        r["figure"] = None
        for pid in sorted(ids):
            folder = "US" + pid
            n = CAL_FIGS.get(folder)
            f = ROOT / "design" / "patents" / folder / f"fig-{n}.svg" if n else None
            if f and f.exists():
                m = re.search(r"<title>([^<]+)</title>", f.read_text(encoding="utf-8"))
                r["figure"] = {"src": f"/assets/{folder}/{f.name}?v={hashlib.sha256(f.read_bytes()).hexdigest()[:8]}", "caption": m.group(1) if m else ""}
                break


# 曆日列與展品寫的是同一個細節，但錨點是另一件專利（2026-12-04 逐列核對過）
SAME_TOPIC = {
    "Siri Remote 觸控板": "094-",
    "Vision Pro 的注視加捏合": "076-",
    "空間音訊的頭部追蹤": "072-",
    "AirTag 精確尋找箭頭": "073-",
    "Pencil Pro 擠壓": "077-",
    "Lightning 正反都能插": "057-",
}
_cal_figs_path = ROOT / "design" / "patents" / "calendar.json"
CAL_FIGS = {k: v for k, v in json.loads(_cal_figs_path.read_text(encoding="utf-8")).items() if not k.startswith("_")} if _cal_figs_path.exists() else {}


HTML_TEMPLATE = """<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<!--HEAD-->
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23B3261E'/%3E%3Ctext x='32' y='45' font-family='Georgia,serif' font-size='38' text-anchor='middle' fill='white'%3ES%3C/text%3E%3C/svg%3E">
<style>
  :root {
    color-scheme: light dark;
    --bg-l: #FFFFFF;  --bg-d: #000000;
    --surface-l: #F5F5F7; --surface-d: #1C1C1E;
    --border-l: #E5E5EA; --border-d: #38383A;
    --ink-l: #1C1C1E; --ink-d: #F5F5F7;
    --muted-l: #6C6C70; --muted-d: #AEAEB2;
    --accent-l: #B3261E; --accent-d: #FF6B5E;
    --bg: var(--bg-l); --surface: var(--surface-l); --border: var(--border-l);
    --ink: var(--ink-l); --muted: var(--muted-l); --accent: var(--accent-l);
    --chrome: rgba(255,255,255,0.78);
    /* 圖版是紙：兩種模式都用淺色紙面，線稿才看得清 */
    --paper: #F5F5F7;
    accent-color: var(--accent);
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: var(--bg-d); --surface: var(--surface-d); --border: var(--border-d);
      --ink: var(--ink-d); --muted: var(--muted-d); --accent: var(--accent-d);
      --chrome: rgba(0,0,0,0.72);
      --paper: #E8E8ED;
    }
  }
  * { box-sizing: border-box; }
  html { -webkit-text-size-adjust: 100%; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font: 100%/1.5 -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'PingFang TC', system-ui, sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  .serif { font-family: 'New York', ui-serif, 'Songti TC', 'Noto Serif TC', serif; }
  a { color: var(--accent); text-decoration: none; }
  a:hover { text-decoration: underline; text-underline-offset: 3px; }
  :is(.sec li, .meta, .lab-note, footer) a:not([data-fn]) { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, currentColor 40%, transparent); }
  :is(.sec li, .meta, .lab-note, footer) a:not([data-fn]):hover { text-decoration-color: currentColor; }
  :where(a, button, input, select, [tabindex]):focus-visible {
    outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 6px;
  }
  :focus { scroll-margin-top: 96px; }
  .skip {
    position: absolute; left: 12px; top: -48px; z-index: 30; padding: 8px 14px; border-radius: 8px;
    background: var(--ink); color: var(--bg); font-size: 14px;
  }
  .skip:focus { top: 12px; }
  header {
    position: sticky; top: 0; z-index: 20;
    background: var(--chrome);
    backdrop-filter: blur(20px) saturate(180%);
    -webkit-backdrop-filter: blur(20px) saturate(180%);
    border-bottom: 1px solid var(--border);
    padding-top: env(safe-area-inset-top);
  }
  @media (prefers-reduced-transparency: reduce) {
    header { background: var(--bg); backdrop-filter: none; -webkit-backdrop-filter: none; }
  }
  .wrap { max-width: 1080px; margin: 0 auto; padding-inline: max(20px, env(safe-area-inset-left)) max(20px, env(safe-area-inset-right)); }
  .nav {
    display: flex; align-items: center; justify-content: space-between;
    gap: 16px; padding-block: 12px;
  }
  .brand { font-size: 21px; font-weight: 600; color: var(--ink); letter-spacing: -0.01em; flex-shrink: 0; }
  .brand:hover { text-decoration: none; }
  .tabs { display: flex; gap: 6px; overflow-x: auto; scrollbar-width: none; margin-right: -4px; padding: 2px 4px 2px 2px; }
  .tabs::-webkit-scrollbar { display: none; }
  .tab {
    display: inline-flex; align-items: center; min-height: 36px; white-space: nowrap;
    border-radius: 999px; padding: 0 14px; font-size: 14px; color: var(--ink);
    transition: background-color .15s ease-out, scale .1s ease-out;
  }
  .tab:hover { background: var(--surface); text-decoration: none; }
  .tab:active { scale: 0.97; }
  .tab[aria-current="page"] { background: var(--ink); color: var(--bg); font-weight: 600; }
  @media (max-width: 560px) {
    .nav { flex-direction: column; align-items: stretch; gap: 8px; padding-block: 10px 8px; }
    .tabs { margin-inline: -4px; }
  }
  main { padding: 56px 0 120px; }
  main:focus { outline: none; }
  h1:focus { outline: none; }

  /* 頁首大字 */
  .hero { margin-bottom: 56px; max-width: 46rem; }
  .hero h1 {
    font-size: clamp(2.5rem, 1.6rem + 3.8vw, 4.5rem); line-height: 1.08; letter-spacing: -0.025em;
    margin: 0 0 20px; font-weight: 600; text-wrap: balance;
  }
  .hero p { font-size: clamp(1.0625rem, 1rem + 0.35vw, 1.3125rem); line-height: 1.7; color: var(--muted); margin: 0; text-wrap: pretty; }

  /* 分段控制 */
  .seg {
    display: inline-flex; gap: 2px; padding: 3px; border-radius: 12px; background: var(--surface);
    max-width: 100%; overflow-x: auto; scrollbar-width: none;
  }
  .seg::-webkit-scrollbar { display: none; }
  .seg button {
    appearance: none; border: 0; background: transparent; color: var(--ink); font: inherit; font-size: 14px;
    min-height: 34px; padding: 0 16px; border-radius: 9px; cursor: pointer; white-space: nowrap;
    transition: background-color .2s ease-out, scale .1s ease-out;
  }
  .seg button:active { scale: 0.97; }
  .seg button[aria-pressed="true"] { background: var(--bg); font-weight: 600; box-shadow: 0 1px 3px rgb(0 0 0 / 0.12), 0 0 0 0.5px rgb(0 0 0 / 0.04); }
  @media (prefers-color-scheme: dark) { .seg button[aria-pressed="true"] { background: #3A3A3C; } }
  .toolbar { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between; margin-bottom: 32px; }
  .count { font-size: 14px; color: var(--muted); font-variant-numeric: tabular-nums; }


  /* 今天 */
  .today {
    display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); gap: clamp(24px, 4vw, 56px); align-items: center;
    margin: 0 0 96px; padding: clamp(20px, 3vw, 32px); border-radius: 28px; background: var(--surface);
  }
  .today-plate {
    aspect-ratio: 4 / 3; background: var(--paper); border-radius: 18px; display: flex; align-items: center; justify-content: center;
    padding: 28px; overflow: hidden;
  }
  .today-plate img { width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; }
  .leaf { display: flex; flex-direction: column; align-items: center; color: #1C1C1E; line-height: 1; }
  .leaf-m { font-size: clamp(1.125rem, 1rem + 0.6vw, 1.5rem); color: var(--accent-l); letter-spacing: 0.04em; }
  .leaf-d { font-size: clamp(6rem, 4rem + 8vw, 10rem); font-weight: 600; letter-spacing: -0.04em; margin-top: 8px; font-variant-numeric: lining-nums; }
  .today-body { padding-right: clamp(0px, 2vw, 24px); }
  .today-date { font-size: clamp(1.125rem, 1rem + 0.4vw, 1.375rem); font-weight: 600; margin: 0 0 14px; color: var(--accent); letter-spacing: -0.005em; }
  .today-lead { margin: -6px 0 14px; font-size: 15px; color: var(--muted); }
  .today-name { font-size: clamp(1.875rem, 1.3rem + 2.2vw, 2.75rem); line-height: 1.15; letter-spacing: -0.025em; margin: 0 0 16px; font-weight: 600; text-wrap: balance; }
  .today-text { font-size: 17px; line-height: 1.7; margin: 0 0 12px; text-wrap: pretty; }
  .today-names { font-size: 15px; line-height: 1.6; color: var(--muted); margin: 0; }
  .today-foot { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px 24px; margin-top: 28px; }
  .today-link {
    display: inline-flex; align-items: center; min-height: 44px; padding: 0 22px; border-radius: 999px;
    background: var(--ink); color: var(--bg); font-size: 15px; font-weight: 600; transition: scale .1s ease-out, opacity .15s ease-out;
  }
  .today-link:hover { text-decoration: none; opacity: .88; }
  .today-link:active { scale: 0.97; }
  .today-cite { font-size: 12px; color: var(--muted); }
  .today-cite:hover { color: var(--accent); }
  @media (max-width: 760px) {
    .today { grid-template-columns: 1fr; border-radius: 24px; margin-bottom: 72px; }
    .today-body { padding: 0 4px 4px; }
  }
  .gallery-head h2 { font-size: clamp(1.5rem, 1.3rem + 0.8vw, 2rem); margin: 0; font-weight: 600; letter-spacing: -0.015em; }

  /* 展廳 */
  .cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 56px 28px; }
  .card { display: flex; flex-direction: column; color: var(--ink); border-radius: 16px; }
  .mini-head { margin: 88px 0 6px; font-size: clamp(1.5rem, 1.2rem + 1vw, 1.875rem); letter-spacing: -0.01em; }
  .mini-lead { margin: 0 0 28px; color: var(--muted); }
  .cards.mini { grid-template-columns: repeat(auto-fill, minmax(min(100%, 150px), 1fr)); gap: 32px 16px; }
  .cards.mini .card-body p { display: none; }
  .cards.mini h2 { font-size: 1.0625rem; line-height: 1.35; }
  .cards.mini .when { font-size: 12px; text-wrap: balance; }
  .card:hover { text-decoration: none; }
  .card-plate {
    aspect-ratio: 4 / 3; background: var(--paper); border-radius: 16px; overflow: hidden;
    display: flex; align-items: center; justify-content: center; padding: 22px;
    transition: box-shadow .3s ease-out;
  }
  .card-plate img { width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; transition: scale .4s cubic-bezier(.2,.8,.2,1); }
  .card:hover .card-plate { box-shadow: 0 14px 40px rgb(0 0 0 / 0.10); }
  .card:hover .card-plate img { scale: 1.03; }
  .card:active .card-plate { scale: 0.99; }
  .card-plate.type { flex-direction: column; gap: 10px; color: #1C1C1E; }
  .card-plate.type .name { font-size: clamp(1.75rem, 1.2rem + 2vw, 2.375rem); line-height: 1.15; letter-spacing: -0.02em; text-align: center; text-wrap: balance; }
  .card-body { padding: 18px 4px 0; }
  .no { font-size: 13px; color: var(--muted); font-variant-numeric: tabular-nums; letter-spacing: 0.02em; }
  .card h2 { font-size: 21px; line-height: 1.35; letter-spacing: -0.01em; margin: 6px 0 8px; font-weight: 600; text-wrap: balance; }
  .card p { font-size: 15px; line-height: 1.65; color: var(--muted); margin: 0; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
  .card .when { margin-top: 10px; font-size: 13px; color: var(--muted); }

  /* 條目 */
  .entry-view { max-width: 44rem; margin: 0 auto; }
  .back-btn { display: inline-flex; align-items: center; gap: 4px; min-height: 36px; margin-bottom: 32px; font-size: 15px; }
  .entry-view h1 { font-size: clamp(2.125rem, 1.5rem + 2.6vw, 3.25rem); line-height: 1.12; letter-spacing: -0.025em; margin: 6px 0 16px; text-wrap: balance; font-weight: 600; }
  .shipped { font-size: 15px; color: var(--muted); }
  .kinds { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-top: 10px; font-size: 13px; color: var(--muted); }
  .kinds > span { margin-right: 4px; }
  .kind { padding: 3px 10px; border-radius: 999px; background: color-mix(in srgb, var(--ink) 6%, transparent); }
  .kin ul { list-style: none; padding: 0; margin: 0; display: grid; gap: 8px; }
  .kin a { display: block; padding: 12px 14px; border-radius: 12px; background: color-mix(in srgb, var(--ink) 4%, transparent); color: inherit; text-decoration: none; }
  .kin a strong { display: block; font-size: 17px; }

  .updated { margin-top: 32px; font-size: 13px; color: var(--muted); }
  .thesis { font-size: clamp(1.3125rem, 1.15rem + 0.7vw, 1.625rem); line-height: 1.6; margin: 32px 0 20px; text-wrap: pretty; }
  .byline { font-size: 14px; color: var(--muted); }
  .watch { display: inline-block; margin-top: 12px; font-size: 15px; color: var(--accent, inherit); }
  .byline a { color: inherit; text-decoration: underline; text-decoration-color: color-mix(in srgb, currentColor 35%, transparent); text-underline-offset: 3px; }
  .stage-wide { margin: 48px 0; }
  .sec { margin-top: 64px; }
  .sec h2 { font-size: 24px; letter-spacing: -0.01em; margin: 0 0 20px; font-weight: 600; }
  .sec ul { list-style: none; padding: 0; margin: 0; }
  .body { font-size: 17px; line-height: 1.75; }

  .plates {
    display: grid; grid-auto-flow: column; grid-auto-columns: minmax(200px, calc((100% - 32px) / 3)); gap: 16px;
    margin: 48px 0 0; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; padding-bottom: 4px;
  }
  .plates::-webkit-scrollbar { display: none; }
  .plate-item { scroll-snap-align: start; }
  @media (max-width: 560px) { .plates { grid-auto-columns: 72%; margin-inline: -20px; padding-inline: 20px; scroll-padding-inline: 20px; } }
  .plate-item { margin: 0; }
  .plate-item .paper { aspect-ratio: 3 / 4; background: var(--paper); border-radius: 12px; padding: 16px; display: flex; }
  .plate-item img { width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; }
  .plate-item figcaption { margin-top: 10px; font-size: 13px; color: var(--muted); text-align: center; }

  .timeline li { display: grid; grid-template-columns: 5.5rem 1fr; gap: 20px; padding: 18px 0; border-top: 1px solid var(--border); }
  .timeline li:first-child { border-top: 0; padding-top: 0; }
  .t-year { font-size: 22px; line-height: 1.2; font-variant-numeric: tabular-nums; }
  .t-day { display: block; margin-top: 4px; font-size: 13px; color: var(--muted); font-family: -apple-system, BlinkMacSystemFont, system-ui, sans-serif; }
  @media (max-width: 520px) { .timeline li { grid-template-columns: 1fr; gap: 6px; } .t-day { display: inline; margin-left: 8px; } }

  .voices li { padding: 20px 0; border-top: 1px solid var(--border); }
  .voices li:first-child { border-top: 0; padding-top: 0; }
  .who { display: block; font-size: 14px; color: var(--muted); margin-bottom: 6px; }
  .questions li { font-size: 19px; line-height: 1.6; padding: 6px 0; }

  .fn { font-size: 0.68em; vertical-align: super; line-height: 0; margin-left: 2px; font-variant-numeric: tabular-nums; font-family: -apple-system, system-ui, sans-serif; }
  .fn a { padding: 0 2px; }
  details.sources { margin-top: 64px; border-top: 1px solid var(--border); padding-top: 20px; }
  details.sources summary { cursor: pointer; font-size: 15px; color: var(--muted); list-style: none; display: inline-flex; align-items: center; gap: 8px; min-height: 36px; }
  details.sources summary::-webkit-details-marker { display: none; }
  details.sources summary::before { content: '›'; display: inline-block; transition: rotate .2s ease-out; font-size: 18px; }
  details.sources[open] summary::before { rotate: 90deg; }
  details.sources ol { margin: 12px 0 0; padding: 0; list-style: none; }
  details.sources li { display: grid; grid-template-columns: 2rem 1fr; padding: 8px 0; font-size: 14px; line-height: 1.6; color: var(--muted); overflow-wrap: anywhere; scroll-margin-top: 96px; border-radius: 6px; transition: background-color .6s ease-out; }
  details.sources li.hit { background: color-mix(in srgb, var(--accent) 10%, transparent); }
  details.sources a { color: var(--muted); text-decoration: underline; text-decoration-color: color-mix(in srgb, currentColor 35%, transparent); text-underline-offset: 3px; }
  .sec li a:not([data-fn]) { text-decoration: underline; text-decoration-color: color-mix(in srgb, currentColor 40%, transparent); text-underline-offset: 3px; }

  .next { display: flex; justify-content: space-between; gap: 16px; margin-top: 80px; padding-top: 24px; border-top: 1px solid var(--border); }
  .next a { display: flex; flex-direction: column; gap: 4px; max-width: 48%; color: var(--ink); }
  .next a:hover { text-decoration: none; }
  .next a:hover strong { color: var(--accent); }
  .next a.r { text-align: right; margin-left: auto; }
  .next span { font-size: 13px; color: var(--muted); }
  .next strong { font-size: 17px; font-weight: 600; line-height: 1.4; transition: color .15s ease-out; }

  /* 曆日 */
  input[type="search"] {
    border: 0; border-radius: 10px; padding: 0 14px; min-height: 38px; font: inherit; font-size: 16px;
    background: var(--surface); color: var(--ink); min-width: min(100%, 260px);
  }
  .month { margin-top: 48px; }
  .month h2 { font-size: 24px; margin: 0 0 8px; font-weight: 600; letter-spacing: -0.01em; }
  .row { display: grid; grid-template-columns: 5rem 1fr; gap: 20px; padding: 18px 0; border-top: 1px solid var(--border); }
  .day { font-size: 20px; line-height: 1.3; font-variant-numeric: tabular-nums; }
  .detail-title { font-size: 17px; font-weight: 600; line-height: 1.45; }
  .detail-title a { color: var(--ink); }
  .row .meta { font-size: 14px; color: var(--muted); line-height: 1.6; margin-top: 4px; }
  .row .meta a { color: inherit; text-decoration: underline; text-decoration-color: color-mix(in srgb, currentColor 30%, transparent); text-underline-offset: 3px; }
  .row .meta a:hover { color: var(--accent); }
  .names { margin-top: 6px; font-size: 14px; line-height: 1.7; }
  .inv-btn { appearance: none; border: 0; background: none; padding: 2px 0; margin-right: 10px; font: inherit; color: var(--ink); cursor: pointer; min-height: 24px; text-align: left; }
  .inv-btn:hover { color: var(--accent); text-decoration: underline; text-underline-offset: 3px; }
  .filter-note .inv-btn { color: var(--accent); }
  .names .more { color: var(--muted); }
  .empty { padding: 64px 0; text-align: center; color: var(--muted); font-size: 17px; }
  .filter-note { display: flex; align-items: center; gap: 12px; margin: -16px 0 24px; font-size: 15px; }

  /* 人物 */
  .people { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 240px), 1fr)); gap: 0 28px; }
  .person {
    appearance: none; border: 0; border-top: 1px solid var(--border); background: none; font: inherit; color: var(--ink);
    text-align: left; padding: 16px 0; cursor: pointer; display: flex; justify-content: space-between; align-items: baseline; gap: 12px;
  }
  .person:hover .pname { color: var(--accent); }
  .pname { font-size: 17px; font-weight: 600; transition: color .15s ease-out; }
  .pcount { font-size: 13px; color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }

  /* 關於 */
  .prose { font-size: 18px; line-height: 1.8; max-width: 38rem; }
  .prose h2 { font-size: 24px; margin: 56px 0 12px; font-weight: 600; letter-spacing: -0.01em; }
  .prose p { margin: 0 0 16px; }

  .nowrap { white-space: nowrap; }
/* 比較設計學 */
  .evo-list { list-style: none; margin: 0; padding: 4px 0 12px; display: grid; grid-auto-flow: column; grid-auto-columns: minmax(10.5rem, 1fr); gap: 0; overflow-x: auto; scroll-snap-type: x mandatory; overscroll-behavior-x: contain; }
  .evo-list li { position: relative; scroll-snap-align: start; padding: 28px 20px 0 0; display: flex; flex-direction: column; gap: 4px; }
  .evo-list li::before { content: ''; position: absolute; top: 9px; left: 0; right: 0; height: 2px; background: var(--border); }
  .evo-list li::after { content: ''; position: absolute; top: 4px; left: 0; width: 12px; height: 12px; border-radius: 50%; background: var(--bg); box-shadow: inset 0 0 0 2px var(--muted); }
  .evo-list li:last-child::after { background: var(--accent); box-shadow: none; }
  .evo-list li:last-child::before { right: auto; width: 12px; }
  .evo-year { font-size: 28px; line-height: 1.1; letter-spacing: -0.01em; font-variant-numeric: tabular-nums; }
  .evo-list strong { font-size: 16px; font-weight: 600; line-height: 1.45; margin-top: 4px; }
  .evo-body { font-size: 15px; line-height: 1.6; color: var(--muted); }
  .same-note { font-size: 15px; color: var(--muted); line-height: 1.6; margin: -8px 0 28px; }
  .axis { position: relative; height: 44px; margin: 0 6px 20px; }
  .axis-line { position: absolute; left: 0; right: 0; top: 10px; height: 2px; background: var(--border); }
  .axis-dot { position: absolute; top: 4px; width: 14px; height: 14px; margin-left: -7px; border-radius: 50%; background: var(--bg); box-shadow: inset 0 0 0 2px var(--ink); }
  .axis-dot.apple { background: var(--accent); box-shadow: none; }
  .axis-y { position: absolute; top: 24px; font-size: 13px; color: var(--muted); font-variant-numeric: tabular-nums; transform: translateX(-2px); }
  .axis-y.end { transform: translateX(-100%); }
  .same-list { list-style: none; margin: 0; padding: 0; }
  .same-list li { display: grid; grid-template-columns: 9rem 1fr; column-gap: 20px; row-gap: 2px; padding: 16px 0; border-top: 1px solid var(--border); }
  .same-list li > * { grid-column: 2; }
  .same-list .same-when { grid-column: 1; grid-row: 1 / span 3; font-size: 14px; color: var(--muted); font-variant-numeric: tabular-nums; padding-top: 2px; }
  .same-org { justify-self: start; font-size: 12px; font-weight: 600; letter-spacing: .02em; padding: 2px 10px; border-radius: 999px; background: color-mix(in srgb, var(--ink) 7%, transparent); }
  .same-list li.apple .same-org { background: color-mix(in srgb, var(--accent) 12%, transparent); color: var(--accent); }
  .same-list strong { font-size: 17px; font-weight: 600; line-height: 1.45; margin-top: 4px; }
  .same-body { font-size: 16px; line-height: 1.65; color: var(--muted); }
  @media (max-width: 520px) { .same-list li { grid-template-columns: 1fr; } .same-list li > *, .same-list .same-when { grid-column: 1; grid-row: auto; } }

  /* 讀者補充 */
  .visually-hidden:where(:not(:focus-within, :active)) { position: absolute !important; clip-path: inset(50%) !important; overflow: hidden !important; width: 1px !important; height: 1px !important; margin: -1px !important; padding: 0 !important; border: 0 !important; white-space: nowrap !important; }
  .questions li { display: block; }
  .q-help { display: inline-flex; align-items: center; min-height: 32px; margin-left: 4px; padding: 0 12px; border-radius: 999px; font-size: 13px; font-family: -apple-system, BlinkMacSystemFont, system-ui, sans-serif; color: var(--accent); background: color-mix(in srgb, var(--accent) 8%, transparent); vertical-align: 2px; white-space: nowrap; transition: background-color .15s ease-out, scale .1s ease-out; }
  .sec li a.q-help, .ask a.q-help { text-decoration: none; }
  .q-help:hover { background: color-mix(in srgb, var(--accent) 14%, transparent); }
  .q-help:active { scale: 0.97; }
  .updated a { color: inherit; text-decoration: underline; text-decoration-color: color-mix(in srgb, currentColor 35%, transparent); text-underline-offset: 3px; }
  .updated a:hover { color: var(--accent); }
  .foot-links { margin: 0 0 8px; }
  .ask { margin-top: 32px; padding: clamp(20px, 4vw, 28px); border-radius: 22px; background: var(--surface); }
  .ask h3 { margin: 0 0 4px; font-size: 19px; font-weight: 600; letter-spacing: -0.01em; }
  .ask-note, .ask-fine, .ask-wait { font-size: 14px; color: var(--muted); line-height: 1.6; margin: 0; }
  .ask-form { display: flex; gap: 8px; margin: 16px 0 0; }
  .ask-form input { flex: 1; min-width: 0; border: 0; border-radius: 12px; padding: 0 14px; min-height: 44px; font: inherit; font-size: 16px; background: var(--bg); color: var(--ink); box-shadow: 0 0 0 1px var(--border); }
  .ask-form .lab-btn { min-height: 44px; padding: 0 20px; }
  .ask-out:not(:empty) { margin-top: 20px; }
  .ask-a .ask-q { font-size: 14px; color: var(--muted); margin: 0 0 6px; }
  .ask-a .serif { font-size: 18px; line-height: 1.75; margin: 0 0 8px; }
  .ask-qs { list-style: none; padding: 0; margin: 0 0 8px; }
  .ask-qs li { font-size: 17px; line-height: 1.6; padding: 6px 0; }
  .ask-more { margin-top: 16px; }
  .ask[aria-busy] .ask-wait { animation: breathe 1.6s ease-in-out infinite alternate; }
  @keyframes breathe { from { opacity: 1; } to { opacity: .45; } }
  .contribute .thesis { margin-bottom: 40px; }
  .cform { display: grid; gap: 28px; font-size: 16px; line-height: 1.6; }
  .field { display: grid; gap: 6px; margin: 0; padding: 0; border: 0; min-width: 0; }
  .field > label, .field legend, .field.two label { font-size: 15px; font-weight: 600; padding: 0; }
  .field legend { margin-bottom: 6px; }
  .field.two { grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); gap: 20px; }
  .field.two > div { display: grid; gap: 6px; align-content: start; }
  .cform .hint { font-size: 14px; color: var(--muted); line-height: 1.6; margin: 0; }
  .cform :where(input[type="text"], select, textarea) { width: 100%; border: 0; border-radius: 12px; padding: 10px 14px; min-height: 44px; font: inherit; font-size: 16px; background: var(--surface); color: var(--ink); box-shadow: 0 0 0 1px transparent; transition: box-shadow .15s ease-out; }
  .cform textarea { field-sizing: content; min-block-size: 6lh; max-block-size: 18lh; resize: vertical; line-height: 1.6; }
  .cform :is(input, select, textarea):focus-visible { outline: none; box-shadow: 0 0 0 2px var(--accent); }
  .cform .err { display: none; margin: 0; font-size: 14px; color: var(--accent); }
  .cform textarea:is(:user-invalid, .tried:invalid) { box-shadow: 0 0 0 2px var(--accent); }
  .cform textarea:is(:user-invalid, .tried:invalid) + .err { display: block; }
  .choices { display: grid; gap: 4px; }
  .choice { display: flex; align-items: center; gap: 10px; min-height: 40px; font-size: 16px; cursor: pointer; }
  .choice input { width: 20px; height: 20px; margin: 0; flex: none; }
  .hp { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
  .send { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px; }
  .send button { border: 0; cursor: pointer; font-family: inherit; }
  .send button:disabled { opacity: .5; cursor: default; }
  .cstatus { margin: 0; font-size: 14px; color: var(--muted); }
  .asked { padding: 16px 20px; border-radius: 16px; background: var(--surface); }
  .asked span { font-size: 13px; color: var(--muted); }
  .asked p { margin: 4px 0 0; font-size: 18px; line-height: 1.6; }
  .cdone { padding: 28px; border-radius: 22px; background: var(--surface); }
  .cdone h2 { margin-top: 0 !important; }
  .prompt-box { position: relative; border-radius: 16px; background: var(--surface); padding: 18px 20px 60px; }
  .prompt-box pre { margin: 0; white-space: pre-wrap; font: 15px/1.7 -apple-system, BlinkMacSystemFont, system-ui, sans-serif; color: var(--ink); }
  .prompt-box .copy { position: absolute; right: 14px; bottom: 12px; display: flex; align-items: center; gap: 10px; flex-direction: row-reverse; }
  .copy-btn { min-height: 36px; }
  .tip { font-size: 13px; color: var(--muted); }

  /* 互動展品 */
  .lab { margin: 48px 0; padding: clamp(20px, 4vw, 36px); border-radius: 22px; background: var(--surface); }
  .lab-head { display: flex; flex-direction: column; gap: 6px; margin-bottom: 24px; }
  .lab-title { font-size: 19px; font-weight: 600; letter-spacing: -0.01em; line-height: 1.4; text-wrap: balance; }
  .lab-note { font-size: 14px; color: var(--muted); line-height: 1.6; }
  .lab-controls { display: flex; gap: 8px 12px; flex-wrap: wrap; align-items: center; justify-content: center; margin-top: 20px; font-size: 14px; }
  .lab-btn {
    border: 0; background: var(--bg); color: var(--ink); font-family: inherit;
    border-radius: 999px; padding: 0 16px; min-height: 36px; font-size: 14px; cursor: pointer;
    box-shadow: 0 0 0 1px var(--border); transition: box-shadow .15s ease-out, scale .1s ease-out;
  }
  .lab-btn:active { scale: 0.97; }
  .lab-btn.on { box-shadow: 0 0 0 1.5px var(--accent); color: var(--accent); font-weight: 600; }
  .cite { display: none; }
  .lab-cite { margin-top: 16px; text-align: center; font-size: 12px; color: var(--muted); }
  .lab > .lab-note[style] { margin-top: 20px !important; text-align: center; font-size: 15px; color: var(--ink); opacity: .85; text-wrap: balance; }

  .bounce-stage {
    width: 100%; max-width: 340px; height: 220px; margin: 0 auto; overflow: hidden;
    background: var(--bg); border: 1px solid var(--border); border-radius: 12px;
    position: relative; touch-action: none; user-select: none; cursor: grab;
  }
  .bounce-list { position: absolute; left: 0; right: 0; top: 0; will-change: transform; }
  .bounce-item { padding: 11px 16px; border-bottom: 1px solid var(--border); font-size: 14px; display: flex; justify-content: space-between; }
  .bounce-item span { color: var(--muted); font-size: 12px; }

  .unlock-stage {
    width: 100%; max-width: 340px; margin: 0 auto; padding: 24px 18px;
    background: #1C1C1E; color: #FFFFFF; border-radius: 14px; text-align: center; user-select: none;
  }
  .unlock-track {
    position: relative; height: 48px; border-radius: 24px; background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2); margin-top: 16px; overflow: hidden; touch-action: none;
  }
  .unlock-label {
    position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
    font-size: 14px; color: rgba(255,255,255,0.7); pointer-events: none; padding-left: 36px;
  }
  .unlock-knob {
    position: absolute; left: 4px; top: 4px; width: 40px; height: 40px; border-radius: 20px;
    background: #FFFFFF; color: #1C1C1E; display: flex; align-items: center; justify-content: center;
    font-weight: 600; cursor: grab;
  }

  .edge-stage {
    width: 100%; max-width: 380px; height: 220px; margin: 0 auto; border-radius: 14px;
    background: #141416; position: relative; display: flex; align-items: center; justify-content: center;
    overflow: hidden; transition: box-shadow .18s;
  }
  .edge-ring {
    position: absolute; inset: 0; border-radius: 14px; pointer-events: none;
    border: 14px solid rgba(255, 246, 232, 0.92);
    box-shadow: inset 0 0 28px rgba(255, 246, 232, 0.65);
    transition: border-width .12s, opacity .18s;
  }
  .edge-face {
    width: 72px; height: 72px; border-radius: 36px; background: #2C2C2E; color: #E5E5EA;
    display: flex; align-items: center; justify-content: center; font-size: 12px; z-index: 1;
    transition: filter .18s;
  }
  /* 動態：規則見 design/MOTION.md */
  :root { --ease-out: cubic-bezier(.2,.8,.2,1); }
  @keyframes vt-out { to { opacity: 0; } }
  @keyframes vt-in { from { opacity: 0; } }
  ::view-transition-old(root) { animation: 160ms ease-out both vt-out; }
  ::view-transition-new(root) { animation: 240ms ease-out 60ms both vt-in; }
  /* 頂列不參與淡入淡出：選取膠囊與短標題在轉場中照常動 */
  header { view-transition-name: site-header; }
  ::view-transition-old(site-header) { display: none; }
  ::view-transition-new(site-header) { animation: none; }
  /* 卡片上的專利圖 ↔ 展品頁首大圖；名稱 ↔ 大標題 */
  ::view-transition-group(plate-bg), ::view-transition-group(plate-img) { animation-duration: 420ms; animation-timing-function: var(--ease-out); }
  ::view-transition-group(plate-title) { animation-duration: 380ms; animation-timing-function: var(--ease-out); }
  ::view-transition-old(plate-img), ::view-transition-new(plate-img) { width: 100%; height: 100%; object-fit: contain; }
  ::view-transition-old(plate-bg), ::view-transition-new(plate-bg) { width: 100%; height: 100%; }
  ::view-transition-old(plate-title) { animation: 150ms ease-out both vt-out; }
  ::view-transition-new(plate-title) { animation: 260ms ease-out 90ms both vt-in; }
  ::view-transition-group(*.card) { animation-duration: 360ms; animation-timing-function: var(--ease-out); }
  .vt-src .card-plate { view-transition-name: plate-bg; }
  .vt-src .card-plate img { view-transition-name: plate-img; }
  .vt-src h2 { view-transition-name: plate-title; }
  .card h2 { width: fit-content; }

  /* 展品頁以專利圖開場 */
  .hero-plate { margin: 0 calc(50% - min(50vw - 20px, 520px)) 32px; }
  .hero-plate .paper {
    view-transition-name: plate-bg;
    aspect-ratio: 16 / 10; max-height: min(540px, 52svh); width: 100%; background: var(--paper); border-radius: 24px;
    display: flex; align-items: center; justify-content: center; padding: clamp(20px, 4vw, 48px);
  }
  .hero-plate img { view-transition-name: plate-img; width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; }
  .entry-view h1 { view-transition-name: plate-title; width: fit-content; }
  @media (max-width: 560px) { .hero-plate .paper { aspect-ratio: 4 / 3; border-radius: 20px; } }
  /* 點圖放大：像「照片」App 那樣滿版看，再點一下放大細節 */
  button.paper { border: 0; font: inherit; color: inherit; cursor: zoom-in; width: 100%; }
  button.paper:active { scale: .98; transition: scale 100ms var(--ease-out); }
  .viewer {
    width: 100vw; height: 100dvh; max-width: none; max-height: none; margin: 0; padding: 0; border: 0;
    background: var(--paper); color: #1d1d1f;
    display: none; grid-template-rows: 1fr auto;
    opacity: 0; transition: opacity 240ms var(--ease-out), display 240ms allow-discrete, overlay 240ms allow-discrete;
  }
  .viewer[open] { display: grid; opacity: 1; }
  @starting-style { .viewer[open] { opacity: 0; } }
  .viewer::backdrop { background: transparent; }
  .viewer-stage { overflow: hidden; padding: 72px 24px 8px; min-height: 0; }
  .viewer-stage img { display: block; width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; cursor: zoom-in; }
  .viewer.zoomed .viewer-stage { overflow: auto; overscroll-behavior: contain; }
  .viewer.zoomed .viewer-stage img { width: 240%; height: 240%; cursor: zoom-out; }
  @media (prefers-reduced-motion: no-preference) {
    .viewer .viewer-stage img { transition: scale 320ms var(--ease-out); }
    @starting-style { .viewer[open] .viewer-stage img { scale: .94; } }
  }
  .viewer-bar { display: flex; align-items: center; justify-content: center; gap: 16px; padding: 12px 20px calc(16px + env(safe-area-inset-bottom)); }
  .viewer-cap { margin: 0; font-size: 14px; color: #6e6e73; text-align: center; max-width: 60ch; }
  .viewer-prev, .viewer-next, .viewer-close {
    border: 0; background: rgba(0,0,0,.06); color: #1d1d1f; font: inherit; cursor: pointer;
    min-width: 44px; min-height: 44px; border-radius: 22px;
  }
  .viewer-prev, .viewer-next { font-size: 24px; line-height: 1; }
  .viewer-prev[hidden], .viewer-next[hidden] { display: none; }
  .viewer-close { position: absolute; top: calc(12px + env(safe-area-inset-top)); right: 16px; padding: 0 18px; font-size: 16px; font-weight: 600; }
  .viewer :focus-visible { outline: 2px solid var(--accent, #b3261e); outline-offset: 2px; }

  /* 分頁的選取膠囊：滑到新的分頁 */
  .tabs { position: relative; }
  .tab { position: relative; z-index: 1; }
  .tab-pill { position: absolute; top: 2px; left: 0; height: 36px; width: var(--w, 0); translate: var(--x, 0) 0; border-radius: 999px; background: var(--ink); opacity: 0; pointer-events: none; }
  .tabs.has-pill .tab-pill { opacity: 1; }
  .tabs.has-pill .tab[aria-current="page"] { background: transparent; }
  .tabs.ready .tab-pill { transition: translate .32s var(--ease-out), width .32s var(--ease-out); }
  .tabs.ready .tab { transition: color .2s ease-out, background-color .15s ease-out, scale .1s ease-out; }
  @media (prefers-reduced-motion: reduce) { .tabs.ready .tab-pill { transition: none; } }

  /* 往下捲過大標題，頂列換成這一頁的短標題（iOS 導覽列的大標題收合） */
  .brand-slot { position: relative; display: flex; align-items: center; min-width: 0; }
  .brand { transition: opacity .2s ease-out; }
  .nav-title {
    position: absolute; left: 0; top: 50%; translate: 0 -50%; width: max-content; max-width: min(60vw, 520px);
    font-size: 17px; font-weight: 600; letter-spacing: -0.01em; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    opacity: 0; pointer-events: none; transition: opacity .2s ease-out, translate .2s var(--ease-out);
  }
  header.titled .brand { opacity: 0; pointer-events: none; }
  header.titled .nav-title { opacity: 1; }
  @media (prefers-reduced-motion: no-preference) {
    .nav-title { translate: 0 calc(-50% + 8px); }
    header.titled .nav-title { translate: 0 -50%; }
  }
  @media (min-width: 561px) and (max-width: 760px) { .nav-title { max-width: calc(100vw - 400px); } }

  /* 捲到時，每一條從下方淡入；只跟著捲動，不另外計時 */
  @keyframes rise { from { opacity: 0; translate: 0 12px; } }
  @media (prefers-reduced-motion: no-preference) {
    @supports (animation-timeline: view()) {
      .timeline li, .voices li, .questions li, .kin li, .evo-list li, .same-list li, .plate-item, .cards .card-plate, .cards .card-body {
        animation: rise linear both; animation-timeline: view(); animation-range: entry 0% entry 60%;
      }
    }
  }
  .card:active .card-plate { scale: 0.98; }

  /* 縮圖：讓讀者靠圖認得展品 */
  .kin a { display: grid; grid-template-columns: 64px 1fr; gap: 14px; align-items: center; }
  .kin .kthumb { width: 64px; aspect-ratio: 1; background: var(--paper); border-radius: 10px; padding: 6px; display: flex; }
  .kin .kthumb img { width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; }
  .kin a .ktext > span { display: block; margin-top: 2px; font-size: 13px; color: var(--muted); }
  .next .nthumb { width: 112px; aspect-ratio: 4 / 3; object-fit: contain; background: var(--paper); border-radius: 10px; padding: 8px; margin-bottom: 8px; mix-blend-mode: normal; }
  .next a.r .nthumb { margin-left: auto; }
  @media (prefers-reduced-motion: reduce) {
    ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; }
    .card, .tab, .lab-btn { transition: none; }
    .card:hover { translate: none; }
  }
  footer.site { padding-block: 32px 48px; color: var(--muted); font-size: 13px; line-height: 1.6; border-top: 1px solid var(--border); }
</style>
</head>
<body>
<a class="skip" href="#app">跳到內容</a>
<header>
  <div class="wrap nav">
    <div class="brand-slot"><a class="brand serif" href="/">Signature</a><span class="nav-title serif" aria-hidden="true"></span></div>
    <nav class="tabs" aria-label="主要">
      <span class="tab-pill" aria-hidden="true"></span>
      <a class="tab" data-view="exhibition" href="/">展品</a>
      <a class="tab" data-view="calendar" href="/calendar/">曆日</a>
      <a class="tab" data-view="people" href="/people/">人物</a>
      <a class="tab" data-view="about" href="/about/">關於</a>
    </nav>
  </div>
</header>

<main class="wrap" id="app" tabindex="-1"><!--APP--></main>
<dialog class="viewer" aria-label="專利圖">
  <div class="viewer-stage"><img alt=""></div>
  <div class="viewer-bar">
    <button class="viewer-prev" type="button" aria-label="上一張">‹</button>
    <p class="viewer-cap"></p>
    <button class="viewer-next" type="button" aria-label="下一張">›</button>
  </div>
  <button class="viewer-close" type="button">完成</button>
</dialog>

<footer class="wrap site">
  <p class="foot-links"><a href="/contribute/">一起補上出處</a>　·　<a href="/llms.txt">給 AI 助理的導覽</a></p>
  Signature 是獨立的研究計畫，與 Apple Inc. 無關。Apple 與各產品名稱是 Apple Inc. 的商標。專利圖由 Signature 依公開的專利原圖重繪。
</footer>

<script src="/data.js"></script>
<script>
const { entries, calendar } = window.SIGNATURE_DATA;
const app = document.getElementById('app');
let state = { view: 'exhibition', entrySlug: null, month: 'all', tier: 'featured', q: '', pq: '', gallery: 'all', person: '' };

const GALLERY_MAP = {
  ui: ['001-','002-','004-','005-','006-','007-','019-','020-','021-','022-','023-','024-','031-','032-','033-','034-','035-','038-','039-','041-','042-','043-','044-','045-','046-','047-','048-','049-','050-','063-','065-','066-','068-','069-','073-','074-','076-','078-','079-','080-','087-','097-','098-'],
  hw: ['008-','009-','010-','011-','012-','013-','014-','015-','016-','017-','018-','036-','037-','040-','051-','052-','053-','054-','055-','056-','057-','058-','059-','060-','061-','062-','064-','070-','071-','072-','075-','077-','090-','091-','092-','094-','095-','096-'],
  net: ['081-','082-','083-','084-','085-','086-','088-','089-','099-'],
  arch: ['003-','025-','026-','027-','028-','029-','030-'],
};

function esc(s) {
  return String(s || '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

function stripFn(s) { return String(s || '').replace(/\\[\\^\\d+\\]/g, ''); }
// 句末的 [^n] 換成上標連結，點了捲到「原件」那一條
function withFn(html, slug) {
  return html.replace(/\\[\\^(\\d+)\\]/g, (_, n) =>
    `<sup class="fn"><a href="${hashFor('entry', { slug })}#src-${n}" data-fn="${n}" aria-label="原件 ${n}">${n}</a></sup>`);
}
document.addEventListener('click', ev => {
  const a = ev.target.closest('a[data-fn]');
  if (!a) return;
  ev.preventDefault();
  const box = document.getElementById('sources'); if (box) box.open = true;
  const li = document.getElementById('src-' + a.dataset.fn);
  if (!li) return;
  li.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  document.querySelectorAll('.sources li.hit').forEach(x => x.classList.remove('hit'));
  li.classList.add('hit'); li.focus({ preventScroll: true });
});

function linkify(s) {
  return esc(s)
    .replace(/「未解」/g, '「還沒解開的問題」').replace(/「記錄」/g, '「時間線」').replace(/「說法」/g, '「各方說法」')
    .replace(/\\[([^\\]]+)\\]\\((https?:\\/\\/[^\\s)]+)\\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>')
    .replace(/(^|[\\s(>：，。])(https?:\\/\\/[^\\s)）<]+)/g, '$1<a href="$2" target="_blank" rel="noopener">$2</a>');
}

// 網址就是狀態：/、/calendar/、/calendar/<月>/、/people/、/about/、/entry/<slug>/
// 每件展品有自己的真實網址，搜尋引擎與聊天軟體的連結預覽才讀得到
function hashFor(v, opts = {}) {
  if (v === 'entry') return '/entry/' + encodeURIComponent(opts.slug) + '/';
  return v === 'exhibition' ? '/' : '/' + v + '/';
}
// 回到上一頁時，捲動位置回到離開時的地方
history.scrollRestoration = 'manual';
let popping = false;
function go(path, replace) {
  if (location.pathname !== path) {
    if (replace) history.replaceState({ y: 0 }, '', path);
    else { history.replaceState({ ...(history.state || {}), y: scrollY }, ''); history.pushState({ y: 0 }, '', path); }
  }
  route();
}
function setView(v, opts = {}) { go(hashFor(v, opts)); }
function parseHash() {
  const m = location.pathname.replace(/^\\/|\\/$/g, '').split('/');
  if (m[0] === 'entry' && m[1]) return { view: 'entry', slug: decodeURIComponent(m[1]) };
  if (m[0] === 'calendar' && /^\\d{1,2}$/.test(m[1] || '')) return { view: 'calendar', month: m[1] };
  if (['calendar', 'people', 'about', 'contribute'].includes(m[0])) return { view: m[0] };
  return { view: 'exhibition' };
}
// 舊網址（#/entry/…）換成新網址
if (location.hash.startsWith('#/')) {
  const h = location.hash.slice(1).replace(/\\/?$/, '/');
  history.replaceState(null, '', h === '//' ? '/' : h);
}
const VIEW_TITLE = { exhibition: 'Signature：Apple 已出貨細節的署名', calendar: '曆日｜Signature', people: '署名的人｜Signature', about: '關於 Signature｜Signature', contribute: '一起補上出處｜Signature' };
let firstRoute = true;
function route() {
  const r = parseHash();
  if (r.view === 'entry' && !entries.some(x => x.slug === r.slug)) {
    // 只寫編號（例如 /entry/36/ 或 036）時，換成完整網址；對不上的回到展品
    const n = /^\\d{1,3}/.exec(r.slug)?.[0];
    const hit = n && entries.find(x => x.slug.startsWith(n.padStart(3, '0') + '-'));
    return go(hit ? hashFor('entry', { slug: hit.slug }) : hashFor('exhibition'), true);
  }
  const prevSlug = state.view === 'entry' ? state.entrySlug : null;
  const restoreY = popping ? (history.state?.y || 0) : 0;
  popping = false;
  state = { ...state, view: r.view, entrySlug: r.slug || null };
  if (r.month) { state.month = String(+r.month); state.person = ''; state.q = ''; }
  document.querySelectorAll('.tab').forEach(b => {
    const on = b.dataset.view === (r.view === 'entry' ? 'exhibition' : r.view);
    if (on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
  });
  const e = r.view === 'entry' ? entries.find(x => x.slug === r.slug) : null;
  document.title = e ? nameOf(e) + '｜Signature' : VIEW_TITLE[r.view];
  const first = firstRoute;
  firstRoute = false;
  const animate = !first && document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cardFor = slug => [...document.querySelectorAll('a.card')].find(a => a.getAttribute('href') === hashFor('entry', { slug }));
  // 從卡片進展品：這張卡片的圖與名稱，變成下一頁的大圖與大標題
  if (animate && r.view === 'entry') cardFor(r.slug)?.classList.add('vt-src');
  const update = () => {
    render();
    window.scrollTo({ top: restoreY, behavior: 'instant' });
    // 從展品回列表：大圖縮回它原來的卡片
    if (animate && r.view !== 'entry' && prevSlug) cardFor(prevSlug)?.classList.add('vt-src');
    syncChrome(e);
  };
  const done = () => {
    document.querySelectorAll('.vt-src').forEach(x => x.classList.remove('vt-src'));
    if (first) return;
    const back = r.view !== 'entry' && prevSlug && cardFor(prevSlug);
    (back || document.querySelector('#app h1'))?.focus({ preventScroll: true });
  };
  if (animate) { const t = document.startViewTransition(update); t.ready.catch(() => {}); t.finished.finally(done); }
  else { update(); done(); }
}
window.addEventListener('popstate', () => { popping = true; route(); });

// 頂列：分頁的選取膠囊、捲過大標題後的短標題
const header = document.querySelector('header');
const navTitle = document.querySelector('.nav-title');
let titleIO;
function placePill() {
  const tabs = document.querySelector('.tabs'), pill = tabs.querySelector('.tab-pill'), cur = tabs.querySelector('[aria-current="page"]');
  if (!cur) { tabs.classList.remove('has-pill'); return; }
  pill.style.setProperty('--x', cur.offsetLeft + 'px');
  pill.style.setProperty('--w', cur.offsetWidth + 'px');
  tabs.classList.add('has-pill');
  if (!tabs.classList.contains('ready')) requestAnimationFrame(() => requestAnimationFrame(() => tabs.classList.add('ready')));
}
function syncChrome(e) {
  placePill();
  titleIO?.disconnect();
  header.classList.remove('titled');
  navTitle.textContent = e ? nameOf(e) : '';
  const h1 = e && document.querySelector('#app h1');
  if (!h1) return;
  titleIO = new IntersectionObserver(([x]) => header.classList.toggle('titled', !x.isIntersecting && x.boundingClientRect.top < header.offsetHeight),
    { rootMargin: `-${header.offsetHeight}px 0px 0px 0px` });
  titleIO.observe(h1);
}
addEventListener('resize', placePill);
document.fonts?.ready.then(placePill);
// 站內連結不重新載入整頁
document.addEventListener('click', ev => {
  if (ev.defaultPrevented || ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
  const a = ev.target.closest('a[href^="/"]');
  if (!a || a.target || !/^\\/(entry\\/[^/.]+\\/|calendar\\/|people\\/|about\\/|contribute\\/|$)/.test(a.getAttribute('href'))) return;
  ev.preventDefault();
  go(a.getAttribute('href'));
});

function renderLab(slug) {
  if (slug.startsWith('001-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一場視訊通話，三種螢幕補光方式</span>
          <span class="lab-note">切換三種補光，看看臉被照亮的樣子。</span>
        </div>
        <div class="edge-stage" id="edgeStage">
          <div class="edge-ring" id="edgeRing"></div>
          <div class="edge-face" id="edgeFace">視訊畫面</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn" id="edgeOff">無補光</button>
          <button class="lab-btn" id="edgeFull">全螢幕閃光</button>
          <button class="lab-btn on" id="edgeRingBtn">Edge Light 環形光</button>
          <label>光圈寬度 <input type="range" id="edgeWidth" min="6" max="32" value="16"></label>
        </div>
        <div class="lab-note" style="margin-top:8px">從拍照瞬間閃亮整塊螢幕，演變成通話時不遮住內容、游標靠近就淡出的邊緣補光。<span class="cite">US 7,663,691、US 10,277,829、Apple 支援文件 125934</span></div>
      </div>`;
  }
  if (slug.startsWith('002-')) {
    const items = ['1984 Macintosh', '1998 iMac G3', '2001 iPod', '2007 iPhone', '2008 iPhone 2.0', '2010 iPad', '2015 Apple Watch', '2020 Apple Silicon', '2024 Vision Pro', '2025 Tahoe 26.2'];
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一份清單，兩種盡頭反應</span>
          <span class="lab-note">把清單往下拉到底，再切換兩種方式試試。</span>
        </div>
        <div class="bounce-stage" id="bounceStage">
          <div class="bounce-list" id="bounceList">
            ${items.map((t, i) => `<div class="bounce-item"><strong>${esc(t)}</strong><span>#${i+1}</span></div>`).join('')}
          </div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="bounceOn">bounces = true（回彈）</button>
          <button class="lab-btn" id="bounceOff">bounces = false（硬停）</button>
        </div>
        <div class="lab-note" style="margin-top:8px">邊界不再只是停住的牆，而是讓指尖感覺到「已經到底」的彈性回饋。<span class="cite">UIScrollView.bounces、EP 2 126 678 B1 [0119]</span></div>
      </div>`;
  }
  if (slug.startsWith('004-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一個鎖定畫面，兩種解鎖手勢</span>
          <span class="lab-note">把滑塊拖到一半放開，再試著拖到底。也可以用方向鍵。</span>
        </div>
        <div class="unlock-stage">
          <div id="unlockStatus" class="serif" style="font-size:22px">已鎖定</div>
          <div class="unlock-track" id="unlockTrack">
            <div class="unlock-label" id="unlockLabel">滑動來解鎖</div>
            <div class="unlock-knob" id="unlockKnob" tabindex="0" role="slider" aria-label="滑動來解鎖">→</div>
          </div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn" id="unlockReset">重新鎖定</button>
          <button class="lab-btn" id="unlockTapTest">模擬口袋誤觸（單點一下）</button>
          <span class="lab-note" id="unlockHint">未達終點會彈回原位</span>
        </div>
        <div class="lab-note" style="margin-top:8px">解鎖要沿著軌道走完，不是點一下就好。所以手機在口袋裡，很難被誤觸解開。<span class="cite">US 7,657,849</span></div>
      </div>`;
  }
  if (slug.startsWith('005-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一篇網頁版面，兩種閱讀縮放</span>
          <span class="lab-note">拖動滑桿放大縮小，比較一段一段跳和連續縮放。</span>
        </div>
        <div style="overflow:hidden;border:1px solid var(--border);border-radius:12px;background:var(--bg);height:200px;display:flex;align-items:center;justify-content:center;position:relative">
          <div id="pinchDoc" style="width:260px;padding:14px;border:1px solid var(--border);border-radius:8px;transform-origin:center;transition:transform .08s">
            <div class="serif" style="font-size:15px;font-weight:600;margin-bottom:6px">The Daily Gazette</div>
            <div style="font-size:12px;line-height:1.5;color:var(--muted)">In an age of tiny glass screens, pinching two fingers apart lets a desktop page breathe like paper in your hands.</div>
          </div>
        </div>
        <div class="lab-controls">
          <label>縮放比例 <input type="range" id="pinchRange" min="75" max="200" value="100"></label>
          <button class="lab-btn" id="pinchReset">重設 100%</button>
          <span class="lab-note" id="pinchVal">100%</span>
        </div>
        <div class="lab-note" style="margin-top:8px">網頁不再需要另外做「手機純文字版」，縮放變成雙指之間最直覺的幾何動作。<span class="cite">US 7,864,163</span></div>
      </div>`;
  }
  if (slug.startsWith('006-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一句回覆，兩種打字方式</span>
          <span class="lab-note">點下面的建議字，一個詞一個詞把句子接完。</span>
        </div>
        <div style="border:1px solid var(--border);border-radius:12px;background:var(--bg);padding:14px;max-width:380px;margin:0 auto">
          <div id="qtText" style="min-height:40px;font-size:16px;padding-bottom:10px;border-bottom:1px solid var(--border)">Let’s meet at </div>
          <div id="qtBar" style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:10px"></div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn" id="qtReset">重新開始</button>
          <span class="lab-note">每點一個候選詞，下一排預測詞會跟著語境切換</span>
        </div>
        <div class="lab-note" style="margin-top:8px">鍵盤開始讀懂前後文，讓人在一平方公分的格子上少敲一半按鍵。<span class="cite">US 10,255,267、Apple Newsroom 2014-09-09</span></div>
      </div>`;
  }
  if (slug.startsWith('007-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一行字，被手指遮住 vs. 浮起放大鏡</span>
          <span class="lab-note">拖動滑桿，讓手指滑過文字，看看放大鏡怎麼幫你對準。</span>
        </div>
        <div style="border:1px solid var(--border);border-radius:12px;background:var(--bg);padding:34px 16px 20px;max-width:380px;margin:0 auto;position:relative;text-align:center">
          <div id="magLens" style="display:block;width:120px;height:44px;border-radius:22px;border:2px solid var(--accent);background:#fff;margin:0 auto 10px;overflow:hidden;position:relative;box-shadow:0 4px 14px rgba(0,0,0,0.12)">
            <div id="magZoomText" style="font-size:24px;white-space:nowrap;line-height:40px;position:relative">Apple Design</div>
          </div>
          <div id="magBaseText" style="font-size:16px;letter-spacing:0.5px;position:relative;display:inline-block">Apple Design<span id="magFinger" style="position:absolute;top:-4px;width:26px;height:26px;border-radius:13px;background:rgba(179,38,30,0.28);border:1px solid var(--accent);transform:translateX(-50%);pointer-events:none"></span></div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="magOn">放大鏡：開</button>
          <button class="lab-btn" id="magOff">放大鏡：關（手指遮擋）</button>
          <label>游標位置 <input type="range" id="magPos" min="0" max="100" value="45"></label>
        </div>
        <div class="lab-note" style="margin-top:8px">當手指本身太粗、遮住幾公釐高的游標時，把視線往上移一公分就能精準插字。<span class="cite">US 8,201,109、iPhone OS 3.1 使用手冊</span></div>
      </div>`;
  }
  if (slug.startsWith('008-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一條電源線被絆到，兩種接頭結果</span>
          <span class="lab-note">拉動滑桿，模擬有人絆到電源線。</span>
        </div>
        <div style="border:1px solid var(--border);border-radius:12px;background:var(--bg);padding:20px;max-width:400px;margin:0 auto;display:flex;align-items:center;justify-content:center;gap:10px">
          <div id="msLaptop" style="padding:12px 16px;border:2px solid var(--ink);border-radius:8px;font-size:13px;font-weight:600;transition:transform .2s">MacBook Pro</div>
          <div id="msGap" style="width:4px;transition:width .18s"></div>
          <div id="msPlug" style="padding:8px 12px;border:1px solid var(--accent);color:var(--accent);border-radius:6px;font-size:12px;transition:transform .2s">電源接頭</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="msMag">MagSafe 磁吸</button>
          <button class="lab-btn" id="msLock">傳統卡榫插頭</button>
          <label>絆線拉力 <input type="range" id="msPull" min="0" max="100" value="0"></label>
          <span class="lab-note" id="msStatus">通電吸附中</span>
        </div>
        <div class="lab-note" style="margin-top:8px">用磁力取代卡榫，讓接頭在關鍵時刻主動放手，保護整台機器。<span class="cite">US 7,311,526</span></div>
      </div>`;
  }
  if (slug.startsWith('009-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">沒有開關按鈕的耳機盒，開蓋與合蓋發生什麼事</span>
          <span class="lab-note">打開、闔上盒蓋，看看耳機做了什麼。</span>
        </div>
        <div style="border:1px solid var(--border);border-radius:12px;background:var(--bg);padding:18px;max-width:380px;margin:0 auto;text-align:center">
          <div id="apCase" style="font-size:18px;font-weight:600" class="serif">盒蓋已開啟</div>
          <div id="apState" class="meta" style="margin-top:6px">耳機無線電啟動，顯示配對卡片</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="apOpen">打開盒蓋</button>
          <button class="lab-btn" id="apClose">放回耳機並合蓋</button>
        </div>
        <div class="lab-note" style="margin-top:8px">把電源鍵藏進「開蓋／合蓋」的自然動作裡。<span class="cite">US 9,961,431、Apple Newsroom 2016-12-13</span></div>
      </div>`;
  }
  if (slug.startsWith('010-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一排鍵盤頂端，實體功能鍵 vs. 自適應 Touch Bar</span>
          <span class="lab-note">切換不同的 App，看鍵盤上方那一排怎麼跟著變。</span>
        </div>
        <div style="border:1px solid var(--border);border-radius:12px;background:#1C1C1E;color:#fff;padding:12px;max-width:420px;margin:0 auto">
          <div id="tbRow" style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;text-align:center;font-size:12px"></div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="tbSys">系統預設</button>
          <button class="lab-btn" id="tbEdit">剪輯時間軸</button>
          <button class="lab-btn" id="tbMsg">訊息表情</button>
          <button class="lab-btn" id="tbPhys">實體功能鍵</button>
        </div>
        <div class="lab-note" style="margin-top:8px">按鈕能跟著 App 改變，但手指摸不出按鍵在哪裡。五年後，實體功能鍵回到了 MacBook Pro 上。<span class="cite">US 10,409,391</span></div>
      </div>`;
  }
  if (slug.startsWith('011-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一張實體卡，傳統印滿卡號 vs. 零卡號鈦金屬卡面</span>
          <span class="lab-note">比較兩張卡的卡面。<span class="cite">US D927,590</span></span>
        </div>
        <div id="acCard" style="max-width:340px;height:200px;margin:0 auto;border-radius:14px;border:1px solid var(--border);background:#EAEAE6;padding:20px;display:flex;flex-direction:column;justify-content:space-between;transition:background .2s">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <div style="width:42px;height:30px;border-radius:6px;border:1px solid #999;background:#D6D3C9"></div>
            <span id="acBadge" class="meta">鈦金屬，無卡號</span>
          </div>
          <div id="acNum" style="font-size:16px;letter-spacing:1.5px;min-height:24px"></div>
          <div style="display:flex;justify-content:space-between;align-items:end">
            <div id="acHolder" class="serif" style="font-size:17px">AARON LAU</div>
            <div id="acExp" class="meta"></div>
          </div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="acApple">Apple Card 極簡卡面</button>
          <button class="lab-btn" id="acTrad">傳統信用卡面</button>
        </div>
        <div class="lab-note" style="margin-top:8px">把卡號與安全碼收回手機 App 裡，實體卡只留名字與晶片。<span class="cite">US D927,590、Apple Newsroom 2019-08-20</span></div>
      </div>`;
  }
  if (slug.startsWith('012-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">沒有實體按鈕的筆桿，如何分辨「握筆」與「輕點兩下」</span>
          <span class="lab-note">在筆身上點一下，再快速點兩下。</span>
        </div>
        <div style="border:1px solid var(--border);border-radius:12px;background:var(--bg);padding:18px;max-width:380px;margin:0 auto;text-align:center">
          <div id="apTool" class="serif" style="font-size:20px;margin-bottom:12px">目前工具：畫筆</div>
          <button id="apBarrel" class="lab-btn" style="padding:12px 28px;border-radius:999px;font-size:14px">點這裡測試筆桿感測區</button>
          <div id="apLog" class="meta" style="margin-top:10px">等待操作</div>
        </div>
        <div class="lab-note" style="margin-top:8px">沒有按鍵的筆身靠電容輕點兩下切換工具，減少畫畫時移開視線去點工具列。<span class="cite">US 11,340,716</span></div>
      </div>`;
  }
  if (slug.startsWith('013-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一塊小螢幕，手指直接滑 vs. 轉動側邊 Digital Crown</span>
          <span class="lab-note">用手指滑，再改轉錶冠，比較看看。<span class="cite">US 10,503,388</span></span>
        </div>
        <div style="max-width:280px;margin:0 auto;display:flex;align-items:center;gap:12px;justify-content:center">
          <div style="width:140px;height:140px;border-radius:26px;background:#1C1C1E;color:#fff;padding:14px;overflow:hidden;position:relative">
            <div id="dcList" style="transition:transform .1s;font-size:13px;line-height:24px">
              <div>10:09 行事曆</div><div>訊息（3）</div><div>心率 72</div><div>體能訓練</div><div>設定</div><div>碼錶</div>
            </div>
            <div id="dcFinger" style="display:none;position:absolute;inset:28px;border-radius:50%;background:rgba(179,38,30,0.45);pointer-events:none"></div>
          </div>
          <input type="range" id="dcWheel" min="0" max="72" value="0" style="writing-mode:vertical-lr;height:100px">
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="dcCrownMode">用錶冠捲動（不遮擋）</button>
          <button class="lab-btn" id="dcTouchMode">用手指直接滑（遮擋螢幕）</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('014-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一塊固定不動的玻璃板，兩段按壓回饋</span>
          <span class="lab-note">拖動滑桿，從輕按一路按到底。<span class="cite">US 8,633,916</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:24px;border-radius:12px;background:var(--bg);text-align:center">
          <div id="ftStage" class="serif" style="font-size:18px">未按壓</div>
          <div id="ftSub" class="meta" style="margin-top:6px">玻璃板物理位移幾乎為零</div>
        </div>
        <div class="lab-controls">
          <label>按壓力道 <input type="range" id="ftForce" min="0" max="100" value="0"></label>
        </div>
      </div>`;
  }
  if (slug.startsWith('015-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一張臉在鏡頭前，閉眼 vs. 注視螢幕</span>
          <span class="lab-note">切換閉眼和看著螢幕，看看會不會解鎖。<span class="cite">US 10,762,335</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:18px;border-radius:12px;background:#1C1C1E;color:#fff;text-align:center">
          <div id="fidState" class="serif" style="font-size:18px">未注視，維持鎖定</div>
          <div id="fidDetail" class="meta" style="color:#ccc;margin-top:6px">紅外線點陣掃描輪廓相符，但未偵測到視線注視</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="fidClosed">閉眼／看別處</button>
          <button class="lab-btn" id="fidOpen">睜眼注視螢幕</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('023-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一顆螢幕開孔，三種工作階段狀態</span>
          <span class="lab-note">切換狀態，看黑色膠囊怎麼變形。<span class="cite">US 11,842,028</span></span>
        </div>
        <div style="max-width:340px;height:130px;margin:0 auto;border-radius:18px;background:var(--bg);padding-top:14px;text-align:center">
          <div id="diPill" style="margin:0 auto;background:#1C1C1E;color:#fff;border-radius:24px;height:32px;width:110px;display:flex;align-items:center;justify-content:center;font-size:12px;transition:all .2s">待機開孔</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="diIdle">待機</button>
          <button class="lab-btn" id="diOne">計時器進行中</button>
          <button class="lab-btn" id="diTwo">雙任務並存</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('016-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">同一台筆電下蓋，多件拼接 vs. 單塊鋁合金銑削</span>
          <span class="lab-note">切換看看，兩種機殼差在哪裡。<span class="cite">US 8,687,359</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:18px;border-radius:12px;background:var(--bg);text-align:center">
          <div id="ubTitle" class="serif" style="font-size:18px">Unibody 單塊銑削外殼</div>
          <div id="ubDesc" class="meta" style="margin-top:6px">1 塊整料 CNC 挖空，拿掉多餘接合面與內部螺絲柱</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="ubUni">Unibody 一體成形</button>
          <button class="lab-btn" id="ubTrad">傳統多件拼接</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('017-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">輕推螢幕，配重懸臂如何跟著移動</span>
          <span class="lab-note">拖動滑桿，把螢幕推高推低。<span class="cite">US 6,819,550</span></span>
        </div>
        <div style="max-width:340px;height:150px;margin:0 auto;border-radius:12px;background:var(--bg);position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:14px">
          <div id="g4Screen" style="width:140px;height:68px;border:2px solid var(--ink);border-radius:6px;background:var(--surface);display:flex;align-items:center;justify-content:center;font-size:12px;transition:transform .12s">15 吋平面螢幕</div>
          <div style="width:8px;height:28px;background:var(--muted)"></div>
          <div style="width:110px;height:26px;border-radius:55px 55px 0 0;border:1px solid var(--border);background:var(--surface)"></div>
        </div>
        <div class="lab-controls">
          <label>螢幕仰角與高度 <input type="range" id="g4Arm" min="-18" max="12" value="0"></label>
        </div>
      </div>`;
  }
  if (slug.startsWith('019-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">收到三則提醒時，彈窗打斷 vs. 通知中心收攏</span>
          <span class="lab-note">切換兩種方式，看三則提醒怎麼出現。<span class="cite">US 9,292,310</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);min-height:92px">
          <div id="ncBox" class="meta">頂端橫幅安靜收進通知中心，手上的文字繼續打</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn on" id="ncCenter">通知中心（集中下拉）</button>
          <button class="lab-btn" id="ncModal">舊式彈窗（立即打斷）</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('020-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">從 iPhone 走到 Mac 前，接力圖示何時出現</span>
          <span class="lab-note">讓 iPhone 靠近 Mac，看看會發生什麼。<span class="cite">US 9,990,129</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <div id="hoState" class="serif" style="font-size:17px">正在 iPhone 上撰寫草稿…</div>
          <div id="hoDock" class="meta" style="margin-top:6px">Mac Dock 待機中</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn" id="hoNear">靠近 Mac 並點 Dock 接力圖示</button>
          <button class="lab-btn on" id="hoReset">回到 iPhone</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('021-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">勿擾時段的來電規則：第一通靜音，連打兩通穿透</span>
          <span class="lab-note">連按兩次「來電」，看第二通會不會響。<span class="cite">US 11,178,271</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:#1C1C1E;color:#fff;text-align:center">
          <div id="dndState" class="serif" style="font-size:17px">勿擾模式開啟中（23:00–07:00）</div>
          <div id="dndSub" class="meta" style="color:#ccc;margin-top:6px">尚未收到來電</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn" id="dndCall">模擬同一人來電</button>
          <button class="lab-btn" id="dndReset">重設</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('022-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">裝置端聲音辨識：把環境聲轉成震動橫幅</span>
          <span class="lab-note">點一種聲音，看手機怎麼提醒你。<span class="cite">US 11,568,731</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <div id="srAlert" class="serif" style="font-size:17px">本機持續聆聽環境聲中</div>
        </div>
        <div class="lab-controls">
          <button class="lab-btn" onclick="document.getElementById('srAlert').textContent='偵測到門鈴聲（本機推播＋震動）'">門鈴</button>
          <button class="lab-btn" onclick="document.getElementById('srAlert').textContent='偵測到煙霧警報器（高優先級警示）'">煙霧警報</button>
          <button class="lab-btn" onclick="document.getElementById('srAlert').textContent='偵測到嬰兒哭聲（本機推播＋震動）'">嬰兒哭聲</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('024-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">不用翻資料夾，敲字就即時從中繼資料撈出結果</span>
          <span class="lab-note">輸入 tiger、jobs、iphone 或 2005 試試。<span class="cite">US 9,317,515</span></span>
        </div>
        <div style="max-width:360px;margin:0 auto;padding:14px;border-radius:12px;background:var(--bg)">
          <input id="spInput" type="search" placeholder="Spotlight 搜尋…" style="width:100%">
          <div id="spRes" class="meta" style="margin-top:10px">輸入關鍵字即時比對本機檔案</div>
        </div>
      </div>`;
  }
  if (slug.startsWith('003-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">把整座入口做成 40 英尺高玻璃圓柱與螺旋樓梯</span>
          <span class="lab-note">比較一般的方盒門市和浦東的圓柱。<span class="cite">US D656,240</span></span>
        </div>
        <div id="pdStage" style="max-width:340px;margin:0 auto;padding:18px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 220 140" style="width:100%;max-width:220px;height:auto">
            <rect id="pdBox" x="50" y="24" width="120" height="92" fill="none" stroke="var(--muted)" stroke-width="2" style="display:none"/>
            <g id="pdCyl">
              <ellipse cx="110" cy="28" rx="48" ry="12" fill="none" stroke="var(--accent)" stroke-width="2"/>
              <ellipse cx="110" cy="112" rx="48" ry="12" fill="none" stroke="var(--accent)" stroke-width="2"/>
              <line x1="62" y1="28" x2="62" y2="112" stroke="var(--accent)" stroke-width="2"/>
              <line x1="158" y1="28" x2="158" y2="112" stroke="var(--accent)" stroke-width="2"/>
              <path d="M88 110 C130 96, 88 74, 132 58 C95 44, 128 36, 110 28" fill="none" stroke="var(--ink)" stroke-width="1.8" stroke-dasharray="4 3"/>
            </g>
          </svg>
          <div id="pdNote" class="meta">玻璃圓柱外牆無角柱遮擋，中央螺旋樓梯將人流直接引進地下樓層</div>
        </div>
        <div class="lab-controls">
          <button id="pdTrad" class="lab-btn">傳統方盒門市</button>
          <button id="pdPudong" class="lab-btn active">浦東玻璃圓柱</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('018-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">正反兩面錯位銑削球形凹槽，切出互通散熱格柵</span>
          <span class="lab-note">拖動滑桿，看正反兩面的凹槽怎麼打通。<span class="cite">US 11,567,547</span></span>
        </div>
        <div style="max-width:360px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 240 100" style="width:100%;max-width:240px;height:auto">
            <rect x="20" y="34" width="200" height="32" rx="4" fill="var(--surface)" stroke="var(--border)"/>
            <circle id="mpF1" cx="70" cy="34" r="14" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.5"/>
            <circle id="mpF2" cx="130" cy="34" r="14" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.5"/>
            <circle id="mpF3" cx="190" cy="34" r="14" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.5"/>
            <circle id="mpB1" cx="100" cy="66" r="14" fill="var(--bg)" stroke="var(--ink)" stroke-width="1.5"/>
            <circle id="mpB2" cx="160" cy="66" r="14" fill="var(--bg)" stroke="var(--ink)" stroke-width="1.5"/>
          </svg>
          <div id="mpNote" class="meta">兩面球穴深度交疊，形成高孔隙率的立體氣流通道</div>
        </div>
        <div class="lab-controls">
          <label class="meta">銑削半徑 <input id="mpDepth" type="range" min="10" max="24" value="20"></label>
        </div>
      </div>`;
  }
  if (slug.startsWith('025-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">從 90 多片玻璃減到每面 3 片大玻璃</span>
          <span class="lab-note">比較 2006 年和後來的玻璃立方體。<span class="cite">US D712,067</span></span>
        </div>
        <div style="max-width:320px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg id="faSvg" viewBox="0 0 180 130" style="width:100%;max-width:180px;height:auto">
            <rect x="35" y="15" width="110" height="100" fill="none" stroke="var(--accent)" stroke-width="2"/>
            <g id="faGrid2006" style="display:none" stroke="var(--muted)" stroke-width="1">
              <line x1="57" y1="15" x2="57" y2="115"/><line x1="79" y1="15" x2="79" y2="115"/>
              <line x1="101" y1="15" x2="101" y2="115"/><line x1="123" y1="15" x2="123" y2="115"/>
              <line x1="35" y1="40" x2="145" y2="40"/><line x1="35" y1="65" x2="145" y2="65"/><line x1="35" y1="90" x2="145" y2="90"/>
            </g>
            <g id="faGrid2019" stroke="var(--ink)" stroke-width="1.4">
              <line x1="72" y1="15" x2="72" y2="115"/><line x1="108" y1="15" x2="108" y2="115"/>
            </g>
          </svg>
          <div id="faNote" class="meta">每面僅 3 片 32 英尺通高大玻璃，讓天光無阻隔落入地下中庭</div>
        </div>
        <div class="lab-controls">
          <button id="faOld" class="lab-btn">2006 多片拼接</button>
          <button id="faNew" class="lab-btn active">極簡三片式</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('026-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">拿掉鋼樑，改用多層夾膠玻璃與鈦五金承重</span>
          <span class="lab-note">切換看看，樓梯靠什麼撐住。<span class="cite">US D478,999</span></span>
        </div>
        <div style="max-width:320px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 220 110" style="width:100%;max-width:220px;height:auto">
            <line id="gsBeam" x1="30" y1="92" x2="190" y2="28" stroke="var(--muted)" stroke-width="10" style="display:none"/>
            <line id="gsGlass" x1="30" y1="92" x2="190" y2="28" stroke="var(--accent)" stroke-width="4" stroke-dasharray="6 2"/>
            <path d="M40 85 H70 M70 70 H100 M100 55 H130 M130 40 H160 M160 25 H190" stroke="var(--ink)" stroke-width="2.5" fill="none"/>
          </svg>
          <div id="gsNote" class="meta">夾膠玻璃板搭配鈦金屬五金件咬合踏階，視覺上幾乎隱形</div>
        </div>
        <div class="lab-controls">
          <button id="gsSteelBtn" class="lab-btn">傳統鋼樑承重</button>
          <button id="gsGlassBtn" class="lab-btn active">夾膠玻璃＋鈦五金</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('027-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">32 英尺玻璃牆上方的極薄碳纖維屋頂</span>
          <span class="lab-note">比較一般的屋簷和這片薄屋頂。<span class="cite">US D797,305</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 240 110" style="width:100%;max-width:240px;height:auto">
            <rect id="maRoof" x="20" y="20" width="200" height="7" rx="3" fill="var(--ink)"/>
            <rect x="34" y="27" width="172" height="62" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
            <line id="maCol1" x1="34" y1="27" x2="34" y2="89" stroke="var(--muted)" stroke-width="8" style="display:none"/>
            <line id="maCol2" x1="206" y1="27" x2="206" y2="89" stroke="var(--muted)" stroke-width="8" style="display:none"/>
          </svg>
          <div id="maNote" class="meta">111 × 98 英尺超薄碳纖維屋頂，像一片停在河岸上的筆電上蓋</div>
        </div>
        <div class="lab-controls">
          <button id="maTradBtn" class="lab-btn">傳統轉角柱＋厚簷</button>
          <button id="maModBtn" class="lab-btn active">極薄碳纖維屋頂</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('028-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">單一玻璃圓環動線，讓不同部門步行相遇</span>
          <span class="lab-note">拖動滑桿，沿著圓環走一圈。<span class="cite">US D827,154</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 180 120" style="width:100%;max-width:180px;height:auto">
            <g id="apRing">
              <circle cx="90" cy="60" r="46" fill="none" stroke="var(--accent)" stroke-width="14"/>
              <circle id="apWalker" cx="136" cy="60" r="4" fill="var(--ink)"/>
            </g>
            <g id="apSilos" style="display:none" fill="none" stroke="var(--muted)" stroke-width="2">
              <rect x="24" y="18" width="42" height="32" rx="4"/><rect x="114" y="18" width="42" height="32" rx="4"/>
              <rect x="24" y="70" width="42" height="32" rx="4"/><rect x="114" y="70" width="42" height="32" rx="4"/>
            </g>
          </svg>
          <div id="apNote" class="meta">同一座一英里長環形走廊串起所有團隊，不需搭接駁車</div>
        </div>
        <div class="lab-controls">
          <button id="apSiloBtn" class="lab-btn">分散式多棟大樓</button>
          <button id="apRingBtn" class="lab-btn active">單一玻璃圓環</button>
          <input id="apWalk" type="range" min="0" max="360" value="0">
        </div>
      </div>`;
  }
  if (slug.startsWith('029-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">把電源與網路線全藏進桌腳裡的大木桌</span>
          <span class="lab-note">切換剖面，看電線藏在哪裡。<span class="cite">US D453,082</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 220 110" style="width:100%;max-width:220px;height:auto">
            <rect x="24" y="34" width="172" height="12" rx="2" fill="var(--surface)" stroke="var(--ink)" stroke-width="1.5"/>
            <rect x="38" y="46" width="12" height="48" fill="none" stroke="var(--ink)" stroke-width="1.5"/>
            <rect x="170" y="46" width="12" height="48" fill="none" stroke="var(--ink)" stroke-width="1.5"/>
            <path id="tbMessy" d="M70 34 C70 70, 120 70, 140 94" fill="none" stroke="var(--muted)" stroke-width="2" stroke-dasharray="3 3" style="display:none"/>
            <path id="tbClean" d="M90 38 H44 V94" fill="none" stroke="var(--accent)" stroke-width="2.5"/>
          </svg>
          <div id="tbNote" class="meta">線材在桌板中空槽匯流後垂直穿入中空桌腳，直達地板插座</div>
        </div>
        <div class="lab-controls">
          <button id="tbMessyBtn" class="lab-btn">外露延長線</button>
          <button id="tbCleanBtn" class="lab-btn active">隱藏走線桌腳</button>
        </div>
      </div>`;
  }
  if (slug.startsWith('030-')) {
    return `
      <div class="lab">
        <div class="lab-head">
          <span class="lab-title">2013 懸臂式玻璃樓梯：踏板直接鎖上曲面玻璃牆</span>
          <span class="lab-note">比較 2002 年和 2013 年的樓梯。<span class="cite">US D695,913</span></span>
        </div>
        <div style="max-width:340px;margin:0 auto;padding:16px;border-radius:12px;background:var(--bg);text-align:center">
          <svg viewBox="0 0 220 110" style="width:100%;max-width:220px;height:auto">
            <path d="M40 90 Q110 70 180 24" fill="none" stroke="var(--accent)" stroke-width="3"/>
            <g id="cs2002" style="display:none" fill="var(--muted)">
              <circle cx="62" cy="82" r="4"/><circle cx="96" cy="70" r="4"/><circle cx="130" cy="54" r="4"/><circle cx="164" cy="34" r="4"/>
            </g>
            <g id="cs2013" stroke="var(--ink)" stroke-width="3">
              <line x1="60" y1="82" x2="92" y2="82"/><line x1="94" y1="68" x2="126" y2="68"/><line x1="128" y1="52" x2="160" y2="52"/><line x1="158" y1="36" x2="190" y2="36"/>
            </g>
          </svg>
          <div id="csNote" class="meta">每片踏板直接懸臂鎖進大型曲面玻璃扶手，大幅減少金屬接頭</div>
        </div>
        <div class="lab-controls">
          <button id="csOldBtn" class="lab-btn">2002 多件鈦五金</button>
          <button id="csNewBtn" class="lab-btn active">2013 懸臂少接頭</button>
        </div>
      </div>`;
  }
  return '';
}

function mountLab(slug) {
  if (slug.startsWith('001-')) {
    let mode = 'ring';
    const ring = document.getElementById('edgeRing');
    const face = document.getElementById('edgeFace');
    const stage = document.getElementById('edgeStage');
    const bOff = document.getElementById('edgeOff');
    const bFull = document.getElementById('edgeFull');
    const bRing = document.getElementById('edgeRingBtn');
    const rng = document.getElementById('edgeWidth');
    const sync = (hover = false) => {
      [bOff, bFull, bRing].forEach(b => b.classList.remove('on'));
      if (mode === 'off') {
        bOff.classList.add('on');
        stage.style.background = '#141416';
        ring.style.opacity = '0';
        face.style.filter = 'brightness(0.75)';
      } else if (mode === 'full') {
        bFull.classList.add('on');
        stage.style.background = '#FFF6E8';
        ring.style.opacity = '0';
        face.style.filter = 'brightness(1.35)';
      } else {
        bRing.classList.add('on');
        stage.style.background = '#141416';
        ring.style.borderWidth = rng.value + 'px';
        ring.style.opacity = hover ? '0.25' : '1';
        face.style.filter = hover ? 'brightness(0.9)' : 'brightness(1.3)';
      }
    };
    bOff.onclick = () => { mode = 'off'; sync(false); };
    bFull.onclick = () => { mode = 'full'; sync(false); };
    bRing.onclick = () => { mode = 'ring'; sync(false); };
    rng.oninput = () => { mode = 'ring'; sync(false); };
    stage.onmouseenter = () => sync(true);
    stage.onmouseleave = () => sync(false);
    sync(false);
  } else if (slug.startsWith('002-')) {
    const stage = document.getElementById('bounceStage');
    const list = document.getElementById('bounceList');
    const bOn = document.getElementById('bounceOn');
    const bOff = document.getElementById('bounceOff');
    let bounces = true, y = 0, v = 0, dragging = false, lastY = 0, raf = 0;
    const minY = () => Math.min(0, stage.clientHeight - list.scrollHeight);
    bOn.onclick = () => { bounces = true; bOn.classList.add('on'); bOff.classList.remove('on'); };
    bOff.onclick = () => { bounces = false; bOff.classList.add('on'); bOn.classList.remove('on'); };
    const step = () => {
      if (!dragging) {
        y += v;
        v *= 0.92;
        const mn = minY();
        if (y > 0) {
          if (bounces) { y += (0 - y) * 0.18; v *= 0.6; }
          else { y = 0; v = 0; }
        } else if (y < mn) {
          if (bounces) { y += (mn - y) * 0.18; v *= 0.6; }
          else { y = mn; v = 0; }
        }
      }
      list.style.transform = `translateY(${y.toFixed(1)}px)`;
      if (dragging || Math.abs(v) > 0.2 || y > 0.5 || y < minY() - 0.5) raf = requestAnimationFrame(step);
      else raf = 0;
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(step); };
    stage.onpointerdown = e => { dragging = true; lastY = e.clientY; v = 0; stage.setPointerCapture(e.pointerId); kick(); };
    stage.onpointermove = e => {
      if (!dragging) return;
      const dy = e.clientY - lastY;
      lastY = e.clientY;
      const mn = minY();
      if (!bounces) y = Math.max(mn, Math.min(0, y + dy));
      else y += (y > 0 || y < mn) ? dy * 0.42 : dy;
      v = dy * 0.9;
    };
    stage.onpointerup = () => { dragging = false; kick(); };
  } else if (slug.startsWith('004-')) {
    const track = document.getElementById('unlockTrack');
    const knob = document.getElementById('unlockKnob');
    const status = document.getElementById('unlockStatus');
    const label = document.getElementById('unlockLabel');
    const resetBtn = document.getElementById('unlockReset');
    const tapBtn = document.getElementById('unlockTapTest');
    const hint = document.getElementById('unlockHint');
    let dragging = false, startX = 0, x = 4, unlocked = false;
    const maxX = () => track.clientWidth - 44;
    const setX = nx => { x = Math.max(4, Math.min(maxX(), nx)); knob.style.left = x + 'px'; };
    const finish = () => {
      if (x >= maxX() - 8) {
        unlocked = true; status.textContent = '已解鎖'; label.textContent = '到達預定終點'; hint.textContent = '完成單向路徑，成功解鎖'; setX(maxX());
      } else {
        knob.style.transition = 'left .2s ease-out'; setX(4); hint.textContent = '未達終點，彈回原位防止誤觸';
      }
    };
    knob.onpointerdown = e => { if (unlocked) return; dragging = true; startX = e.clientX - x; knob.style.transition = 'none'; knob.setPointerCapture(e.pointerId); };
    knob.onpointermove = e => { if (dragging) setX(e.clientX - startX); };
    knob.onpointerup = () => { if (!dragging) return; dragging = false; finish(); };
    knob.onkeydown = e => {
      if (unlocked) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); knob.style.transition = 'none'; setX(x + 24); if (x >= maxX() - 8) finish(); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); setX(x - 24); }
    };
    tapBtn.onclick = () => { if (unlocked) return; knob.style.transition = 'left .15s'; setX(36); setTimeout(() => { setX(4); hint.textContent = '只碰一下不會解鎖，滑塊自動彈回'; }, 180); };
    resetBtn.onclick = () => { unlocked = false; status.textContent = '已鎖定'; label.textContent = '滑動來解鎖'; hint.textContent = '未達終點會彈回原位'; knob.style.transition = 'left .2s ease-out'; setX(4); };
  } else if (slug.startsWith('005-')) {
    const doc = document.getElementById('pinchDoc');
    const rng = document.getElementById('pinchRange');
    const val = document.getElementById('pinchVal');
    const rst = document.getElementById('pinchReset');
    const sync = () => { const s = (rng.value / 100).toFixed(2); doc.style.transform = `scale(${s})`; val.textContent = rng.value + '%'; };
    rng.oninput = sync;
    rst.onclick = () => { rng.value = 100; sync(); };
  } else if (slug.startsWith('006-')) {
    const out = document.getElementById('qtText');
    const bar = document.getElementById('qtBar');
    const rst = document.getElementById('qtReset');
    const steps = [
      ['the', 'dinner', 'noon'],
      ['cafe', 'park', 'studio'],
      ['around', 'before', 'after'],
      ['6:00', '7:30', 'tomorrow']
    ];
    let idx = 0;
    const draw = () => {
      const opts = steps[idx] || ['sounds good!', 'see you!', 'on my way'];
      bar.innerHTML = opts.map(w => `<button class="lab-btn" style="border-radius:8px;text-align:center">${esc(w)}</button>`).join('');
      bar.querySelectorAll('button').forEach(b => b.onclick = () => {
        out.textContent += b.textContent + ' ';
        idx = Math.min(steps.length, idx + 1);
        draw();
      });
    };
    rst.onclick = () => { out.textContent = 'Let’s meet at '; idx = 0; draw(); };
    draw();
  } else if (slug.startsWith('007-')) {
    const lens = document.getElementById('magLens');
    const ztxt = document.getElementById('magZoomText');
    const finger = document.getElementById('magFinger');
    const pos = document.getElementById('magPos');
    const bOn = document.getElementById('magOn');
    const bOff = document.getElementById('magOff');
    let on = true;
    const sync = () => {
      const p = Number(pos.value);
      finger.style.left = p + '%';
      lens.style.opacity = on ? '1' : '0.08';
      ztxt.style.left = (50 - p) * 0.9 + 'px';
    };
    bOn.onclick = () => { on = true; bOn.classList.add('on'); bOff.classList.remove('on'); sync(); };
    bOff.onclick = () => { on = false; bOff.classList.add('on'); bOn.classList.remove('on'); sync(); };
    pos.oninput = sync;
    sync();
  } else if (slug.startsWith('008-')) {
    const lap = document.getElementById('msLaptop');
    const gap = document.getElementById('msGap');
    const plug = document.getElementById('msPlug');
    const pull = document.getElementById('msPull');
    const st = document.getElementById('msStatus');
    const bMag = document.getElementById('msMag');
    const bLock = document.getElementById('msLock');
    let mag = true;
    const sync = () => {
      const v = Number(pull.value);
      if (mag) {
        if (v >= 55) {
          gap.style.width = '48px'; lap.style.transform = 'translateX(0)'; plug.style.transform = 'translateX(12px)';
          st.textContent = '磁吸自動分離，筆電安穩留在桌上';
        } else {
          gap.style.width = '4px'; lap.style.transform = 'translateX(0)'; plug.style.transform = 'translateX(0)';
          st.textContent = '通電吸附中';
        }
      } else {
        gap.style.width = '2px';
        lap.style.transform = `translate(${(v*0.3).toFixed(0)}px, ${(v*0.12).toFixed(0)}px) rotate(${(v*0.1).toFixed(1)}deg)`;
        plug.style.transform = `translate(${(v*0.3).toFixed(0)}px, ${(v*0.12).toFixed(0)}px)`;
        st.textContent = v >= 55 ? '卡榫緊扣，整台筆電被扯離桌面' : '卡榫鎖定通電中';
      }
    };
    bMag.onclick = () => { mag = true; bMag.classList.add('on'); bLock.classList.remove('on'); sync(); };
    bLock.onclick = () => { mag = false; bLock.classList.add('on'); bMag.classList.remove('on'); sync(); };
    pull.oninput = sync;
    sync();
  } else if (slug.startsWith('009-')) {
    const c = document.getElementById('apCase');
    const s = document.getElementById('apState');
    const bO = document.getElementById('apOpen');
    const bC = document.getElementById('apClose');
    bO.onclick = () => { bO.classList.add('on'); bC.classList.remove('on'); c.textContent = '盒蓋已開啟'; s.textContent = '耳機無線電啟動，顯示配對卡片'; };
    bC.onclick = () => { bC.classList.add('on'); bO.classList.remove('on'); c.textContent = '盒蓋已關閉'; s.textContent = '耳機無線電停用，進入充電休眠'; };
  } else if (slug.startsWith('010-')) {
    const row = document.getElementById('tbRow');
    const btns = ['tbSys', 'tbEdit', 'tbMsg', 'tbPhys'].map(id => document.getElementById(id));
    const sets = {
      tbSys: ['Esc', '亮度', '音量', 'Siri'],
      tbEdit: ['剪輯', '分割', '倒轉 ◄◄', '時間軸 ▬▬▬'],
      tbMsg: ['微笑', '讚', '慶祝', '傳送'],
      tbPhys: ['F1 亮度−', 'F2 亮度＋', 'F11 音量−', 'F12 音量＋'],
    };
    const draw = k => {
      btns.forEach(b => b.classList.toggle('on', b.id === k));
      row.innerHTML = sets[k].map(x => `<div style="padding:8px 4px;border-radius:6px;background:rgba(255,255,255,0.12)">${esc(x)}</div>`).join('');
    };
    btns.forEach(b => b.onclick = () => draw(b.id));
    draw('tbSys');
  } else if (slug.startsWith('011-')) {
    const card = document.getElementById('acCard');
    const badge = document.getElementById('acBadge');
    const num = document.getElementById('acNum');
    const exp = document.getElementById('acExp');
    const bA = document.getElementById('acApple');
    const bT = document.getElementById('acTrad');
    bA.onclick = () => {
      bA.classList.add('on'); bT.classList.remove('on');
      card.style.background = '#EAEAE6'; badge.textContent = '鈦金屬，無卡號';
      num.textContent = ''; exp.textContent = '';
    };
    bT.onclick = () => {
      bT.classList.add('on'); bA.classList.remove('on');
      card.style.background = '#E3E8EE'; badge.textContent = 'BANK CARD';
      num.textContent = '4000 1234 5678 9010'; exp.textContent = '12/29，CVV 888';
    };
  } else if (slug.startsWith('012-')) {
    const tool = document.getElementById('apTool');
    const barrel = document.getElementById('apBarrel');
    const log = document.getElementById('apLog');
    let cur = '畫筆', lastTap = 0;
    barrel.onclick = () => {
      const now = Date.now();
      if (now - lastTap < 420) {
        cur = cur === '畫筆' ? '橡皮擦' : '畫筆';
        tool.textContent = '目前工具：' + cur;
        log.textContent = '偵測到輕點兩下，已切換工具';
        lastTap = 0;
      } else {
        lastTap = now;
        log.textContent = '單次輕觸（忽略，避免書寫誤觸）';
      }
    };
  } else if (slug.startsWith('013-')) {
    const list = document.getElementById('dcList');
    const finger = document.getElementById('dcFinger');
    const wheel = document.getElementById('dcWheel');
    const bC = document.getElementById('dcCrownMode');
    const bT = document.getElementById('dcTouchMode');
    wheel.oninput = () => { list.style.transform = `translateY(-${wheel.value}px)`; };
    bC.onclick = () => { bC.classList.add('on'); bT.classList.remove('on'); finger.style.display = 'none'; };
    bT.onclick = () => { bT.classList.add('on'); bC.classList.remove('on'); finger.style.display = 'block'; };
  } else if (slug.startsWith('014-')) {
    const st = document.getElementById('ftStage');
    const sub = document.getElementById('ftSub');
    const rng = document.getElementById('ftForce');
    rng.oninput = () => {
      const v = Number(rng.value);
      if (v < 25) { st.textContent = '未按壓'; sub.textContent = '玻璃板物理位移幾乎為零'; }
      else if (v < 70) { st.textContent = '第一段：輕按點擊（Click）'; sub.textContent = 'Taptic Engine 產生一次清脆橫向震動'; }
      else { st.textContent = '第二段：用力深按（Force Click）'; sub.textContent = '觸發第二段觸覺回饋與預覽動作'; }
    };
  } else if (slug.startsWith('015-')) {
    const st = document.getElementById('fidState');
    const det = document.getElementById('fidDetail');
    const bC = document.getElementById('fidClosed');
    const bO = document.getElementById('fidOpen');
    bC.onclick = () => { bC.classList.add('on'); bO.classList.remove('on'); st.textContent = '未注視，維持鎖定'; det.textContent = '紅外線點陣掃描輪廓相符，但未偵測到視線注視'; };
    bO.onclick = () => { bO.classList.add('on'); bC.classList.remove('on'); st.textContent = '注視確認，已解鎖'; det.textContent = '注意力感知通過，完成生物辨識'; };
  } else if (slug.startsWith('023-')) {
    const pill = document.getElementById('diPill');
    const bI = document.getElementById('diIdle');
    const bO = document.getElementById('diOne');
    const bT = document.getElementById('diTwo');
    const set = (btn, w, h, txt) => {
      [bI, bO, bT].forEach(b => b.classList.remove('on'));
      btn.classList.add('on');
      pill.style.width = w; pill.style.height = h; pill.textContent = txt;
    };
    bI.onclick = () => set(bI, '110px', '32px', '待機開孔');
    bO.onclick = () => set(bO, '230px', '36px', '計時器 04:12');
    bT.onclick = () => set(bT, '270px', '64px', '音樂播放中 + 計時器 04:12');
  } else if (slug.startsWith('016-')) {
    const t = document.getElementById('ubTitle');
    const d = document.getElementById('ubDesc');
    const bU = document.getElementById('ubUni');
    const bT = document.getElementById('ubTrad');
    bU.onclick = () => { bU.classList.add('on'); bT.classList.remove('on'); t.textContent = 'Unibody 單塊銑削外殼'; d.textContent = '1 塊整料 CNC 挖空，拿掉多餘接合面與內部螺絲柱'; };
    bT.onclick = () => { bT.classList.add('on'); bU.classList.remove('on'); t.textContent = '傳統多件拼接機殼'; d.textContent = '由上框、中框、底蓋與數十顆螺絲拼裝，剛性較分散'; };
  } else if (slug.startsWith('017-')) {
    const scr = document.getElementById('g4Screen');
    const arm = document.getElementById('g4Arm');
    arm.oninput = () => { scr.style.transform = `translateY(${arm.value}px) rotate(${(arm.value*0.4).toFixed(1)}deg)`; };
  } else if (slug.startsWith('019-')) {
    const box = document.getElementById('ncBox');
    const bC = document.getElementById('ncCenter');
    const bM = document.getElementById('ncModal');
    bC.onclick = () => { bC.classList.add('on'); bM.classList.remove('on'); box.textContent = '頂端橫幅安靜收進通知中心，手上的文字繼續打'; };
    bM.onclick = () => { bM.classList.add('on'); bC.classList.remove('on'); box.textContent = '跳出藍色系統對話框蓋住螢幕，必須先按「好」才能繼續打字'; };
  } else if (slug.startsWith('020-')) {
    const st = document.getElementById('hoState');
    const dk = document.getElementById('hoDock');
    const bN = document.getElementById('hoNear');
    const bR = document.getElementById('hoReset');
    bN.onclick = () => { bN.classList.add('on'); bR.classList.remove('on'); st.textContent = '已在 Mac 上開啟同一份草稿'; dk.textContent = '游標停在原本打字的同一個字後面'; };
    bR.onclick = () => { bR.classList.add('on'); bN.classList.remove('on'); st.textContent = '正在 iPhone 上撰寫草稿…'; dk.textContent = 'Mac Dock 待機中'; };
  } else if (slug.startsWith('021-')) {
    const st = document.getElementById('dndState');
    const sub = document.getElementById('dndSub');
    let calls = 0;
    document.getElementById('dndCall').onclick = () => {
      calls += 1;
      if (calls === 1) { st.textContent = '第 1 通來電已靜音'; sub.textContent = '螢幕保持關閉，不打擾睡眠'; }
      else { st.textContent = '3 分鐘內第 2 通來電，響鈴穿透'; sub.textContent = '判定為緊急聯絡，立即響鈴提示'; }
    };
    document.getElementById('dndReset').onclick = () => { calls = 0; st.textContent = '勿擾模式開啟中（23:00–07:00）'; sub.textContent = '尚未收到來電'; };
  } else if (slug.startsWith('024-')) {
    const inp = document.getElementById('spInput');
    const res = document.getElementById('spRes');
    const docs = [
      'Mac OS X 10.4 Tiger 發表稿（2005-04-12）',
      'iMac G4 懸臂專利 US 6,819,550（Steve Jobs 等 18 人）',
      'iPhone 初代開賣新聞稿（2007-06-28）',
      'Spotlight 系統索引專利 US 9,317,515',
    ];
    inp.oninput = () => {
      const q = inp.value.trim().toLowerCase();
      if (!q) { res.textContent = '輸入關鍵字即時比對本機檔案'; return; }
      const hits = docs.filter(x => x.toLowerCase().includes(q));
      res.innerHTML = hits.length ? hits.map(x => `<div>${esc(x)}</div>`).join('') : '找不到符合的本機項目';
    };
  } else if (slug.startsWith('003-')) {
    const box = document.getElementById('pdBox'), cyl = document.getElementById('pdCyl'), note = document.getElementById('pdNote');
    const b1 = document.getElementById('pdTrad'), b2 = document.getElementById('pdPudong');
    b1.onclick = () => { box.style.display=''; cyl.style.display='none'; note.textContent='傳統方盒門市以實牆與轉角柱圍合，動線停留在地面層'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { box.style.display='none'; cyl.style.display=''; note.textContent='玻璃圓柱外牆無角柱遮擋，中央螺旋樓梯將人流直接引進地下樓層'; b2.classList.add('active'); b1.classList.remove('active'); };
  } else if (slug.startsWith('018-')) {
    const rng = document.getElementById('mpDepth'), note = document.getElementById('mpNote');
    const cs = ['mpF1','mpF2','mpF3','mpB1','mpB2'].map(id => document.getElementById(id));
    rng.oninput = () => {
      const r = Number(rng.value);
      cs.forEach(c => c.setAttribute('r', r));
      note.textContent = r >= 17 ? '正反球穴深度交疊，形成高孔隙率立體散熱網格（半徑 ' + r + '）' : '銑削未貫通，面板仍為封閉鋁板（半徑 ' + r + '）';
    };
  } else if (slug.startsWith('025-')) {
    const g1 = document.getElementById('faGrid2006'), g2 = document.getElementById('faGrid2019'), note = document.getElementById('faNote');
    const b1 = document.getElementById('faOld'), b2 = document.getElementById('faNew');
    b1.onclick = () => { g1.style.display=''; g2.style.display='none'; note.textContent='2006 年版以 90 多片小玻璃與大量不鏽鋼接頭拼成'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { g1.style.display='none'; g2.style.display=''; note.textContent='每面僅 3 片 32 英尺通高大玻璃，讓天光無阻隔落入地下中庭'; b2.classList.add('active'); b1.classList.remove('active'); };
  } else if (slug.startsWith('026-')) {
    const beam = document.getElementById('gsBeam'), glass = document.getElementById('gsGlass'), note = document.getElementById('gsNote');
    const b1 = document.getElementById('gsSteelBtn'), b2 = document.getElementById('gsGlassBtn');
    b1.onclick = () => { beam.style.display=''; glass.style.display='none'; note.textContent='傳統鋼樑承重雖穩固，但在店面中央留下厚重視覺遮擋'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { beam.style.display='none'; glass.style.display=''; note.textContent='夾膠玻璃板搭配鈦金屬五金件咬合踏階，視覺上幾乎隱形'; b2.classList.add('active'); b1.classList.remove('active'); };
  } else if (slug.startsWith('027-')) {
    const roof = document.getElementById('maRoof'), c1 = document.getElementById('maCol1'), c2 = document.getElementById('maCol2'), note = document.getElementById('maNote');
    const b1 = document.getElementById('maTradBtn'), b2 = document.getElementById('maModBtn');
    b1.onclick = () => { roof.setAttribute('height','18'); c1.style.display=''; c2.style.display=''; note.textContent='傳統厚簷與轉角實心柱會切斷河岸通透視野'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { roof.setAttribute('height','7'); c1.style.display='none'; c2.style.display='none'; note.textContent='111 × 98 英尺超薄碳纖維屋頂，像一片停在河岸上的筆電上蓋'; b2.classList.add('active'); b1.classList.remove('active'); };
  } else if (slug.startsWith('028-')) {
    const ring = document.getElementById('apRing'), silos = document.getElementById('apSilos'), walker = document.getElementById('apWalker'), note = document.getElementById('apNote'), rng = document.getElementById('apWalk');
    const b1 = document.getElementById('apSiloBtn'), b2 = document.getElementById('apRingBtn');
    b1.onclick = () => { ring.style.display='none'; silos.style.display=''; note.textContent='分散式園區各棟獨立，跨部門交流需出門步行或搭車'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { ring.style.display=''; silos.style.display='none'; note.textContent='同一座一英里長環形走廊串起所有團隊，不需搭接駁車'; b2.classList.add('active'); b1.classList.remove('active'); };
    rng.oninput = () => {
      const rad = (Number(rng.value) * Math.PI) / 180;
      walker.setAttribute('cx', (90 + 46 * Math.cos(rad)).toFixed(1));
      walker.setAttribute('cy', (60 + 46 * Math.sin(rad)).toFixed(1));
    };
  } else if (slug.startsWith('029-')) {
    const messy = document.getElementById('tbMessy'), clean = document.getElementById('tbClean'), note = document.getElementById('tbNote');
    const b1 = document.getElementById('tbMessyBtn'), b2 = document.getElementById('tbCleanBtn');
    b1.onclick = () => { messy.style.display=''; clean.style.display='none'; note.textContent='一般展示桌把延長線垂在桌下，電源與網路線外露'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { messy.style.display='none'; clean.style.display=''; note.textContent='線材在桌板中空槽匯流後垂直穿入中空桌腳，直達地板插座'; b2.classList.add('active'); b1.classList.remove('active'); };
  } else if (slug.startsWith('030-')) {
    const oldDots = document.getElementById('cs2002'), note = document.getElementById('csNote');
    const b1 = document.getElementById('csOldBtn'), b2 = document.getElementById('csNewBtn');
    b1.onclick = () => { oldDots.style.display=''; note.textContent='2002 年版每階需多顆鈦金屬螺栓與夾板固定'; b1.classList.add('active'); b2.classList.remove('active'); };
    b2.onclick = () => { oldDots.style.display='none'; note.textContent='每片踏板直接懸臂鎖進大型曲面玻璃扶手，大幅減少金屬接頭'; b2.classList.add('active'); b1.classList.remove('active'); };
  }
}

function fmtDate(s) {
  return String(s || '')
    .replace(/(\\d{4})-(\\d{2})-(\\d{2})/g, (_, y, m, d) => `${y} 年 ${+m} 月 ${+d} 日`)
    .replace(/(\\d{4})-(\\d{2})(?![\\d-])/g, (_, y, m) => `${y} 年 ${+m} 月`);
}
function numOf(e) { return e.title.split(' ')[0]; }
function nameOf(e) { return e.title.split(' ').slice(1).join(' '); }
const GROUPS = [['all', '全部'], ['recent', '這幾年'], ['ui', '介面與互動'], ['hw', '硬體'], ['net', '標準與隱私'], ['arch', '建築與空間']];

function cardHTML(e) {
  return `
    <a class="card" href="${hashFor('entry', { slug: e.slug })}">
      ${e.cover
        ? `<div class="card-plate"><img src="${esc(e.cover.src)}" alt="" loading="lazy" decoding="async"></div>`
        : `<div class="card-plate type serif" aria-hidden="true"><span class="name">${esc(nameOf(e))}</span></div>`}
      <div class="card-body">
        <div class="no">${esc(numOf(e))}</div>
        <h2 class="serif">${esc(nameOf(e))}</h2>
        <p>${esc(e.thesis)}</p>
        <div class="when">${esc(fmtDate(stripFn(e.ship).replace(/（.*$/, '')))}</div>
      </div>
    </a>`;
}

function renderExhibition() {
  const shown = entries.filter(e => state.gallery === 'all' || (state.gallery === 'recent' ? +(/\\d{4}/.exec(e.ship) || [0])[0] >= 2020 : (e.group === state.gallery || (GALLERY_MAP[state.gallery] || []).some(p => e.slug.startsWith(p)))));
  // 這幾年：最新出貨的排最前面
  const shipKey = e => (/\\d{4}(-\\d{2}(-\\d{2})?)?/.exec(e.ship) || [''])[0];
  if (state.gallery === 'recent') shown.sort((a, b) => shipKey(b).localeCompare(shipKey(a)));
  return `
    <section class="hero">
      <h1 class="serif" tabindex="-1">每一個細節，都有署名。</h1>
      <p>你每天滑過、按過、走過的 Apple 設計，背後是一群有名有姓的人。這裡收錄 ${entries.length} 個已經出貨的細節，從專利、程式碼與官方文件找回他們的名字，每一句都附上出處。</p>
    </section>
    ${renderToday()}
    <div class="toolbar gallery-head">
      <h2 class="serif">全部展品</h2>
      <div class="seg" role="group" aria-label="分類">
        ${GROUPS.map(([k, l]) => `<button type="button" data-gallery="${k}" aria-pressed="${state.gallery === k}">${l}</button>`).join('')}
      </div>
    </div>
    <div class="cards">${shown.filter(e => e.tier !== 'card').map(cardHTML).join('')}</div>
    ${(() => { const mini = shown.filter(e => e.tier === 'card'); return mini.length ? `
    <h2 class="serif mini-head">更多細節</h2>
    <p class="mini-lead">每張一張圖、一句話、一個署名。</p>
    <div class="cards mini">${mini.map(cardHTML).join('')}</div>` : ''; })()}`;
}

function section(title, cls, items, fn) {
  if (!items || !items.length) return '';
  return `
    <section class="sec">
      <h2 class="serif">${title}</h2>
      <ul class="${cls} body">${items.map((t, n) => fn(t.replace(/^- /, ''), n)).join('')}</ul>
    </section>`;
}
function timelineItem(text, slug) {
  const d = text.match(/^(\\d{4})(?:-(\\d{2})(?:-(\\d{2}))?)?\\s+(.*)$/);
  if (!d) return `<li><span></span><span>${withFn(linkify(text), slug)}</span></li>`;
  const md = d[3] ? `${+d[2]} 月 ${+d[3]} 日` : d[2] ? `${+d[2]} 月` : '';
  return `<li><span class="t-year serif">${d[1]}${md ? `<span class="t-day">${md}</span>` : ''}</span><span>${withFn(linkify(fmtDate(d[4])), slug)}</span></li>`;
}
function voiceItem(text, slug) {
  const i = text.indexOf('：');
  if (i > 0 && i < 60) {
    return `<li><span class="who">${linkify(fmtDate(text.slice(0, i)))}</span>${withFn(linkify(fmtDate(text.slice(i + 1))), slug)}</li>`;
  }
  return `<li>${withFn(linkify(fmtDate(text)), slug)}</li>`;
}

// 比較設計學：演變（縱向）、同一個問題（橫向）、法庭
function splitRow(text) {
  const d = text.match(/^(\\d{4})(?:-(\\d{2})(?:-(\\d{2}))?)?\\s+(.*)$/);
  if (!d) return null;
  const rest = d[4], i = rest.indexOf('：');
  const head = i > 0 && i < 80 ? rest.slice(0, i) : '';
  const body = head ? rest.slice(i + 1) : rest;
  const [org, what] = head.includes('｜') ? head.split('｜') : ['', head];
  const when = d[3] ? `${d[1]} 年 ${+d[2]} 月 ${+d[3]} 日` : d[2] ? `${d[1]} 年 ${+d[2]} 月` : `${d[1]} 年`;
  return { year: +d[1], key: d[1] + (d[2] || '00') + (d[3] || '00'), when, org: org.trim(), what: what.trim(), body };
}
function renderEvolution(items, slug) {
  const rows = (items || []).map(t => splitRow(t.replace(/^- /, ''))).filter(Boolean);
  if (rows.length < 2) return '';
  return `
    <section class="sec evo">
      <h2 class="serif">演變</h2>
      <ol class="evo-list" tabindex="0" aria-label="演變，由早到晚">
        ${rows.map(r => `<li><span class="evo-year serif">${r.year}</span><strong>${esc(r.what)}</strong><span class="evo-body">${withFn(linkify(fmtDate(r.body)), slug)}</span></li>`).join('')}
      </ol>
    </section>`;
}
function renderSameProblem(items, slug) {
  const rows = (items || []).map(t => splitRow(t.replace(/^- /, ''))).filter(Boolean)
    .sort((a, b) => a.key.localeCompare(b.key));
  if (rows.length < 2) return '';
  const lo = rows[0].year, hi = Math.max(rows[rows.length - 1].year, lo + 1);
  const pos = y => ((y - lo) / (hi - lo) * 100).toFixed(2);
  const isApple = r => r.org === 'Apple';
  return `
    <section class="sec same">
      <h2 class="serif">同一個問題</h2>
      <p class="same-note">不同公司在不同的時間，各自出貨了自己的做法。這裡只列出貨日期與做法。</p>
      <div class="axis" aria-hidden="true">
        <span class="axis-line"></span>
        ${rows.map(r => `<span class="axis-dot${isApple(r) ? ' apple' : ''}" style="left:${pos(r.year)}%"></span>`).join('')}
        <span class="axis-y" style="left:0">${lo}</span><span class="axis-y end" style="left:100%">${hi}</span>
      </div>
      <ul class="same-list">
        ${rows.map(r => `<li class="${isApple(r) ? 'apple' : ''}"><span class="same-when">${r.when}</span><span class="same-org">${esc(r.org)}</span><strong>${esc(r.what)}</strong><span class="same-body">${withFn(linkify(fmtDate(r.body)), slug)}</span></li>`).join('')}
      </ul>
    </section>`;
}
function courtItem(text, slug) {
  const r = splitRow(text);
  if (!r) return `<li><span></span><span>${withFn(linkify(text), slug)}</span></li>`;
  const [y, ...md] = r.when.split(' 年 ');
  return `<li><span class="t-year serif">${y}${md.length ? `<span class="t-day">${md.join('')}</span>` : ''}</span><span>${r.org ? `<span class="who">${esc(r.org)}${r.what ? '　' + esc(r.what).replace(/（[^）]{1,40}）/g, m => `<span class="nowrap">${m}</span>`) : ''}</span>` : ''}${withFn(linkify(fmtDate(r.body)), slug)}</span></li>`;
}

function renderEntry(slug) {
  const i = entries.findIndex(x => x.slug === slug);
  if (i < 0) return renderExhibition();
  const e = entries[i], prev = entries[i - 1], next = entries[i + 1];
  const S = e.sections;
  const src = (S['原件'] || []).map(t => t.replace(/^- /, '').match(/^\\[\\^(\\d+)\\]:\\s*(.*)$/)).filter(Boolean);
  const editor = e.editor.replace(/^編者：/, '');
  return `
    <article class="entry-view">
      <a class="back-btn" href="/">‹ 展品</a>
      ${e.cover ? `<figure class="hero-plate"><button class="paper" type="button" data-zoom aria-label="放大看這張圖"><img src="${esc(e.cover.src)}" alt="${esc(e.cover.caption)}" decoding="async" fetchpriority="high"></button></figure>` : ''}
      <div class="no">${esc(numOf(e))}</div>
      <h1 class="serif" tabindex="-1">${esc(nameOf(e))}</h1>
      <div class="shipped">首次出貨　${withFn(esc(fmtDate(e.ship)), e.slug)}</div>
      ${(e.kinds || []).length ? `<div class="kinds"><span>原件</span>${e.kinds.map(([k, n]) => `<span class="kind">${esc(k)} ${n}</span>`).join('')}</div>` : ''}
      <p class="thesis serif">${esc(e.thesis)}</p>
      ${(e.video || '').startsWith('https://') ? `<a class="watch" href="${esc(e.video)}" target="_blank" rel="noopener">看影片</a>` : ''}
      ${editor ? `<div class="byline">撰文　${linkify(fmtDate(editor))}</div>` : ''}
      ${renderLab(e.slug)}
      ${e.svgs.length ? `
        <div class="plates" role="region" aria-label="專利圖" tabindex="0">
          ${e.svgs.map(s => `
            <figure class="plate-item">
              <button class="paper" type="button" data-zoom aria-label="放大看這張圖"><img src="${esc(s.src)}" alt="${esc(s.caption)}" loading="lazy" decoding="async"></button>
              <figcaption>${esc(s.caption)}</figcaption>
            </figure>`).join('')}
        </div>` : ''}
      ${renderEvolution(S['演變'], e.slug)}
      ${section('那時候', 'timeline context', S['那時候'], t => timelineItem(t, e.slug))}
      ${section('時間線', 'timeline', S['記錄'], t => timelineItem(t, e.slug))}
      ${renderSameProblem(S['同一個問題'], e.slug)}
      ${section('上過法庭', 'timeline court', S['法庭'], t => courtItem(t, e.slug))}
      ${section('各方說法', 'voices', S['說法'], t => voiceItem(t, e.slug))}
      ${section('還沒解開的問題', 'questions', S['未解'], (t, n) => `<li><span class="serif">${withFn(linkify(t), e.slug)}</span> <a class="q-help" href="${helpHref(e.slug, { q: n + 1 })}">我知道答案</a></li>`)}
      ${AI_ENDPOINT ? renderAsk(e) : ''}
      ${(e.kin || []).length ? `
        <section class="kin">
          <h2 class="sec-title">同樣的名字，也出現在</h2>
          <ul>${e.kin.map(k => { const o = entries.find(x => x.slug === k.slug); return o ? `<li><a href="${hashFor('entry', { slug: o.slug })}">${o.cover ? `<span class="kthumb"><img src="${esc(o.cover.src)}" alt="" loading="lazy" decoding="async"></span>` : '<span></span>'}<span class="ktext"><strong class="serif">${esc(nameOf(o))}</strong><span>${esc(k.names.join('、'))}</span></span></a></li>` : ''; }).join('')}</ul>
        </section>` : ''}
      ${src.length ? `
        <details class="sources" id="sources">
          <summary>出處（${src.length}）</summary>
          <ol>${src.map(m => `<li id="src-${m[1]}" tabindex="-1"><span>${m[1]}</span><span>${linkify(m[2])}</span></li>`).join('')}</ol>
        </details>` : ''}
      <p class="updated">${e.updated ? `最後更新　${esc(fmtDate(e.updated))}　·　` : ''}<a href="${helpHref(e.slug)}">發現錯誤或有補充</a>　·　<a href="/entry/${esc(e.slug)}.md">原始檔</a></p>
      <nav class="next" aria-label="其他展品">
        ${prev ? `<a href="${hashFor('entry', { slug: prev.slug })}">${prev.cover ? `<img class="nthumb" src="${esc(prev.cover.src)}" alt="" loading="lazy" decoding="async">` : ''}<span>上一件</span><strong>${esc(nameOf(prev))}</strong></a>` : ''}
        ${next ? `<a class="r" href="${hashFor('entry', { slug: next.slug })}">${next.cover ? `<img class="nthumb" src="${esc(next.cover.src)}" alt="" loading="lazy" decoding="async">` : ''}<span>下一件</span><strong>${esc(nameOf(next))}</strong></a>` : ''}
      </nav>
    </article>`;
}

function filterByInventor(name) {
  state.person = name;
  state.month = 'all';
  state.q = '';
  setView('calendar');
}

const featured = calendar.filter(r => r.tier === 'featured');
function entryForRow(r) {
  return r.entry ? entries.find(e => e.slug === r.entry) : null;
}
function eventOf(r) {
  return /申請/.test(r.anchor) ? '申請了這項專利' : /核准/.test(r.anchor) ? '取得了這項專利' : '公開了這項專利';
}
// 出貨那一句：使用手冊只證明「那時已經有」，不說成首次出貨
function shipText(r) {
  const s = String(r.shipDate || '');
  if (!s) return '';
  const product = esc(String(r.shipProduct || '').replace(/（PDF[^）]*）/g, '').trim());
  const date = esc(fmtDate(s.replace(/^不晚於\\s*/, '').replace(/\\s*發表$/, '')));
  if (s.startsWith('不晚於')) return `${date}的《${product}》已經寫到它。`;
  if (/發表$/.test(s)) return `它在 ${date}隨 ${product} 發表。`;
  return `它最早出現在 ${date}，${product}。`;
}
function patentNo(r) { return r.anchor.replace(/\\s*(核准|申請|公開).*$/, ''); }

// 今天：照讀者裝置上的日期；當天沒有收錄就找下一天
function pickToday() {
  const now = new Date();
  const key = d => String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  for (let i = 0; i < 366; i++) {
    const d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + i);
    const r = featured.find(x => x.day === key(d));
    if (r) return { r, exact: i === 0, today: now };
  }
  return null;
}
function renderToday() {
  const t = pickToday();
  if (!t) return '';
  const { r, exact } = t;
  const [m, d] = r.day.split('-').map(Number);
  const e = entryForRow(r);
  const y = r.date.slice(0, 4);
  const names = r.inventors.slice(0, 3).join('、') + (r.inventors.length > 3 ? ` 等 ${r.inventors.length} 人` : '');
  const fig = (e && e.cover) || r.figure;
  const plate = fig
    ? `<img src="${esc(fig.src)}" alt="" decoding="async">`
    : `<div class="leaf serif" aria-hidden="true"><span class="leaf-m">${m} 月</span><span class="leaf-d">${d}</span></div>`;
  return `
    <section class="today" aria-labelledby="todayTitle">
      <div class="today-plate">${plate}</div>
      <div class="today-body">
        <h2 id="todayTitle" class="today-date serif">${exact ? '今天' : '下一個日子'}，${m} 月 ${d} 日</h2>
        ${exact ? '' : `<p class="today-lead">今天沒有收錄的細節，先看最近的這一天。</p>`}
        <h3 class="today-name serif">${esc(r.detail)}</h3>
        <p class="today-text">${y} 年的${exact ? '今天' : '這一天'}，Apple ${eventOf(r)}。${shipText(r)}</p>
        ${names ? `<p class="today-names">署名：${esc(names)}</p>` : ''}
        <div class="today-foot">
          <a class="today-link" href="${e ? hashFor('entry', { slug: e.slug }) : hashFor('calendar') + m + '/'}">${e ? '看完整展品' : `看 ${m} 月的其他細節`} ›</a>
          <a class="today-cite" href="${esc(r.patentUrl)}" target="_blank" rel="noopener">依據 ${esc(patentNo(r))}</a>
        </div>
      </div>
    </section>`;
}
function calList() {
  const q = state.q.trim().toLowerCase();
  const rows = featured.filter(r => {
    if (state.month !== 'all' && String(r.month) !== state.month) return false;
    if (state.person && !r.inventors.includes(state.person)) return false;
    if (q && ![r.detail, r.shipProduct, r.inventors.join(' ')].join(' ').toLowerCase().includes(q)) return false;
    return true;
  });
  if (!rows.length) return `<p class="empty">沒有符合的細節。</p>`;
  const byMonth = new Map();
  rows.forEach(r => { if (!byMonth.has(r.month)) byMonth.set(r.month, []); byMonth.get(r.month).push(r); });
  return [...byMonth].map(([m, list]) => `
    <section class="month">
      <h2 class="serif">${m} 月</h2>
      ${list.map(r => {
        const e = entryForRow(r);
        const kind = /申請/.test(r.anchor) ? '申請專利' : /核准/.test(r.anchor) ? '取得專利' : '公開專利';
        const pno = patentNo(r);
        const names = r.inventors.slice(0, 4).map(n => `<button type="button" class="inv-btn" data-person="${esc(n)}">${esc(n)}</button>`).join('');
        return `
          <div class="row">
            <div class="day serif">${+r.day.split('-')[1]} 日</div>
            <div>
              <div class="detail-title">${e ? `<a href="${hashFor('entry', { slug: e.slug })}">${esc(r.detail)}</a>` : esc(r.detail)}</div>
              <div class="meta">${esc(fmtDate(r.date))}${kind}，<a href="${esc(r.patentUrl)}" target="_blank" rel="noopener">${esc(pno)}</a>${r.shipDate ? `。${shipText(r)}` : ''}</div>
              ${r.inventors.length ? `<div class="names">${names}${r.inventors.length > 4 ? `<span class="more">等 ${r.inventors.length} 人</span>` : ''}</div>` : ''}
            </div>
          </div>`;
      }).join('')}
    </section>`).join('');
}
function renderCalendar() {
  return `
    <section class="hero">
      <h1 class="serif" tabindex="-1">一年裡的每一天</h1>
      <p>依月日排列的 Apple 細節。每一則都對應那一天：申請專利、取得專利，或開始出貨。點一個名字，看同一個人還做過什麼。</p>
    </section>
    <div class="toolbar">
      <div class="seg" role="group" aria-label="月份">
        <button type="button" data-month="all" aria-pressed="${state.month === 'all'}">全年</button>
        ${Array.from({ length: 12 }, (_, i) => `<button type="button" data-month="${i + 1}" aria-pressed="${state.month === String(i + 1)}">${i + 1} 月</button>`).join('')}
      </div>
      <input id="qInput" type="search" aria-label="搜尋細節或人名" placeholder="搜尋細節或人名" value="${esc(state.q)}">
    </div>
    ${state.person ? `<div class="filter-note">只看 ${esc(state.person)} 參與的細節 <button type="button" class="inv-btn" id="clearPerson">看全部</button></div>` : ''}
    <div id="calList">${calList()}</div>`;
}

function peopleList() {
  const map = new Map();
  featured.forEach(r => r.inventors.forEach(n => { if (n) map.set(n, (map.get(n) || 0) + 1); }));
  const q = state.pq.trim().toLowerCase();
  const list = [...map].filter(([n]) => !q || n.toLowerCase().includes(q)).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
  if (!list.length) return `<p class="empty">找不到這個名字。</p>`;
  return `<div class="people">${list.map(([n, c]) => `
    <button type="button" class="person" data-person="${esc(n)}"><span class="pname">${esc(n)}</span><span class="pcount">${c} 個細節</span></button>`).join('')}</div>`;
}
function renderPeople() {
  return `
    <section class="hero">
      <h1 class="serif" tabindex="-1">署名的人</h1>
      <p>專利上署名的設計師與工程師。點一個名字，看他們參與過哪些細節。</p>
    </section>
    <div class="toolbar">
      <input id="pqInput" type="search" aria-label="搜尋人名" placeholder="搜尋人名" value="${esc(state.pq)}">
    </div>
    <div id="peopleList">${peopleList()}</div>`;
}

// 讀者補充：每個問題、每件展品都能直接回報
const AI_ENDPOINT = '__AI_ENDPOINT__';
const SITE = 'https://signature.aaronlau.me';
function helpHref(slug, o = {}) {
  const p = new URLSearchParams({ entry: slug });
  if (o.q) p.set('q', o.q);
  if (o.qt) p.set('qt', o.qt.slice(0, 200));
  return '/contribute/?' + p;
}
const HOW = ['我讀過原件', '我在 Apple 工作過，或參與過這件事', '我看過報導、訪談或書', '我自己用過、拆過或量過'];
function aiPrompt(e) {
  const where = e ? `${SITE}/entry/${e.slug}/（${nameOf(e)}）` : '［展品網址］';
  return `請先讀 ${SITE}/contribute.md 的投稿說明。我想補充 Signature 的這件展品：${where}。我知道的事是：［寫在這裡］。請幫我找出可以查證的原始出處，照說明整理成一份投稿。查不到出處的地方請直接說查不到，不要猜。`;
}
function renderContribute() {
  const qs = new URLSearchParams(location.search);
  const e = entries.find(x => x.slug === qs.get('entry'));
  const qn = +qs.get('q');
  const open = e && (e.sections['未解'] || [])[qn - 1];
  const asked = open ? open.replace(/^- /, '') : (qs.get('qt') || '').slice(0, 200);
  return `
    <article class="entry-view prose contribute">
      <h1 class="serif" tabindex="-1">一起補上出處</h1>
      <p class="thesis serif">每一件展品都還有沒解開的問題。你知道答案、發現寫錯了，或手上有我們沒找到的原件，請告訴我們。</p>
      <form class="cform" novalidate>
        ${asked ? `<div class="asked"><span>你要回答的問題</span><p class="serif">${withFn(linkify(asked), e ? e.slug : '')}</p><input type="hidden" name="question" value="${esc(asked)}"></div>` : ''}
        <div class="field">
          <label for="cEntry">關於哪一件展品</label>
          <select id="cEntry" name="entry">
            <option value="">不限，或是新的題目</option>
            ${entries.map(x => `<option value="${esc(x.slug)}"${e && x.slug === e.slug ? ' selected' : ''}>${esc(numOf(x))}　${esc(nameOf(x))}</option>`).join('')}
          </select>
        </div>
        <div class="field">
          <label for="cBody">你知道什麼</label>
          <span class="hint" id="cBodyHint">寫下事實就好。有日期、人名或型號，請一起寫。</span>
          <textarea id="cBody" name="body" required minlength="10" maxlength="4000" aria-describedby="cBodyHint" data-error="cBodyErr"></textarea>
          <p class="err" id="cBodyErr">請至少寫 10 個字。</p>
        </div>
        <div class="field">
          <label for="cSource">出處</label>
          <span class="hint" id="cSourceHint">網址、書名和頁碼，或文件名稱。沒有出處也可以先告訴我們，我們會去找。</span>
          <input id="cSource" name="source" type="text" maxlength="1000" aria-describedby="cSourceHint">
        </div>
        <fieldset class="field">
          <legend>你怎麼知道的</legend>
          <div class="choices">${HOW.map(h => `<label class="choice"><input type="radio" name="how" value="${esc(h)}"> ${esc(h)}</label>`).join('')}</div>
        </fieldset>
        <div class="field two">
          <div>
            <label for="cName">怎麼稱呼你（選填）</label>
            <input id="cName" name="name" type="text" maxlength="80" autocomplete="nickname">
          </div>
          <div>
            <label for="cContact">聯絡方式（選填）</label>
            <input id="cContact" name="contact" type="text" maxlength="200" autocomplete="email" aria-describedby="cContactHint">
            <span class="hint after" id="cContactHint">只用來回問細節，不會公開。</span>
          </div>
        </div>
        <div class="hp" aria-hidden="true"><label>網站 <input name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="send">
          <button class="today-link" type="submit">送出</button>
          <p class="cstatus" role="status"></p>
        </div>
        <p class="hint">我們會先核對出處，確認之後才放上網站。有留稱呼的話，採用時會在展品頁寫上你的名字。</p>
      </form>
      <div class="cdone" hidden tabindex="-1">
        <h2 class="serif">收到了，謝謝你。</h2>
        <p>我們核對出處之後，會更新這件展品。</p>
        <p><a href="${e ? hashFor('entry', { slug: e.slug }) : '/'}">${e ? '回到' + esc(nameOf(e)) : '回到展品'}</a>　·　<a href="${location.pathname + location.search}" data-again>再寫一則</a></p>
      </div>

      <h2 class="serif">跟你的 AI 說</h2>
      <p>習慣用 ChatGPT、Claude 或其他 AI 助理的話，把下面這段話貼給它。它會幫你找出處、照我們的格式整理好，你再貼回上面的表單。</p>
      <div class="prompt-box">
        <pre id="aiPrompt">${esc(aiPrompt(e))}</pre>
        <span class="copy"><button type="button" class="lab-btn copy-btn" data-copy="aiPrompt">複製</button><span class="tip" role="status"></span></span>
      </div>

      <h2 class="serif">你的資料</h2>
      <p>表單只收你填寫的內容。聯絡方式只有編輯看得到，不會公開，也不會拿來寄任何東西。</p>
    </article>`;
}
let lastTip = '';
function bindContribute() {
  const form = app.querySelector('.cform');
  if (!form) return;
  const status = form.querySelector('.cstatus');
  const body = form.querySelector('#cBody');
  const sync = el => {
    const bad = el.matches(':user-invalid');
    el.setAttribute('aria-invalid', bad ? 'true' : 'false');
    const ids = (el.getAttribute('aria-describedby') || '').split(' ').filter(x => x && x !== el.dataset.error);
    if (bad) ids.push(el.dataset.error);
    el.setAttribute('aria-describedby', ids.join(' '));
  };
  body.setAttribute('aria-invalid', 'false');
  ['blur', 'input'].forEach(t => body.addEventListener(t, () => sync(body)));
  form.addEventListener('submit', async ev => {
    ev.preventDefault();
    if (!form.checkValidity()) { body.focus(); body.classList.add('tried'); sync(body); return; }
    const btn = form.querySelector('[type=submit]');
    btn.disabled = true;
    status.textContent = '送出中…';
    try {
      const r = await fetch('/api/contribute', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(Object.fromEntries(new FormData(form))) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.message || '');
      form.hidden = true;
      const done = app.querySelector('.cdone');
      done.hidden = false;
      done.focus();
    } catch (err) {
      status.textContent = err.message || '沒有送出去。請稍後再試一次。';
      btn.disabled = false;
    }
  });
  app.querySelector('[data-again]')?.addEventListener('click', ev => { ev.preventDefault(); render(); });
  app.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const tip = b.nextElementSibling;
    let msg;
    try { await navigator.clipboard.writeText(document.getElementById(b.dataset.copy).innerText.trim()); msg = '已複製'; }
    catch { msg = '沒有複製成功，請手動選取'; }
    if (msg === lastTip) msg += ' ';
    lastTip = msg;
    tip.textContent = '';
    requestAnimationFrame(() => tip.textContent = msg);
    clearTimeout(b._t);
    b._t = setTimeout(() => tip.textContent = '', 2400);
  }));
}

// 問這件展品：AI 只讀這一頁和它的出處
function renderAsk(e) {
  return `
    <section class="ask" id="ask" hidden aria-labelledby="askTitle">
      <h3 id="askTitle">問問這件展品</h3>
      <p class="ask-note">AI 只根據這一頁和它的出處回答，並標出依據；查不到就會直說。</p>
      <form class="ask-form">
        <label class="visually-hidden" for="askInput">你的問題</label>
        <input id="askInput" name="q" type="text" maxlength="300" required autocomplete="off" enterkeyhint="send" placeholder="例如：這個設計最早出現在哪一台？">
        <button class="lab-btn" type="submit">問</button>
      </form>
      <div class="ask-out" aria-live="polite"></div>
      <button class="lab-btn ask-more" type="button">請 AI 再提三個問題</button>
      <div class="ts"></div>
    </section>`;
}
let aiCfg = null, tsId = null, tsEl = null, tsWait = null;
function aiConfig() {
  return aiCfg ||= fetch(AI_ENDPOINT).then(r => r.ok ? r.json() : null).catch(() => null);
}
function tsToken(box, key) {
  return new Promise((res, rej) => {
    tsWait = { res, rej };
    const start = () => {
      const el = box.querySelector('.ts');
      if (tsId !== null && tsEl === el) return turnstile.reset(tsId);
      tsEl = el;
      tsId = turnstile.render(el, {
        sitekey: key, action: 'signature-ask', appearance: 'interaction-only',
        callback: t => tsWait?.res(t), 'error-callback': () => tsWait?.rej(new Error('ts')),
      });
    };
    if (window.turnstile) return start();
    const s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
    s.onload = start; s.onerror = () => rej(new Error('ts'));
    document.head.append(s);
  });
}
async function mountAsk(slug) {
  const box = document.getElementById('ask');
  if (!box || !AI_ENDPOINT) return;
  const cfg = await aiConfig();
  if (!cfg?.enabled || state.entrySlug !== slug || !document.contains(box)) return;
  tsId = null;
  box.hidden = false;
  const out = box.querySelector('.ask-out');
  const more = box.querySelector('.ask-more');
  const call = async body => {
    const token = await tsToken(box, cfg.turnstile_site_key);
    const r = await fetch(AI_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ slug, turnstile: token, ...body }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.message || '');
    return j;
  };
  const busy = (on, msg) => { box.toggleAttribute('aria-busy', on); box.querySelectorAll('button, input').forEach(b => b.disabled = on); if (msg) out.innerHTML = `<p class="ask-wait">${msg}</p>`; };
  box.querySelector('.ask-form').addEventListener('submit', async ev => {
    ev.preventDefault();
    const q = box.querySelector('#askInput').value.trim();
    if (!q) return;
    busy(true, '正在讀這件展品的資料…');
    try {
      const j = await call({ mode: 'ask', question: q });
      const cites = (j.cites || []).map(n => `[^${n}]`).join('');
      out.innerHTML = `
        <div class="ask-a">
          <p class="ask-q">${esc(q)}</p>
          <p class="serif">${withFn(esc(j.answer || ''), slug)}${cites && !/\\[\\^\\d+\\]/.test(j.answer || '') ? ' ' + withFn(cites, slug) : ''}</p>
          <p class="ask-fine">${j.found === false ? `你知道答案的話，<a href="${helpHref(slug, { qt: q })}">告訴我們</a>。` : 'AI 整理的回答可能有錯，請以出處為準。'}</p>
        </div>`;
    } catch (err) { out.innerHTML = `<p class="ask-wait">${esc(err.message || '現在問不了。請稍後再試。')}</p>`; }
    busy(false);
  });
  more.addEventListener('click', async () => {
    busy(true, '正在想還有什麼值得查的…');
    try {
      const j = await call({ mode: 'questions' });
      out.innerHTML = `<ul class="questions ask-qs">${(j.questions || []).map(q => `<li><span class="serif">${esc(q)}</span> <a class="q-help" href="${helpHref(slug, { qt: q })}">我知道答案</a></li>`).join('')}</ul><p class="ask-fine">這些問題由 AI 提出，還沒有人查證。</p>`;
    } catch (err) { out.innerHTML = `<p class="ask-wait">${esc(err.message || '現在問不了。請稍後再試。')}</p>`; }
    busy(false);
  });
}

function renderAbout() {
  return `
    <article class="entry-view prose">
      <h1 class="serif" tabindex="-1">關於 Signature</h1>
      <p class="thesis serif">每一個名字，都要有出處。</p>
      <p>Signature 收錄 Apple 已經出貨的設計細節：介面裡的一個手勢、機身上的一道工藝、門市裡的一座樓梯。我們從各國公開的專利找出署名的設計師與工程師，再對照 Apple 的新聞稿、支援文件、各地的認證資料與產品本身，確認這個細節真的出貨了。</p>
      <h2 class="serif">兩種句子</h2>
      <p>每一篇都把兩種句子分開寫。「時間線」只寫當年留下的東西，例如專利、產品與官方文件，日期與名字都照原文。「各方說法」寫事後的講述，例如訪談、報導與拆解，每一條都寫明誰說的、什麼時候說的。我們自己的推論也歸在說法裡，並且署名。</p>
      <h2 class="serif">不猜</h2>
      <p>找不到出處的事，我們不猜，寫進「還沒解開的問題」。你知道答案的話，<a href="/contribute/">告訴我們</a>。</p>
      <h2 class="serif">圖</h2>
      <p>頁面上的專利圖，都依公開的專利原圖重新繪製。</p>
    </article>`;
}

// 切換分類：每張卡片各自移到新位置
function filterGallery(k) {
  const tag = () => document.querySelectorAll('a.card').forEach(c => {
    c.style.viewTransitionName = 'c-' + c.getAttribute('href').split('/')[2].slice(0, 3);
    c.style.viewTransitionClass = 'card';
  });
  const apply = () => { state.gallery = k; render(); };
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return apply();
  tag();
  const t = document.startViewTransition(() => { apply(); tag(); });
  t.ready.catch(() => {});
  t.finished.finally(() => document.querySelectorAll('a.card').forEach(c => { c.style.viewTransitionName = ''; c.style.viewTransitionClass = ''; }));
}
function swap(update) {
  if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.startViewTransition(update).ready.catch(() => {});
  else update();
}
function render() {
  if (state.view === 'entry') {
    app.innerHTML = renderEntry(state.entrySlug); mountLab(state.entrySlug); mountAsk(state.entrySlug);
    // 展品的出處收成最底下一行小字，不打斷句子
    app.querySelectorAll('.lab').forEach(l => {
      const c = [...l.querySelectorAll('.cite')];
      if (!c.length) return;
      const refs = [...new Set(c.flatMap(x => x.textContent.split('、')).map(t => t.trim()).filter(Boolean))];
      c.forEach(x => x.remove());
      l.insertAdjacentHTML('beforeend', `<div class="lab-cite">依據 ${refs.map(esc).join('、')}</div>`);
    });
  }
  else if (state.view === 'calendar') {
    app.innerHTML = renderCalendar();
    app.querySelectorAll('[data-month]').forEach(b => b.onclick = () => { state.month = b.dataset.month; swap(render); });
    document.getElementById('qInput').oninput = e => { state.q = e.target.value; document.getElementById('calList').innerHTML = calList(); };
    const c = document.getElementById('clearPerson');
    if (c) c.onclick = () => { state.person = ''; swap(render); };
  }
  else if (state.view === 'people') {
    app.innerHTML = renderPeople();
    document.getElementById('pqInput').oninput = e => { state.pq = e.target.value; document.getElementById('peopleList').innerHTML = peopleList(); };
  }
  else if (state.view === 'about') app.innerHTML = renderAbout();
  else if (state.view === 'contribute') { app.innerHTML = renderContribute(); bindContribute(); }
  else {
    app.innerHTML = renderExhibition();
    app.querySelectorAll('[data-gallery]').forEach(b => b.onclick = () => filterGallery(b.dataset.gallery));
  }
}
app.addEventListener('click', ev => {
  const z = ev.target.closest('[data-zoom]');
  if (z) return openViewer(z);
  const p = ev.target.closest('[data-person]');
  if (p) filterByInventor(p.dataset.person);
});

// 點圖放大
const viewer = document.querySelector('.viewer');
const vImg = viewer.querySelector('.viewer-stage img');
const vStage = viewer.querySelector('.viewer-stage');
let vList = [], vIndex = 0, vFrom = null;
function showPlate(i) {
  vIndex = (i + vList.length) % vList.length;
  const img = vList[vIndex];
  viewer.classList.remove('zoomed');
  vImg.src = img.currentSrc || img.src;
  vImg.alt = img.alt;
  viewer.querySelector('.viewer-cap').textContent = img.alt;
  viewer.querySelector('.viewer-prev').hidden = viewer.querySelector('.viewer-next').hidden = vList.length < 2;
}
function openViewer(btn) {
  // 同一張圖（頁首大圖與圖版第一張）只算一次
  const seen = new Set();
  vList = [...app.querySelectorAll('[data-zoom] img')].filter(i => !seen.has(i.src) && seen.add(i.src));
  vFrom = btn;
  showPlate(vList.findIndex(i => i.src === btn.querySelector('img').src));
  viewer.showModal();
}
viewer.addEventListener('close', () => { viewer.classList.remove('zoomed'); vFrom?.focus(); });
viewer.querySelector('.viewer-close').onclick = () => viewer.close();
viewer.querySelector('.viewer-prev').onclick = () => showPlate(vIndex - 1);
viewer.querySelector('.viewer-next').onclick = () => showPlate(vIndex + 1);
viewer.addEventListener('keydown', ev => {
  if (vList.length > 1 && ev.key === 'ArrowLeft') showPlate(vIndex - 1);
  if (vList.length > 1 && ev.key === 'ArrowRight') showPlate(vIndex + 1);
});
vImg.addEventListener('click', ev => {
  const r = vImg.getBoundingClientRect();
  const fx = (ev.clientX - r.left) / r.width, fy = (ev.clientY - r.top) / r.height;
  const on = viewer.classList.toggle('zoomed');
  if (on) {
    // 點哪裡就放大哪裡
    vStage.scrollLeft = fx * vImg.offsetWidth - vStage.clientWidth / 2;
    vStage.scrollTop = fy * vImg.offsetHeight - vStage.clientHeight / 2;
  }
});

route();
</script>
</body>
</html>
"""


# 讀者問答的端點（AI System 6 的共用額度）。端點上線前留空，頁面就不顯示問答。
AI_ENDPOINT = os.environ.get("SIGNATURE_AI", "")


def main() -> int:
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    # 每個重繪過的專利資料夾都複製；資料夾清單以 manifest 為準
    manifest = json.loads((ROOT / "design" / "patents" / "manifest.json").read_text(encoding="utf-8"))
    for folder in (k for k in manifest if not k.startswith("_")):
        src_d = ROOT / "design" / "patents" / folder
        dst_d = SITE_DIR / "assets" / folder
        dst_d.mkdir(parents=True, exist_ok=True)
        if src_d.exists():
            for p in sorted(src_d.glob("fig-*.svg")):
                shutil.copy2(p, dst_d / p.name)

    ill = ROOT / "design" / "illustrations"
    if ill.exists():
        (SITE_DIR / "assets" / "illustrations").mkdir(parents=True, exist_ok=True)
        for p in sorted(ill.glob("*.svg")):
            shutil.copy2(p, SITE_DIR / "assets" / "illustrations" / p.name)
    entries = [parse_entry(p) for p in sorted(ENTRIES_DIR.glob("*.md"), key=lambda p: int(p.name.split("-")[0]))]
    cal = load_calendar()
    link_entries(entries, cal)
    link_kin(entries)
    data = {"entries": entries, "calendar": cal}
    data_js = "window.SIGNATURE_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n"
    (SITE_DIR / "data.js").write_text(data_js, encoding="utf-8")
    # 網址帶內容雜湊：頁面和資料一起更新，瀏覽器不會拿舊資料配新頁面
    ver = hashlib.sha256(data_js.encode("utf-8")).hexdigest()[:10]
    shell = HTML_TEMPLATE.replace('<script src="/data.js"></script>', f'<script src="/data.js?v={ver}"></script>')
    shell = shell.replace('__AI_ENDPOINT__', AI_ENDPOINT)

    # 每個網址一個真實的 HTML 檔，各有自己的標題、摘要、分享圖與結構化資料
    for e in entries:
        e["published"] = seo.first_published(ENTRIES_DIR / f"{e['slug']}.md")
    cards = prerender.cards(entries, ROOT)
    for old in (SITE_DIR / "entry").glob("*") if (SITE_DIR / "entry").exists() else []:
        name = old.name[:-3] if old.suffix == ".md" else old.name
        if not any(e["slug"] == name for e in entries):
            old.unlink() if old.is_file() else shutil.rmtree(old)
    pages = {"/": seo.home_head(cards["home"][1])}
    pages |= {f"/{v}/": seo.view_head(v, cards["home"][1]) for v in seo.VIEWS}
    pages |= {seo.entry_path(e): seo.entry_head(e, cards[e["slug"]][1]) for e in entries}
    for path, head in pages.items():
        f = SITE_DIR / path.strip("/") / "index.html" if path != "/" else SITE_DIR / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(shell.replace("<!--HEAD-->", head), encoding="utf-8")
    today = datetime.date.today().isoformat()
    (SITE_DIR / "sitemap.xml").write_text(seo.sitemap(entries, today), encoding="utf-8")
    (SITE_DIR / "robots.txt").write_text(seo.robots(), encoding="utf-8")
    (SITE_DIR / "llms.txt").write_text(seo.llms(entries), encoding="utf-8")
    (SITE_DIR / "llms-full.txt").write_text(seo.llms_full(entries, ROOT), encoding="utf-8")
    # 每件展品的原始檔，以及給讀者與 AI 助理的投稿說明
    for e in entries:
        shutil.copy2(ENTRIES_DIR / f"{e['slug']}.md", SITE_DIR / "entry" / f"{e['slug']}.md")
    shutil.copy2(ROOT / "CONTRIBUTING.md", SITE_DIR / "contribute.md")
    (SITE_DIR / "_headers").write_text(
        "/*.md\n  Content-Type: text/markdown; charset=utf-8\n  Access-Control-Allow-Origin: *\n"
        "/*.txt\n  Content-Type: text/plain; charset=utf-8\n", encoding="utf-8")
    if os.environ.get("SIGNATURE_FAST") != "1":
        drawn = prerender.render_cards(cards, SITE_DIR, ROOT)
        prerender.prerender(SITE_DIR, list(pages))
        print(f"分享圖重畫 {drawn} 張；{len(pages)} 個網址已填入內文")
    featured_cnt = sum(1 for r in cal if r["tier"] == "featured")
    print(f"Built site/: {len(entries)} entries, {len(cal)} calendar days ({featured_cnt} featured)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
