#!/usr/bin/env python3
"""將無版權聲明的 USPTO 專利圖重繪為乾淨的向量 SVG。

流程：
1. 用 pdfimages 抽出各頁圖檔（從第 2 頁起，跳過封面；或指定頁碼）。
2. 自動裁掉頁首「U.S. Patent ...」與頁尾「FIG.X」標籤，只留主圖區。
3. 以 vtracer（binary 模式）轉成透明背景、深色線條的向量 SVG。
4. 寫入 <title> 與來源註記（依 <專利號> 圖 <N> 重繪）。

用法：
    # 依 design/patents/manifest.json 重繪（頁碼與圖號都記在那裡）
    uv run --with vtracer --with pillow python scripts/redraw_patent.py --manifest [--only US7469381]

    # 單獨重繪一段連續頁面
    uv run --with vtracer --with pillow python scripts/redraw_patent.py \
        sources/pudong/USD656240.pdf USD656,240 design/patents/USD656240 --start-page 2

注意：發明專利的圖頁不一定從第 2 頁開始（引證文獻常延續好幾頁），
所以預設改用 manifest，逐頁指定、逐頁寫明真正的圖號。
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile

from PIL import Image
import vtracer


def crop_drawing(img: Image.Image) -> Image.Image:
    """裁去 USPTO 頁首與頁尾 FIG.X 標籤，保留主圖並加小邊距。"""
    gray = img.convert("L")
    w, h = gray.size
    # 頁首固定在最上方 ~10%
    top_cut = int(h * 0.10)
    # 逐列計算黑色像素數量（< 128）
    px = gray.load()
    row_counts = []
    for y in range(top_cut, h):
        cnt = 0
        for x in range(0, w, 2):
            if px[x, y] < 128:
                cnt += 1
        row_counts.append((y, cnt))

    # 從底部往上找最後一段非空白帶（通常是 FIG.X），若其上方有 >= 45px 空白帶則裁掉
    bottom_cut = h
    in_band = False
    band_top = h
    for y, cnt in reversed(row_counts):
        if cnt > 0 and not in_band:
            in_band = True
        elif cnt == 0 and in_band:
            band_top = y
            # 檢查上方是否有明顯空白帶
            gap = 0
            for yy, cc in reversed(row_counts):
                if yy <= band_top:
                    if cc == 0:
                        gap += 1
                    else:
                        break
            if gap >= 40 and band_top > int(h * 0.72):
                bottom_cut = band_top
            break

    sub = gray.crop((0, top_cut, w, bottom_cut))
    # 找非白像素外接框
    inv = sub.point(lambda p: 255 if p < 128 else 0)
    bbox = inv.getbbox()
    if not bbox:
        return sub
    pad = 24
    x0 = max(0, bbox[0] - pad)
    y0 = max(0, bbox[1] - pad)
    x1 = min(sub.width, bbox[2] + pad)
    y1 = min(sub.height, bbox[3] + pad)
    return sub.crop((x0, y0, x1, y1)).convert("RGB")


def trace_to_svg(png_path: pathlib.Path, svg_path: pathlib.Path, title: str, w: int, h: int) -> None:
    cfg = vtracer.Config.bw()
    cfg.filter_speckle = 0
    cfg.path_precision = 2
    cfg.convert_file(str(png_path), str(svg_path))
    txt = svg_path.read_text(encoding="utf-8")
    # 移除白色背景矩形（若有）並確保 viewBox 存在
    txt = re.sub(r'<path[^>]*fill="#FEFEFE"[^>]*/>\s*', "", txt, flags=re.I)
    txt = re.sub(r'<path[^>]*fill="#FFFFFF"[^>]*/>\s*', "", txt, flags=re.I)
    # 統一為純黑線條
    txt = re.sub(r'fill="#[0-9A-Fa-f]{6}"', 'fill="#111111"', txt)
    # 補上 viewBox 與 <title>/<desc>
    if "viewBox=" not in txt:
        txt = re.sub(r"<svg([^>]*)>", rf'<svg\1 viewBox="0 0 {w} {h}">', txt, count=1)
    meta = f"\n  <title>{title}</title>\n  <desc>{title}</desc>"
    txt = re.sub(r"(<svg[^>]*>)", r"\1" + meta, txt, count=1)
    svg_path.write_text(txt, encoding="utf-8")


ROOT = pathlib.Path(__file__).resolve().parent.parent
def patent_label(folder: str) -> str:
    """US7469381 → US 7,469,381；USD453082 → US D453,082。"""
    m = re.fullmatch(r"US(D?)(\d+)", folder)
    return f"US {m.group(1)}{int(m.group(2)):,}"


def redraw_page(pdf: pathlib.Path, page: int, svg_out: pathlib.Path, title: str, tmp_dir: pathlib.Path, turn: int = 0) -> None:
    prefix = tmp_dir / f"p{page}"
    subprocess.run(["pdfimages", "-png", "-f", str(page), "-l", str(page), str(pdf), str(prefix)], check=True)
    imgs = sorted(tmp_dir.glob(f"p{page}-*.png"))
    if not imgs:
        raise SystemExit(f"{pdf} 第 {page} 頁沒有影像")
    cropped = crop_drawing(Image.open(imgs[0]))
    if turn:  # 橫式圖頁：順時針轉 turn 度，讓圖正著面向讀者
        cropped = cropped.rotate(-turn, expand=True, fillcolor="white")
    cropped_png = tmp_dir / f"crop-{page}.png"
    cropped.save(cropped_png)
    trace_to_svg(cropped_png, svg_out, title, cropped.width, cropped.height)
    print(f"OK {svg_out.relative_to(ROOT)}  第 {page} 頁  轉 {turn} 度  {title}")


def run_manifest(only: str | None) -> int:
    manifest = json.loads((ROOT / "design" / "patents" / "manifest.json").read_text(encoding="utf-8"))
    for folder, picks in manifest.items():
        if folder.startswith("_") or (only and folder != only):
            continue
        pdfs = list((ROOT / "sources").rglob(f"{folder}.pdf"))
        if not pdfs:
            print(f"找不到 {folder}.pdf", file=sys.stderr)
            return 1
        out_dir = ROOT / "design" / "patents" / folder
        out_dir.mkdir(parents=True, exist_ok=True)
        for old in out_dir.glob("fig-*.svg"):
            old.unlink()
        with tempfile.TemporaryDirectory() as tmp:
            for idx, pick in enumerate(picks, 1):
                page, figs = pick[0], pick[1]
                turn = pick[2] if len(pick) > 2 else 0
                title = f"依 {patent_label(folder)} 圖 {figs} 重繪"
                redraw_page(pdfs[0], page, out_dir / f"fig-{idx}.svg", title, pathlib.Path(tmp), turn)
    return 0


def main() -> int:
    if "--manifest" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
        return run_manifest(only)
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", type=pathlib.Path)
    ap.add_argument("patent_id", help="例如 USD656,240")
    ap.add_argument("out_dir", type=pathlib.Path)
    ap.add_argument("--start-page", type=int, default=2)
    ap.add_argument("--end-page", type=int, default=0)
    args = ap.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        cmd = ["pdfimages", "-png", "-f", str(args.start_page)]
        if args.end_page > 0:
            cmd.extend(["-l", str(args.end_page)])
        cmd.extend([str(args.pdf), str(tmp_dir / "page")])
        subprocess.run(cmd, check=True)
        pages = sorted(tmp_dir.glob("page-*.png"))
        if not pages:
            print("找不到任何頁面影像", file=sys.stderr)
            return 1
        for idx, p in enumerate(pages, 1):
            cropped = crop_drawing(Image.open(p))
            cropped_png = tmp_dir / f"crop-{idx}.png"
            cropped.save(cropped_png)
            svg_out = args.out_dir / f"fig-{idx}.svg"
            title = f"依 {args.patent_id} 原件第 {args.start_page + idx - 1} 頁重繪"
            trace_to_svg(cropped_png, svg_out, title, cropped.width, cropped.height)
            print(f"OK fig-{idx}.svg ({cropped.width}x{cropped.height}, {svg_out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
