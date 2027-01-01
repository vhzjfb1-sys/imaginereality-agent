"""밝은 종이 화면 3종 (2027-01-01, 사용자가 준 참고 계정 sanbae_writer 의 형식에서 착안. 문장·그림은 가져오지 않음).
  memo    손글씨 제목 + 번호 목록   (저장용)
  comment 댓글 한 줄 모양의 고백    (공감용)
  letter  엽서                      (공유용)
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parent.parent / "fonts"
W, H = 1080, 1920
HANDLE = "imaginereality.mind"
INK = (28, 28, 30)


def _f(name, size, w=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if w:
        f.set_variation_by_name(w)
    return f


def pen(s): return _f("NanumPen.ttf", s)
def sans(s, w="Regular"): return _f("NotoSansKR-VF.ttf", s, w)
def serif(s, w="Regular"): return _f("NotoSerifKR-VF.ttf", s, w)


def _paper(rgb, grain):
    n = np.random.default_rng(7).normal(0, grain, (H, W, 1))
    return Image.fromarray(np.clip(np.array(rgb) + n, 0, 255).astype(np.uint8))


def _fit(lines, mk, size, limit):
    while size > 28 and max(mk(size).getlength(l) for l in lines) > limit:
        size -= 2
    return mk(size)


def _star(d, x, y, r, rot):
    pts = [(x + r * math.cos(rot + i * 4 * math.pi / 5), y + r * math.sin(rot + i * 4 * math.pi / 5)) for i in range(6)]
    d.line(pts, fill=INK, width=5, joint="curve")


def memo(p):
    im = _paper((240, 239, 236), 3.2)
    d = ImageDraw.Draw(im)
    title, _, body = p["text"].partition("\n\n")
    rows = body.split("\n")
    tl = title.split("\n")
    ft, fb = _fit(tl, pen, 112, 780), _fit(rows, pen, 88, 850)
    lt, lb = int(ft.size * 1.12), int(fb.size * 1.62)
    y = int(H * .47 - (lt * len(tl) + 80 + lb * len(rows)) / 2)
    tw = max(ft.getlength(l) for l in tl)
    _star(d, W / 2 - tw / 2 - 55, y + 28, 26, -1.4)
    _star(d, W / 2 + tw / 2 + 55, y + lt * len(tl) - 18, 26, -1.8)
    for l in tl:
        d.text((W / 2, y), l, font=ft, fill=INK, anchor="ma")
        y += lt
    y += 80
    x = (W - max(fb.getlength(l) for l in rows)) / 2
    for l in rows:
        d.text((x, y), l, font=fb, fill=INK)
        y += lb
    d.text((W / 2, H * .78), "@" + HANDLE, font=sans(26), fill=(165, 163, 158), anchor="ma")
    return im


def comment(p):
    im = _paper((254, 253, 246), 0.8)
    d = ImageDraw.Draw(im)
    rows = p["text"].split("\n")
    x = 225
    f = _fit(rows, sans, 46, W - x - 70)
    lh = int(f.size * 1.6)
    y = int(H * .46 - (70 + lh * len(rows) + 100) / 2)
    d.ellipse((90, y + 2, 184, y + 96), fill=INK)
    d.text((137, y + 49), "想", font=serif(46), fill=(254, 253, 246), anchor="mm")
    d.text((x, y), "@" + HANDLE + " · 방금 전", font=sans(33), fill=(110, 110, 112))
    y += 64
    for l in rows:
        d.text((x, y), l, font=f, fill=INK)
        y += lh
    y += 42
    c = (95, 95, 98)
    # 하트
    pts = [(x + 24 + 1.55 * 16 * math.sin(t) ** 3, y + 22 - 1.55 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))
           for t in np.linspace(0, 2 * math.pi, 60)]
    d.line(pts, fill=c, width=4, joint="curve")
    # 말풍선
    bx = x + 130
    d.rounded_rectangle((bx, y, bx + 50, y + 38), 11, outline=c, width=4)
    d.line([(bx + 13, y + 37), (bx + 13, y + 50), (bx + 27, y + 38)], fill=c, width=4, joint="curve")
    # 저장
    sx = x + 265
    d.line([(sx, y), (sx + 34, y), (sx + 34, y + 47), (sx + 17, y + 32), (sx, y + 47), (sx, y - 1)], fill=c, width=4, joint="curve")
    return im


def letter(p):
    im = _paper((250, 248, 241), 1.6)
    d = ImageDraw.Draw(im)
    to, _, body = p["text"].partition("\n\n")
    rows = body.split("\n")
    x0, x1, y = 110, W - 110, int(H * .27)
    g = (120, 118, 112)
    d.text((x0, y), "POST CARD", font=serif(62, "Light"), fill=(90, 88, 84))
    fs = sans(31)
    y0, m, day = (p.get("date") or "2027-01-01").split("-")
    for i, (k, v) in enumerate((("To", to.removeprefix("To. ")), ("From", "상상의 힘"), ("Date", f"{y0}. {m}. {day}"))):
        d.text((x0, y + 128 + i * 50), k, font=fs, fill=g)
        d.text((x0 + 105, y + 128 + i * 50), v, font=fs, fill=INK)
    # 우표: 톱니 테두리 + 산과 해
    sx, sy, sw, sh = x1 - 215, y + 5, 215, 262
    d.rectangle((sx, sy, sx + sw, sy + sh), fill=(228, 222, 208))
    for k in range(0, sw + 1, 24):
        for yy in (sy, sy + sh):
            d.ellipse((sx + k - 7, yy - 7, sx + k + 7, yy + 7), fill=(250, 248, 241))
    for k in range(0, sh + 1, 24):
        for xx in (sx, sx + sw):
            d.ellipse((xx - 7, sy + k - 7, xx + 7, sy + k + 7), fill=(250, 248, 241))
    a, b, c, e = sx + 24, sy + 24, sx + sw - 24, sy + sh - 24
    d.rectangle((a, b, c, e), fill=(70, 84, 92))
    d.ellipse((c - 72, b + 26, c - 30, b + 68), fill=(236, 200, 130))
    d.polygon([(a, e), (a, e - 70), (a + 58, e - 128), (a + 108, e - 62), (a + 130, e - 86), (c, e - 48), (c, e)], fill=(38, 48, 54))
    # 소인
    for r in (52, 40):
        d.ellipse((sx - 40 - r, sy + sh - 45 - r, sx - 40 + r, sy + sh - 45 + r), outline=(150, 146, 138), width=2)
    d.text((sx - 40, sy + sh - 45), f"{m}.{day}", font=sans(22), fill=(150, 146, 138), anchor="mm")
    y += 335
    d.line((x0, y, x1, y), fill=(120, 118, 112), width=2)
    f = _fit(rows, lambda s: serif(s, "Medium"), 50, x1 - x0)
    y += 75
    for l in rows:
        d.text((x0, y), l, font=f, fill=INK)
        y += int(f.size * 1.85) if l else int(f.size * .8)
    d.text((x1, y + 60), "@" + HANDLE, font=sans(26), fill=(165, 163, 158), anchor="ra")
    return im


def chat(p):
    """검은 화면의 물음 말풍선 + 짧은 답 (밤 감성 글)."""
    im = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    q, _, body = p["text"].partition("\n\n")
    rows = body.split("\n")
    fq = _fit([q], sans, 44, 760)
    fa = _fit(rows, sans, 46, W - 220)
    step = lambda l: int(fa.size * (1.75 if l else .9))
    y = int(H * .46 - (100 + 80 + sum(map(step, rows))) / 2)
    w = fq.getlength(q)
    d.rounded_rectangle((W - 100 - w - 76, y, W - 100, y + 100), 50, fill=(44, 58, 92))
    d.text((W - 138, y + 50), q, font=fq, fill=(240, 240, 240), anchor="rm")
    y += 180
    for l in rows:
        d.text((110, y), l, font=fa, fill=(232, 232, 232))
        y += step(l)
    d.text((W / 2, H * .8), "@" + HANDLE, font=sans(26), fill=(95, 95, 95), anchor="ma")
    return im


DRAW = {"memo": memo, "comment": comment, "letter": letter, "chat": chat}
