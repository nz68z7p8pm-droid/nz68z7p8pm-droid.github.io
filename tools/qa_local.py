#!/usr/bin/env python3
"""로컬 QA — 반응형(1280/768/390) 레이아웃 넘침·이미지 로드·링크 대상 점검 + 스크린샷."""
import json
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "evidence")
os.makedirs(OUT, exist_ok=True)
url = "file://" + os.path.join(ROOT, "index.html")

CHECK_JS = """
() => {
  const r = (el) => { const b = el.getBoundingClientRect(); return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height)}; };
  const doc = document.documentElement;
  const cards = [...document.querySelectorAll('.card')].map(c => {
    const cb = c.getBoundingClientRect();
    const m = c.querySelector('.card-media'); const img = c.querySelector('.card-media img');
    const mb = m.getBoundingClientRect(); const ib = img.getBoundingClientRect();
    return {
      id: c.id, card: r(c), media: r(m), img: r(img),
      imgLoaded: img.complete && img.naturalWidth > 0,
      mediaInsideCard: mb.left >= cb.left - 1 && mb.right <= cb.right + 1 && mb.top >= cb.top - 1 && mb.bottom <= cb.bottom + 1,
      imgCoversMedia: Math.abs(ib.width - mb.width) < 1.5 && Math.abs(ib.height - mb.height) < 1.5,
    };
  });
  const links = [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'));
  return {
    viewport: window.innerWidth,
    scrollWidth: doc.scrollWidth,
    hScroll: doc.scrollWidth > window.innerWidth + 1,
    title: document.title,
    h1: document.querySelector('h1').innerText.replace(/\\n/g, ' / '),
    cards, links,
  };
}
"""

with sync_playwright() as p:
    b = p.chromium.launch()
    report = {}
    for name, w, h in [("desktop", 1280, 900), ("tablet", 768, 1024), ("mobile", 390, 844)]:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        pg.goto(url, wait_until="load")
        pg.wait_for_timeout(400)
        data = pg.evaluate(CHECK_JS)
        data["errors"] = errors
        report[name] = data
        pg.screenshot(path=os.path.join(OUT, f"local-{name}.png"), full_page=True)
        pg.close()
    b.close()

print(json.dumps(report, ensure_ascii=False, indent=1))
