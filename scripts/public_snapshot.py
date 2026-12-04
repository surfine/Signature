#!/usr/bin/env python3
"""建立公開倉庫的精選快照。

工作倉庫是 surfine/Signature-private。公開的 surfine/Signature 只收下面
INCLUDE 列出的檔案：條目、建置腳本、投稿端點與專利重繪圖。原件全文
（sources/）、研究筆記、交接文件、日誌、Cloudflare 快取與建置產物一律不收。

這是白名單：沒列在 INCLUDE 的東西永遠不會進快照。新增的檔案若落在白名單
範圍內，會列出來並停下，要加 --accept-new 才放行。公開之後無法收回，所以寧可
多停一次。

用法：
  python3 scripts/public_snapshot.py <目標資料夾> [--accept-new]
目標資料夾若是 git 倉庫，只動工作樹，不 commit。
"""
from __future__ import annotations

import fnmatch
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

INCLUDE = [
    "README.md",
    "CONTRIBUTING.md",
    "entries/*.md",
    "functions/**/*.js",
    "db/schema.sql",
    "design/patents/manifest.json",
    "design/patents/*/fig-*.svg",
    "scripts/asg_gate.py",
    "scripts/check_names.py",
    "scripts/build_site.py",
    "scripts/seo.py",
    "scripts/prerender.py",
    "scripts/redraw_patent.py",
    "scripts/public_snapshot.py",
]

# 就算落在白名單裡，也不能公開的內容
FORBIDDEN = [
    (re.compile(r"/Users/[A-Za-z]"), "本機家目錄路徑"),
    (re.compile(r"[A-Za-z0-9._%+-]+@gmail\.com"), "電子郵件"),
    (re.compile(r"(?i)(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{8,}"), "疑似金鑰"),
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"), "資源 ID"),
]

GITIGNORE = ".DS_Store\n__pycache__/\nsite/\n.wrangler/\n"

PREVIOUS = ROOT / "design" / "public-snapshot.txt"


def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return out.splitlines()


def selected(files: list[str]) -> list[str]:
    def ok(path: str) -> bool:
        for pat in INCLUDE:
            if "**" in pat:
                base, tail = pat.split("**/", 1)
                if path.startswith(base) and fnmatch.fnmatch(path.rsplit("/", 1)[-1], tail):
                    return True
            elif fnmatch.fnmatch(path, pat) and path.count("/") == pat.count("/"):
                return True
        return False

    return sorted(p for p in files if ok(p))


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    target = pathlib.Path(args[0]).expanduser().resolve()
    if target == ROOT or ROOT in target.parents:
        print("目標資料夾不能在工作倉庫裡面。")
        return 2

    files = selected(tracked())
    problems = []
    for rel in files:
        text = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            bare = re.sub(r"https?://\S+", "", line)  # 網址裡的 UUID 是公開頁面的一部分
            for pat, why in FORBIDDEN:
                if pat.search(bare if why == "資源 ID" else line):
                    problems.append(f"{rel}:{n}：{why}")
    if problems:
        print("快照裡有不能公開的內容：")
        print("\n".join(problems))
        return 1

    before = set(PREVIOUS.read_text().splitlines()) if PREVIOUS.exists() else set()
    new = [p for p in files if p not in before]
    if before and new and "--accept-new" not in sys.argv:
        print("這些檔案第一次進入快照，確認可以公開後加 --accept-new：")
        print("\n".join(new))
        return 1

    target.mkdir(parents=True, exist_ok=True)
    for old in target.iterdir():
        if old.name == ".git":
            continue
        old.unlink() if old.is_file() else shutil.rmtree(old)
    for rel in files:
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dst)
    (target / ".gitignore").write_text(GITIGNORE)
    PREVIOUS.write_text("\n".join(files) + "\n")
    print(f"快照：{len(files)} 個檔案，寫到 {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
