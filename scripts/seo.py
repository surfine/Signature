"""網站對外的那一面：每個網址自己的標題、摘要、分享圖、結構化資料，以及 sitemap、robots、llms.txt。

搜尋引擎、AI 助理和 iMessage、Telegram 的連結預覽都只讀伺服器給的 HTML，不跑網頁裡的程式，
也看不到網址 # 後面的部分。所以每件展品要有自己的真實網址（/entry/<slug>/）和自己的 <head>。
內文由 prerender.py 用無頭 Chrome 跑一次網站程式後填進去。
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import pathlib

SITE_URL = "https://signature.aaronlau.me"
SITE_NAME = "Signature"
HOME_TITLE = "Signature：Apple 已出貨細節的署名"
HOME_DESC = "你每天滑過、按過、走過的 Apple 設計，背後是一群有名有姓的人。這裡收錄已經出貨的細節，從專利找回他們的名字，每一句都附上出處。"

# 與網站程式裡各頁開頭的句子相同
VIEWS = {
    "calendar": ("曆日", "依月日排列的 Apple 細節。每一則都對應那一天：申請專利、取得專利，或開始出貨。"),
    "people": ("署名的人", "專利上署名的設計師與工程師。點一個名字，看他們參與過哪些細節。"),
    "contribute": ("一起補上出處", "知道某件展品的答案、發現寫錯了，或手上有原件？告訴 Signature。我們核對出處之後才會更新。"),
    "about": ("關於 Signature", "Signature 收錄 Apple 已經出貨的設計細節，從各國公開的專利找出署名的設計師與工程師，再對照官方文件與產品本身，確認這個細節真的出貨了。"),
}


def plain(s: str) -> str:
    """去掉註腳記號與 Markdown 連結語法，留下讀得懂的純文字。"""
    s = re.sub(r"\[\^\d+\]", "", s or "")
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def clip(s: str, n: int = 120) -> str:
    s = plain(s)
    if len(s) <= n:
        return s
    cut = s[:n]
    # 盡量停在句號
    k = max(cut.rfind("。"), cut.rfind("？"), cut.rfind("！"))
    return cut[: k + 1] if k > n * 0.5 else cut.rstrip("，、；：") + "…"


def name_of(e: dict) -> str:
    return e["title"].split(" ", 1)[1] if " " in e["title"] else e["title"]


def entry_path(e: dict) -> str:
    return f"/entry/{e['slug']}/"


def first_published(path: pathlib.Path) -> str:
    out = subprocess.run(["git", "log", "--diff-filter=A", "--follow", "--format=%cs", "--", str(path)],
                         capture_output=True, text=True, cwd=path.parent).stdout.split()
    return out[-1] if out else ""


def source_urls(e: dict) -> list[str]:
    urls = []
    for line in e["sections"].get("原件", []):
        urls += re.findall(r"https?://[^\s)）<>\]]+", line)
    return list(dict.fromkeys(urls))


def editor_of(e: dict) -> dict | None:
    m = re.search(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", e.get("editor", ""))
    return {"@type": "Person", "name": m.group(1), "url": m.group(2)} if m else None


def head(*, title: str, desc: str, path: str, image: str, image_alt: str, og_type: str = "website",
         ld: list[dict] | None = None, extra: str = "") -> str:
    url = SITE_URL + path
    a = lambda s: html.escape(s, quote=True)
    tags = [
        f"<title>{a(title)}</title>",
        f'<meta name="description" content="{a(desc)}">',
        f'<link rel="canonical" href="{a(url)}">',
        f'<meta property="og:site_name" content="{SITE_NAME}">',
        f'<meta property="og:locale" content="zh_TW">',
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:url" content="{a(url)}">',
        f'<meta property="og:title" content="{a(title)}">',
        f'<meta property="og:description" content="{a(desc)}">',
        f'<meta property="og:image" content="{a(image)}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{a(image_alt)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{a(title)}">',
        f'<meta name="twitter:description" content="{a(desc)}">',
        f'<meta name="twitter:image" content="{a(image)}">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="alternate" type="text/plain" title="給 AI 助理的網站導覽" href="/llms.txt">',
    ]
    if extra:
        tags.append(extra)
    for obj in ld or []:
        # </ 會提前結束 script 區塊
        tags.append('<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    return "\n".join(tags)


def og_url(name: str, stamp: str) -> str:
    return f"{SITE_URL}/og/{name}.png?v={stamp}"


def site_ld() -> dict:
    return {
        "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "alternateName": "Apple 細節的署名",
        "url": SITE_URL + "/", "inLanguage": "zh-Hant-TW", "description": HOME_DESC,
    }


def entry_head(e: dict, stamp: str) -> str:
    name = name_of(e)
    desc = clip(e["thesis"])
    title = f"{name}｜{SITE_NAME}"
    img = og_url(e["slug"], stamp)
    art = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": name, "name": e["title"], "description": desc,
        "inLanguage": "zh-Hant-TW", "url": SITE_URL + entry_path(e),
        "mainEntityOfPage": SITE_URL + entry_path(e),
        "image": [img],
        "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/"},
        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL + "/"},
    }
    if e.get("published"):
        art["datePublished"] = e["published"]
    if e.get("updated"):
        art["dateModified"] = e["updated"]
    ed = editor_of(e)
    if ed:
        art["author"] = ed
    cites = source_urls(e)
    if cites:
        art["citation"] = cites
    crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "展品", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": SITE_URL + entry_path(e)},
        ],
    }
    extra = f'<link rel="alternate" type="text/markdown" title="原始檔" href="/entry/{e["slug"]}.md">'
    if e.get("updated"):
        extra += f'\n<meta property="article:modified_time" content="{e["updated"]}">'
    return head(title=title, desc=desc, path=entry_path(e), image=img, image_alt=f"{name}的專利圖",
                og_type="article", ld=[art, crumbs], extra=extra)


def home_head(stamp: str) -> str:
    return head(title=HOME_TITLE, desc=HOME_DESC, path="/", image=og_url("home", stamp),
                image_alt="Signature：Apple 已出貨細節的署名", ld=[site_ld()])


def view_head(view: str, stamp: str) -> str:
    t, d = VIEWS[view]
    return head(title=f"{t}｜{SITE_NAME}", desc=d, path=f"/{view}/", image=og_url("home", stamp), image_alt=HOME_TITLE)


def sitemap(entries: list[dict], today: str) -> str:
    rows = [("/", today), *((f"/{v}/", today) for v in VIEWS), *((entry_path(e), e.get("updated") or today) for e in entries)]
    body = "\n".join(f"  <url><loc>{SITE_URL}{p}</loc><lastmod>{d}</lastmod></url>" for p, d in rows)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'


def robots() -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n"


def llms(entries: list[dict]) -> str:
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {HOME_DESC}",
        "",
        "每一篇把兩種句子分開：「時間線」只寫當年留下的原件（專利、產品、官方文件），「各方說法」寫事後的講述，並寫明誰說的、何時說的。找不到原件的事寫在「還沒解開的問題」，不猜。引用時請連回展品網址。",
        "",
        "## 展品",
        "",
    ]
    for e in entries:
        lines.append(f"- [{e['title']}]({SITE_URL}{entry_path(e)})：{clip(e['thesis'], 90)}")
    lines += ["", "## 其他", "", f"- [全文（Markdown）]({SITE_URL}/llms-full.txt)", f"- [關於]({SITE_URL}/about/)", f"- [投稿說明]({SITE_URL}/contribute.md)：補充出處或指正的格式", "", "每件展品的原始檔在 `/entry/<編號-名稱>.md`。", ""]
    return "\n".join(lines)


def llms_full(entries: list[dict], root: pathlib.Path) -> str:
    parts = [f"# {SITE_NAME}：全部展品\n\n> {HOME_DESC}\n"]
    for e in entries:
        md = (root / "entries" / f"{e['slug']}.md").read_text(encoding="utf-8").strip()
        parts.append(f"網址：{SITE_URL}{entry_path(e)}\n\n{md}\n")
    return "\n---\n\n".join(parts)
