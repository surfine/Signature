#!/usr/bin/env python3
"""Signature 的名字查核。

README 的兩條查核規則：
1. 「記錄」裡的每個人名，都要能在它引用的原件裡逐字找到。
2. 「說法」的每一條，都要有講者和日期。

人名從哪裡來：記錄行裡的角色欄位，例如「發明人：A、B、C」。
角色清單見 ROLES；新角色（例如「設計者」）先加進清單，查核才會涵蓋。
角色欄位之外、看起來像英文人名的詞（兩到四個大寫開頭的字），
若不在原件裡也不在 TERMS，列為警告，提醒補上角色或加進 TERMS。

原件放哪裡：sources/<條目編號>/<腳注標記>.txt，例如 entries/001-edge-light.md
的 [^4] 對應 sources/001/4.txt。檔案是原件的逐字文字；以 # 開頭的行是存檔說明
（出處、取得日期、轉錄方法），不參與比對。比對時把連續空白視為一個空格。

用法：
    python3 scripts/check_names.py               # 檢查 entries/ 全部條目
    python3 scripts/check_names.py entries/001-edge-light.md
    python3 scripts/check_names.py --strict      # 警告也算失敗

有任何錯誤就以非零碼結束。
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"

# 記錄裡帶人名的角色欄位。值以「、」分隔，遇到句號、分號或腳注為止。
ROLES = ["發明人", "設計者", "設計師", "作者", "工程師", "署名", "講者", "負責人"]
ROLE_RE = re.compile(r"(?:" + "|".join(ROLES) + r")：([^。；;\[\n]+)")

# 不是人名的英文專有名詞：產品、功能、組織。偵測疑似人名時略過。
TERMS = {
    "Apple", "Apple Inc", "Apple Newsroom", "Photo Booth", "Edge Light",
    "Retina Flash", "Retina", "Mac", "iMac", "iPhone", "iPhone Duo",
    "Liquid Glass", "New York", "Control Center", "Home Screen",
    "MacRumors", "AppleInsider", "Google Patents", "PatentsView",
    "Touch Bar", "Apple Card", "Daily Cash", "Apple Pencil",
    "Apple Watch", "Digital Crown", "Pro Retina", "Force Touch",
    "Taptic Engine", "Mac Pro", "Notification Center", "Do Not Disturb",
    "Sound Recognition", "Pro Max", "Dynamic Island",
    "Apple Michigan Avenue", "Apple Park", "Apple Computer",
    "Apple Pay", "Apple Pay Cash", "Pro Display", "Pro Stand", "Apple Watch Series",
    "Braided Solo Loop",
}
NAME_LIKE = re.compile(r"\b[A-Z][a-z]+(?:[- ](?:[A-Z]\.|[A-Z][a-z]+)){1,3}\b")
TITLE = re.compile(r"〈[^〉]*〉")
FOOTNOTE_REF = re.compile(r"\[\^([^\]]+)\](?!:)")
DATE = r"\d{4}(?:-\d{2}(?:-\d{2})?)?"
CLAIM_RE = re.compile(r"^-\s+(?P<who>[^，,]+?)\s*[，,]\s*(?P<date>" + DATE + r")\s*[：:]\s*\S")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def sections(lines: list[str]) -> dict[str, list[tuple[int, str]]]:
    out: dict[str, list[tuple[int, str]]] = {}
    cur = None
    for n, line in enumerate(lines, 1):
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            out[cur].append((n, line))
    return out


def bullets(block: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """把縮排續行併進上一個項目，回傳 (起始行號, 整段文字)。"""
    items: list[tuple[int, str]] = []
    for n, line in block:
        if line.startswith("- "):
            items.append((n, line))
        elif items and line.startswith((" ", "\t")) and line.strip():
            items[-1] = (items[-1][0], items[-1][1] + " " + line.strip())
    return items


def load_source(entry_no: str, label: str) -> str | None:
    path = SOURCES / entry_no / f"{label}.txt"
    if not path.exists():
        return None
    body = [l for l in path.read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    return norm("\n".join(body))


def check(path: pathlib.Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    m = re.match(r"(\d+)-", path.name)
    if not m:
        return [f"{path.name}: 檔名要以編號開頭，例如 001-edge-light.md"], []
    entry_no = m.group(1)
    rel = path.relative_to(ROOT) if ROOT in path.resolve().parents else path
    secs = sections(path.read_text(encoding="utf-8").splitlines())

    # 卡片（四位數編號）是精簡版，只要「記錄」；展品兩節都要
    required = ("記錄",) if len(entry_no) >= 4 else ("記錄", "說法")
    for sec in required:
        if sec not in secs:
            errors.append(f"{rel}: 缺少「## {sec}」段落")

    # 規則 1：記錄裡的人名要在引用的原件裡逐字出現。
    for n, text in bullets(secs.get("記錄", [])):
        refs = FOOTNOTE_REF.findall(text)
        names = [norm(x) for field in ROLE_RE.findall(text) for x in field.split("、") if norm(x)]
        body = TITLE.sub(" ", FOOTNOTE_REF.sub(" ", text))
        candidates = [c for c in NAME_LIKE.findall(body)
                      if c not in TERMS and not any(c in nm for nm in names)]
        if not names and not candidates:
            continue
        if not refs:
            errors.append(f"{rel}:{n}: 記錄有人名卻沒有引用原件：{'、'.join(names or candidates)}")
            continue
        texts, missing = [], []
        for r in refs:
            src = load_source(entry_no, r)
            if src is None:
                missing.append(f"sources/{entry_no}/{r}.txt")
            else:
                texts.append(src)
        if missing and names:
            errors.append(f"{rel}:{n}: 原件未存檔，無法查核人名：{'、'.join(missing)}")
            continue
        for nm in names:
            if not any(nm in t for t in texts):
                errors.append(f"{rel}:{n}: 「{nm}」不在引用的原件裡（[^{']、[^'.join(refs)}]）")
        for c in candidates:
            if not any(c in t for t in texts):
                warnings.append(f"{rel}:{n}: 「{c}」像人名但沒有角色欄位，也不在原件裡；"
                                f"若是人名請寫成「角色：{c}」，若不是請加進 TERMS")

    # 規則 2：每條說法都要有講者和日期。
    for n, text in bullets(secs.get("說法", [])):
        cm = CLAIM_RE.match(text)
        if not cm:
            errors.append(f"{rel}:{n}: 說法要寫成「- 講者，YYYY-MM-DD：內容」")
            continue
        if cm.group("who").strip() != "Signature" and not FOOTNOTE_REF.search(text):
            warnings.append(f"{rel}:{n}: 說法沒有連到原件腳注")

    return errors, warnings


def main(argv: list[str]) -> int:
    strict = "--strict" in argv
    args = [a for a in argv if not a.startswith("--")]
    files = [pathlib.Path(a).resolve() for a in args] or sorted((ROOT / "entries").glob("*.md"))
    errors = warnings = 0
    for f in files:
        e, w = check(f)
        for line in e:
            print(f"錯誤 {line}")
        for line in w:
            print(f"警告 {line}")
        errors += len(e)
        warnings += len(w)
    print(f"\n檢查 {len(files)} 個條目：{errors} 個錯誤，{warnings} 個警告。")
    if errors or (strict and warnings):
        print("未通過名字查核。")
        return 1
    print("通過名字查核。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
