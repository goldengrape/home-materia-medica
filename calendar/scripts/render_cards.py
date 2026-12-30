#!/usr/bin/env python3
"""
将《居家本草》每日日历页面批量渲染为高清静态单图（适合朋友圈/小红书分享）。

通过 Headless Chromium (Selenium CDP) 以 file:// + --allow-file-access-from-files 渲染
calendar/index.html?date=YYYY-MM-DD&export=1，保留完整的宣纸底色、SVG 月相、
mix-blend-mode: multiply 纸纹融合与思源宋体排版，输出宽度精确为 1080px (432px * 2.5x DPR)。

用法示例：
  python3 calendar/scripts/render_cards.py --month 2027-01
  python3 calendar/scripts/render_cards.py --month 2027-01 --dates 2027-01-01,2027-01-15
  python3 calendar/scripts/render_cards.py --month 2027-01 --format jpg --quality 92
"""
import argparse
import base64
import json
import time
from pathlib import Path

from PIL import Image
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait


def make_driver(width: int = 432, scale: float = 2.5) -> webdriver.Chrome:
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu-sandbox")
    opts.add_argument("--allow-file-access-from-files")
    opts.add_argument("--no-proxy-server")
    opts.add_argument("--hide-scrollbars")
    opts.add_argument(f"--window-size={width},1400")
    opts.add_argument(f"--force-device-scale-factor={scale}")
    driver = webdriver.Chrome(options=opts)
    driver.execute_cdp_cmd("Network.enable", {})
    driver.execute_cdp_cmd(
        "Network.setBlockedURLs",
        {"urls": ["*fonts.googleapis.com*", "*fonts.gstatic.com*"]},
    )
    return driver


def wait_for_card_ready(driver: webdriver.Chrome, target_date: str, timeout: float = 15.0):
    def _ready(d):
        return bool(
            d.execute_script(
                """
                const dayReady = document.body.getAttribute('data-day-ready');
                const imgState = document.body.getAttribute('data-img-loaded');
                return dayReady === arguments[0] && (imgState === 'true' || imgState === 'fallback');
                """,
                target_date,
            )
        )

    WebDriverWait(driver, timeout).until(_ready)
    time.sleep(0.18)


def capture_element_png(driver: webdriver.Chrome, css_selector: str, scale: float) -> bytes:
    rect = driver.execute_script(
        """
        const el = document.querySelector(arguments[0]);
        const r = el.getBoundingClientRect();
        return {
            x: Math.floor(r.left),
            y: Math.floor(r.top),
            width: Math.ceil(r.width),
            height: Math.ceil(r.height)
        };
        """,
        css_selector,
    )
    total_h = max(rect["height"] + 20, 600)
    driver.execute_cdp_cmd(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": rect["width"],
            "height": total_h,
            "deviceScaleFactor": scale,
            "mobile": False,
        },
    )
    time.sleep(0.08)
    result = driver.execute_cdp_cmd(
        "Page.captureScreenshot",
        {
            "format": "png",
            "fromSurface": True,
            "clip": {
                "x": rect["x"],
                "y": rect["y"],
                "width": rect["width"],
                "height": rect["height"],
                "scale": 1,
            },
        },
    )
    return base64.b64decode(result["data"])


def render_month(
    calendar_dir: Path,
    month: str,
    out_dir: Path,
    only_dates: list[str] | None,
    fmt: str,
    quality: int,
    logical_width: int,
    scale: float,
):
    data_path = calendar_dir / "data" / f"{month}.json"
    if not data_path.exists():
        raise FileNotFoundError(f"Data file not found: {data_path}")
    index_path = (calendar_dir / "index.html").resolve()
    data = json.loads(data_path.read_text(encoding="utf-8"))
    days = data.get("days", [])
    dates = [d["date"] for d in days]
    if only_dates:
        wanted = set(only_dates)
        dates = [d for d in dates if d in wanted]
    if not dates:
        raise ValueError("No matching dates to render.")

    out_dir.mkdir(parents=True, exist_ok=True)
    driver = make_driver(width=logical_width, scale=scale)
    try:
        for i, date_str in enumerate(dates, 1):
            driver.execute_cdp_cmd(
                "Emulation.setDeviceMetricsOverride",
                {
                    "width": logical_width,
                    "height": 1400,
                    "deviceScaleFactor": scale,
                    "mobile": False,
                },
            )
            url = f"file://{index_path}?date={date_str}&export=1"
            driver.get(url)
            wait_for_card_ready(driver, date_str)
            png_bytes = capture_element_png(driver, "main.sheet-wrap", scale=scale)
            if fmt == "png":
                out_path = out_dir / f"{date_str}.png"
                out_path.write_bytes(png_bytes)
            else:
                tmp_path = out_dir / f".{date_str}.tmp.png"
                tmp_path.write_bytes(png_bytes)
                out_path = out_dir / f"{date_str}.jpg"
                with Image.open(tmp_path) as im:
                    im.convert("RGB").save(out_path, "JPEG", quality=quality, optimize=True)
                tmp_path.unlink(missing_ok=True)
            with Image.open(out_path) as im:
                w, h = im.size
            size_kb = out_path.stat().st_size / 1024.0
            print(f"[{i:02d}/{len(dates):02d}] Saved {out_path} ({w}x{h}, {size_kb:.1f} KB)")
    finally:
        driver.quit()


def main():
    parser = argparse.ArgumentParser(description="Render daily calendar share cards.")
    parser.add_argument("--month", default="2027-01", help="Target month YYYY-MM")
    parser.add_argument("--dates", default="", help="Optional comma-separated dates to render")
    parser.add_argument("--calendar-dir", default="calendar", help="Path to calendar directory")
    parser.add_argument("--out-dir", default="calendar/cards", help="Output directory")
    parser.add_argument("--format", choices=["png", "jpg"], default="png", help="Output image format")
    parser.add_argument("--quality", type=int, default=92, help="JPEG quality (if --format jpg)")
    parser.add_argument("--width", type=int, default=432, help="Logical CSS width (432 * 2.5 = 1080px)")
    parser.add_argument("--scale", type=float, default=2.5, help="Device pixel ratio")
    args = parser.parse_args()

    only_dates = [d.strip() for d in args.dates.split(",") if d.strip()] or None
    render_month(
        calendar_dir=Path(args.calendar_dir),
        month=args.month,
        out_dir=Path(args.out_dir),
        only_dates=only_dates,
        fmt=args.format,
        quality=args.quality,
        logical_width=args.width,
        scale=args.scale,
    )


if __name__ == "__main__":
    main()
