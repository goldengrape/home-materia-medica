#!/usr/bin/env python3
"""
将按网格生成的无文字彩铅合图切割为单日小品图，自动裁除多余纸白边缘并输出到 calendar/assets/。

用法示例：
  python3 calendar/scripts/slice_sheets.py sheet1.png --rows 2 --cols 4 --dates 2027-01-02,2027-01-03,...
"""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image


def auto_trim_paper(im: Image.Image, pad_ratio: float = 0.08, threshold: int = 18) -> Image.Image:
    """按四角平均纸色作为背景，自动裁掉多余纯白/宣纸留白，并保留呼吸边距。"""
    arr = np.asarray(im.convert("RGB"), dtype=np.int16)
    h, w, _ = arr.shape
    # Sample corners (robust against minor paper texture)
    corners = np.concatenate([
        arr[:8, :8].reshape(-1, 3),
        arr[:8, -8:].reshape(-1, 3),
        arr[-8:, :8].reshape(-1, 3),
        arr[-8:, -8:].reshape(-1, 3),
    ], axis=0)
    bg = np.median(corners, axis=0)
    dist = np.abs(arr - bg).max(axis=2)
    mask = dist > threshold
    ys, xs = np.where(mask)
    if len(xs) < 20 or len(ys) < 20:
        return im
    x0, x1 = int(xs.min()), int(xs.max())
    y0, y1 = int(ys.min()), int(ys.max())
    bw, bh = x1 - x0 + 1, y1 - y0 + 1
    pad = int(max(bw, bh) * pad_ratio)
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(w, x1 + pad)
    y1 = min(h, y1 + pad)
    return im.crop((x0, y0, x1, y1))


def slice_sheet(sheet_path: Path, rows: int, cols: int, dates: list[str], out_dir: Path, margin_pct: float = 0.02):
    out_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(sheet_path) as sheet:
        sheet = sheet.convert("RGB")
        W, H = sheet.size
        cw, ch = W / cols, H / rows
        idx = 0
        for r in range(rows):
            for c in range(cols):
                if idx >= len(dates):
                    return
                mx, my = cw * margin_pct, ch * margin_pct
                box = (int(c * cw + mx), int(r * ch + my), int((c + 1) * cw - mx), int((r + 1) * ch - my))
                cell = sheet.crop(box)
                trimmed = auto_trim_paper(cell)
                trimmed.thumbnail((840, 840))
                out_path = out_dir / f"{dates[idx]}.jpg"
                trimmed.save(out_path, "JPEG", quality=88, optimize=True)
                print(f"Saved {out_path} ({trimmed.size[0]}x{trimmed.size[1]})")
                idx += 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("sheet", type=Path)
    p.add_argument("--rows", type=int, required=True)
    p.add_argument("--cols", type=int, required=True)
    p.add_argument("--dates", type=str, required=True, help="逗号分隔的 YYYY-MM-DD 列表，按从左到右、从上到下顺序")
    p.add_argument("--out-dir", type=Path, default=Path("calendar/assets"))
    p.add_argument("--margin-pct", type=float, default=0.02)
    args = p.parse_args()
    dates = [d.strip() for d in args.dates.split(",") if d.strip()]
    slice_sheet(args.sheet, args.rows, args.cols, dates, args.out_dir, args.margin_pct)


if __name__ == "__main__":
    main()
