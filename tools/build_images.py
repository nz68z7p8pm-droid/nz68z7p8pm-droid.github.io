#!/usr/bin/env python3
"""짙음 허브 — 대표 이미지(og-cover.png) · 애플 터치 아이콘 · 카드 썸네일 생성.

사용:
    python3 tools/build_images.py            # work/github-root-hub 에서 실행

의존: Pillow, 한글 폰트(Noto Serif/Sans CJK KR).
원본 그림:
    - 짙음 아카이브 대표 이미지  : /workspace/ziteum-archive/og-cover.png
    - 2027 떡국 미리보기          : _ref/mong-O-newyear-tteokguk/preview.png
    - 연말 케이크 미리보기        : _ref/mong-O-years-end_cake/preview.png
  (원본이 없고 assets/ 에 결과물이 이미 있으면 카드 썸네일은 건너뛴다.)
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
REF = os.path.join(ROOT, "_ref")

SERIF_CANDIDATES = [
    "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf",
    "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf",
    "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
]
SANS_CANDIDATES = [
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]

CREAM = (246, 241, 231)
CREAM2 = (239, 231, 216)
INK = (34, 27, 21)
INK2 = (77, 67, 57)
GOLD = (154, 106, 46)
GOLD_DEEP = (109, 69, 22)
GOLD_LINE = (201, 164, 107)
LINE = (211, 195, 168)
WATERMARK = (241, 233, 216)


def first_existing(paths):
    for p in paths:
        if os.path.exists(p):
            return p
    return None


def draw_hub_mark(draw, font, cx, cy, r, size, ring_width=4):
    """골드 링 + ㅈ 글리프."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=ring_width)
    draw.text((cx, cy - 2), "ㅈ", font=font(size), fill=GOLD_DEEP, anchor="mm")


def build_og(serif, sans):
    from PIL import Image, ImageDraw

    W, H = 1200, 630
    image = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(image, "RGBA")

    # 아래쪽 웜 그라데이션 띠
    for y in range(380, H):
        t = (y - 380) / (H - 380)
        c = tuple(int(CREAM[i] + (CREAM2[i] - CREAM[i]) * t) for i in range(3))
        draw.line([(0, y), (W, y)], fill=c)

    # 큰 흐린 ㅈ 워터마크 (오른쪽, 안쪽 테두리 안에 들어오게)
    draw.text((1030, 400), "ㅈ", font=serif(300), fill=WATERMARK, anchor="mm")

    # 안쪽 테두리
    draw.rounded_rectangle([34, 34, W - 34, H - 34], radius=22, outline=GOLD_LINE, width=2)

    # 골드 링 + ㅈ 마크
    draw_hub_mark(draw, serif, 118, 112, 34, 42, 4)

    # 아이브로우 (왼쪽) · 주소 (오른쪽)
    draw.text((176, 94), "글과 꾸미기, 한곳에", font=sans(30), fill=GOLD, anchor="la", stroke_width=1, stroke_fill=GOLD)
    draw.text((176, 136), "짙음 · 글내음 · 몽오×또잉", font=sans(24), fill=INK2, anchor="la")
    draw.text((W - 90, 106), "nz68z7p8pm-droid.github.io", font=sans(24), fill=GOLD, anchor="ra")

    # 타이틀 + 부제 (타이틀 실제 글자 하단을 재서 부제를 그 아래에 붙인다)
    title_font = serif(88)
    title_y = 230
    draw.text((92, title_y), "짙음 허브", font=title_font, fill=INK, anchor="la", stroke_width=1, stroke_fill=INK)
    tb = draw.textbbox((92, title_y), "짙음 허브", font=title_font, anchor="la")
    sub_y = tb[3] + 26
    draw.text((94, sub_y), "블로그 글 아카이브와 몽오×또잉 꾸미기 미니앱", font=sans(30), fill=INK2, anchor="la")

    # 구분선 (부제 아래 고정선)
    draw.line([(94, 432), (W - 94, 432)], fill=LINE, width=2)

    # 하단 정보
    draw.text((94, 466), "짙음 아카이브 · 떡국 꾸미기 · 케이크 꾸미기", font=sans(28), fill=GOLD_DEEP, anchor="la", stroke_width=1, stroke_fill=GOLD_DEEP)
    draw.text((94, 520), "세 곳의 공간 — 블로그 글 65편 요약 · 꾸미기 앱 2종", font=sans(24), fill=INK2, anchor="la")
    draw.text((W - 90, 522), "짙음 · 글내음", font=serif(26), fill=GOLD_DEEP, anchor="ra")

    out = os.path.join(ROOT, "og-cover.png")
    image.save(out, optimize=True)
    print("saved", out)


def build_apple_icon(serif):
    from PIL import Image, ImageDraw

    S = 180
    icon = Image.new("RGB", (S, S), CREAM)
    d = ImageDraw.Draw(icon)
    d.ellipse([S * 0.14, S * 0.14, S * 0.86, S * 0.86], outline=GOLD, width=8)
    d.text((S / 2, S / 2 - 4), "ㅈ", font=serif(84), fill=GOLD_DEEP, anchor="mm", stroke_width=1, stroke_fill=GOLD_DEEP)
    out = os.path.join(ROOT, "apple-touch-icon.png")
    icon.save(out, optimize=True)
    print("saved", out)


def build_cards():
    from PIL import Image

    os.makedirs(ASSETS, exist_ok=True)
    jobs = [
        # (원본, 결과, 크기, 품질)
        ("/workspace/ziteum-archive/og-cover.png", "card-archive.jpg", (960, 504), 86),
        (os.path.join(REF, "mong-O-newyear-tteokguk/preview.png"), "card-tteokguk.jpg", (720, 720), 86),
        (os.path.join(REF, "mong-O-years-end_cake/preview.png"), "card-cake.jpg", (540, 540), 88),
    ]
    for src, name, size, q in jobs:
        dst = os.path.join(ASSETS, name)
        if not os.path.exists(src):
            print("skip (원본 없음):", name, "<-", src)
            continue
        im = Image.open(src)
        if im.mode in ("P", "RGBA", "LA"):
            im = im.convert("RGBA")
            bg = Image.new("RGB", im.size, CREAM)
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert("RGB")
        if im.size != size:
            im = im.resize(size, Image.LANCZOS)
        im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
        print("saved", dst, os.path.getsize(dst), "bytes")


def main():
    try:
        from PIL import ImageFont
    except Exception as exc:
        print("Pillow 없음:", exc)
        return 1
    serif_path = first_existing(SERIF_CANDIDATES)
    sans_path = first_existing(SANS_CANDIDATES)
    if not serif_path or not sans_path:
        print("한글 폰트를 찾지 못했습니다.")
        return 1
    serif = lambda s: ImageFont.truetype(serif_path, s)
    sans = lambda s: ImageFont.truetype(sans_path, s)
    build_og(serif, sans)
    build_apple_icon(serif)
    build_cards()
    return 0


if __name__ == "__main__":
    sys.exit(main())
