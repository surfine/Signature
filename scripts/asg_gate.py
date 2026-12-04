#!/usr/bin/env python3
"""Signature 的 Apple Style Guide 門禁。

依據 Apple Style Guide（2026 年 6 月版）中能套用到正體中文內文的規則，
檢查條目與介面文字。任何「錯誤」都會讓指令以非零碼結束，條目不得視為完成。

用法：
    python3 scripts/asg_gate.py                 # 檢查 entries/ 與 README.md
    python3 scripts/asg_gate.py path/to/file.md # 檢查指定檔案（.md、.html）
    python3 scripts/asg_gate.py --strict        # 警告也算失敗

例外：
    行尾加上 <!-- asg-ignore --> 可略過該行，只用在逐字引用原件的地方，
    並在同一行說明原因。腳注定義行（[^n]: ...）、網址與 `code` 內文不檢查，
    因為原件標題要照原文抄。
"""
from __future__ import annotations

import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- 規則
# 每條規則：(代碼, 等級, 正規式, 說明)。等級 E 為錯誤，W 為警告。
# 出處欄位對應 Apple Style Guide 的條目，方便回查。

TRADEMARKS = [
    "iPhone", "iPad", "iPadOS", "iOS", "iMac", "macOS", "watchOS", "visionOS",
    "tvOS", "MacBook", "FaceTime", "Face ID", "Touch ID", "App Store",
    "Apple Watch", "Apple Pencil", "AirPods", "Dynamic Island", "Retina",
    "Apple Intelligence", "Photo Booth", "Control Center", "Stage Manager",
    "Apple Vision Pro", "AirDrop", "AirPlay", "CarPlay", "TrueDepth",
    "True Tone", "Xcode",
]

RULES: list[tuple[str, str, re.Pattern, str]] = []


def rule(code: str, level: str, pattern: str, message: str, flags: int = 0) -> None:
    RULES.append((code, level, re.compile(pattern, flags), message))


# ASG：Copyright and trademarks；各產品條目。商標要照官方大小寫。
for tm in TRADEMARKS:
    words = tm.split(" ")
    pat = r"(?<![A-Za-z])" + r"\s+".join(re.escape(w) for w in words) + r"(?![A-Za-z])"
    RULES.append((
        "ASG-TM-CASE", "E",
        re.compile(pat, re.IGNORECASE),
        f"商標大小寫須為「{tm}」",
    ))

# ASG：Wi-Fi 條目（Not wifi, wi-fi, or WiFi）。
rule("ASG-WIFI", "E", r"(?<![A-Za-z])(?:wifi|wi-fi|WiFi|WIFI|Wi-fi|wi-Fi)(?![A-Za-z])", "寫成「Wi-Fi」")

# ASG：Apple silicon 條目（小寫 silicon；說 Mac with Apple silicon，不說 Apple silicon Mac）。
rule("ASG-SILICON-CASE", "E", r"Apple Silicon", "寫成「Apple silicon」，silicon 小寫")
rule("ASG-SILICON-ORDER", "E", r"Apple silicon Mac", "寫成「Mac with Apple silicon」；中文寫「搭載 Apple 晶片的 Mac」")

# ASG：Copyright and trademarks（商標不用複數、不用所有格）；Mac、iPad 條目。
rule("ASG-TM-PLURAL", "E",
     r"(?<![A-Za-z])(?:iPhones|iPads|iMacs|Macs|MacBooks|Apple Watches|Apple Pencils)(?![A-Za-z])",
     "商標不用複數，改寫成「多部 iPhone」或「Mac computers」")
rule("ASG-TM-POSSESSIVE", "E",
     r"(?<![A-Za-z])(?:iPhone|iPad|iMac|Mac|MacBook(?: Air| Pro)?|Apple Watch|Apple Pencil|AirPods(?: Pro| Max)?)['’]s?(?![A-Za-z])",
     "商標不用所有格，改寫成「features of your Mac」或「iPhone 的」")

# ASG：Copyright and trademarks（內文與標題不加商標符號）。
rule("ASG-TM-SYMBOL", "E", r"[™®]", "內文與標題不加 ™ 或 ®")

# ASG：e.g.、i.e.、etc. 條目（避免拉丁縮寫）。
rule("ASG-LATIN", "E", r"(?<![A-Za-z])(?:e\.g\.|i\.e\.|etc\.)", "不用拉丁縮寫，改用 for example、that is、and so on，或中文「例如」「也就是」「等」")

