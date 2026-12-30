#!/usr/bin/env python3
"""라이브 루트 허브 스크린샷 (데스크톱·모바일) — evidence/ 에 저장."""
import os, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "evidence")
ts = time.strftime("%Y%m%d-%H%M%S")
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h in [("desktop", 1280, 900), ("mobile", 390, 844)]:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("requestfailed", lambda r: errs.append("FAILED " + r.url))
        resp = pg.goto("https://nz68z7p8pm-droid.github.io/", wait_until="networkidle", timeout=60000)
        print(name, "status", resp.status, "title", pg.title(), "errors", errs)
        out = os.path.join(OUT, f"live-{name}-{ts}.png")
        pg.screenshot(path=out, full_page=True)
        print("saved", out)
        pg.close()
    b.close()