# ASG：OS 版本命名（不加 version 或 v）。
rule("ASG-OS-VERSION", "E",
     r"(?:macOS|iOS|iPadOS|watchOS|visionOS|tvOS|OS X)\s+(?:v\s?\d|version\s+\d|Version\s+\d)",
     "OS 版本不加「version」或「v」，例如「macOS 26.2」")

# ASG：FaceTime 條目（不當動詞用）。
rule("ASG-FACETIME-VERB", "E", r"FaceTim(?:ed|ing|es)\b|\bto FaceTime\b", "FaceTime 不當動詞用")

# ASG：Control Center 條目（不加 the）。
rule("ASG-CC-ARTICLE", "E", r"\b[Tt]he Control Center\b", "Control Center 前不加 the")

# ASG：visionOS 條目（不加 the）。
rule("ASG-VISIONOS-ARTICLE", "E", r"\b[Tt]he visionOS\b", "visionOS 前不加 the")

# ASG：International style > Dates and times（日期不用會混淆的數字斜線格式）。
rule("ASG-DATE", "E", r"(?<!\d)\d{1,2}/\d{1,2}/\d{2,4}(?!\d)",
     "日期寫成「2025-12-12」或「2025 年 12 月 12 日」，不用 12/12/2025")

# ASG：iPhone、iPad、Mac、Apple Watch、Apple Pencil 條目（一般指稱不加 the；特指可加）。
rule("ASG-ARTICLE", "W",
     r"\b[Tt]he (?:iPhone|iPad|Mac|Apple Watch|Apple Pencil|AirPods)(?![A-Za-z])",
     "一般指稱不加 the；若是特指某一台，可保留")

# ASG：phone 條目（不把 iPhone 簡稱為 phone）。
rule("ASG-PHONE", "W", r"\b(?:your|the) phone\b", "不把 iPhone 簡稱為 phone")

# Signature 在地化慣例（參照 Apple 台灣網站）：中英文之間留半形空格。
rule("SIG-CJK-SPACE", "W",
     r"[一-鿿][A-Za-z0-9]|[A-Za-z0-9][一-鿿]",
     "中文與英文、數字之間留一個半形空格")

# ---------------------------------------------------------------- 掃描

SKIP_LINE = re.compile(r"^\s*\[\^[^\]]+\]:")          # 腳注定義：原件標題照抄
IGNORE = "<!-- asg-ignore -->"
STRIP = [
    re.compile(r"`[^`]*`"),                              # 行內程式碼
    re.compile(r"https?://\S+"),                         # 網址
    re.compile(r"\]\([^)]*\)"),                          # Markdown 連結目標
    re.compile(r"\[\^[^\]]+\]"),                         # 腳注標記
]


def html_text(src: str) -> str:
    src = re.sub(r"<(script|style|helmet)\b.*?</\1>", "\n", src, flags=re.S | re.I)
    src = re.sub(r"<[^>]+>", "\n", src)
    return html.unescape(src)


def scan(path: pathlib.Path) -> list[tuple[str, int, str, str, str]]:
    raw = path.read_text(encoding="utf-8")
    text = html_text(raw) if path.suffix in {".html", ".htm"} else raw
    out = []
    in_code = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or IGNORE in line or SKIP_LINE.match(line):
            continue
        clean = line
        for p in STRIP:
            clean = p.sub(" ", clean)
        for code, level, pat, msg in RULES:
            for m in pat.finditer(clean):
                hit = m.group(0)
                if code == "ASG-TM-CASE":
                    want = msg.split("「")[1].rstrip("」")
                    if re.sub(r"\s+", " ", hit) == want:
                        continue
                out.append((level, n, code, hit, msg))
    return out


def targets(args: list[str]) -> list[pathlib.Path]:
    if args:
        return [pathlib.Path(a) for a in args]
    files = sorted((ROOT / "entries").rglob("*.md"))
    readme = ROOT / "README.md"
    if readme.exists():
        files.insert(0, readme)
    return files


def main(argv: list[str]) -> int:
    strict = "--strict" in argv
    files = targets([a for a in argv if not a.startswith("--")])
    errors = warnings = 0
    for f in files:
        for level, n, code, hit, msg in scan(f):
            rel = f.relative_to(ROOT) if f.is_absolute() and ROOT in f.parents else f
            tag = "錯誤" if level == "E" else "警告"
            print(f"{rel}:{n}: {tag} {code}「{hit.strip()}」：{msg}")
            if level == "E":
                errors += 1
            else:
                warnings += 1
    print(f"\n檢查 {len(files)} 個檔案：{errors} 個錯誤，{warnings} 個警告。")
    if errors or (strict and warnings):
        print("未通過 Apple Style Guide 門禁。")
        return 1
    print("通過 Apple Style Guide 門禁。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
