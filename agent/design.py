"""고정 템플릿 렌더러.

원칙: 템플릿(배경·폰트·글자 크기·줄 간격·위치)은 항상 같다. 바뀌는 건 글자 내용뿐.
배경 질감은 시드를 고정해서 매번 똑같이 나온다.

낮(1080x1350) 템플릿 4종 — 순서대로 번갈아 쓴다.
  quote : 콘크리트 바닥 위 비스듬한 종이. “ 한글 명언 / 영어 이탤릭 ” + 이름(한/영)
  note  : 스프링 노트 줄 종이에 손글씨
  page  : 펼친 책 한 페이지, 명조 본문 + 오른쪽 아래 출처
  list  : 엠보싱 수채화지, 형광펜 제목 + 번호 목록
밤(1080x1920 릴스) 템플릿 1종:
  night : 검정 배경, 흰 명조 글씨가 한 줄씩 떠오름, 아래 회색 출처
"""
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
OUT = ROOT / "output"

SERIF = FONTS / "NanumMyeongjo.ttf"
SERIF_B = FONTS / "NanumMyeongjoBold.ttf"
SERIF_XB = FONTS / "NanumMyeongjoExtraBold.ttf"
PEN = FONTS / "NanumPen.ttf"
ITALIC = FONTS / "LiberationSerif-Italic.ttf"

FEED = (1080, 1350)
REEL = (1080, 1920)
DAY_TEMPLATES = ["quote", "page", "list", "note"]

INK = (28, 26, 24)


@lru_cache(maxsize=64)
def font(path, size):
    return ImageFont.truetype(str(path), size)


# ───────────────────────── 질감 ─────────────────────────

def _noise(w, h, rng, octaves=((4, 1.0), (16, 0.5), (64, 0.25), (256, 0.12))):
    acc = np.zeros((h, w), np.float32)
    total = 0
    for cells, amp in octaves:
        cw, ch = max(2, int(cells * w / max(w, h))), max(2, int(cells * h / max(w, h)))
        small = rng.random((ch, cw)).astype(np.float32)
        big = np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
        acc += big * amp
        total += amp
    return acc / total


def _arr(img):
    return np.asarray(img, np.float32)


def _img(a):
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def concrete(w, h, seed=11):
    rng = np.random.default_rng(seed)
    n = _noise(w, h, rng)
    fine = rng.normal(0, 1, (h, w)).astype(np.float32)
    fine = np.asarray(Image.fromarray(((fine * 30) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) - 128
    pits = (rng.random((h, w)) > 0.992).astype(np.float32)
    pits = np.asarray(Image.fromarray((pits * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    base = 92 + (n - 0.5) * 60 + fine * 0.9 - pits * 60
    rgb = np.stack([base * 1.02, base * 0.97, base * 0.93], -1)
    return _img(rgb)


def watercolor_paper(w, h, seed=7):
    rng = np.random.default_rng(seed)
    n = _noise(w, h, rng, ((30, 1.0), (90, 0.8), (220, 0.4)))
    hm = Image.fromarray((n * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(hm, np.float32)
    gx = np.roll(a, -2, 1) - a
    gy = np.roll(a, -2, 0) - a
    shade = (gx + gy) * 1.6
    base = 241 + shade
    rgb = np.stack([base, base - 1, base - 3], -1)
    return _img(rgb)


def soft_paper(w, h, tint=(236, 233, 226), seed=3, grain=4.0):
    rng = np.random.default_rng(seed)
    n = _noise(w, h, rng, ((6, 1.0), (40, 0.4)))
    fine = rng.normal(0, grain, (h, w)).astype(np.float32)
    v = (n - 0.5) * 10 + fine
    return _img(np.stack([tint[0] + v, tint[1] + v, tint[2] + v], -1))


def lighting(img, top_left=1.04, bottom_right=0.86, angle=(0.6, 1.0)):
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / w * angle[0] + yy / h * angle[1]) / (angle[0] + angle[1])
    f = top_left + (bottom_right - top_left) * t
    return _img(_arr(img) * f[..., None])


def drop_shadow(canvas, sheet_rgba, pos, blur=18, offset=(10, 16), strength=0.55):
    a = sheet_rgba.getchannel("A")
    sh = Image.new("L", canvas.size, 0)
    sh.paste(a, (pos[0] + offset[0], pos[1] + offset[1]))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    dark = Image.new("RGB", canvas.size, (0, 0, 0))
    canvas = Image.composite(dark, canvas, sh.point(lambda v: int(v * strength)))
    canvas.paste(sheet_rgba, pos, sheet_rgba)
    return canvas


# ───────────────────────── 글자 ─────────────────────────

def text_w(fnt, s):
    return fnt.getlength(s)


def draw_lines(d, lines, x, y, fnt, fill, gap, align="left", width=None):
    for ln in lines:
        lx = x
        if align == "center":
            lx = x + (width - text_w(fnt, ln)) / 2
        elif align == "right":
            lx = x + width - text_w(fnt, ln)
        if ln:
            d.text((lx, y), ln, font=fnt, fill=fill)
        y += gap
    return y


def fit_size(lines, path, size, max_w, min_size):
    """고정 크기가 원칙. 너무 긴 줄이 있을 때만 예외적으로 줄인다."""
    while size > min_size and max((text_w(font(path, size), l) for l in lines if l), default=0) > max_w:
        size -= 2
    return size


def wrap_words(text, fnt, max_w):
    out = []
    for para in text.replace("\n", " \n ").split(" \n "):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if cur and text_w(fnt, t) > max_w:
                out.append(cur); cur = w
            else:
                cur = t
        if cur:
            out.append(cur)
    return out


def split(text):
    return [l.rstrip() for l in text.strip("\n").split("\n")]


# ───────────────────────── 낮 템플릿 ─────────────────────────

def t_quote(p):
    """책 모서리 사진 느낌: 콘크리트 위 크림색 종이, 살짝 기울어짐."""
    W, H = FEED
    bg = lighting(concrete(W, H), 1.05, 0.8)
    SW, SH = 1400, 1360
    sheet = soft_paper(SW, SH, (238, 236, 230), seed=5).convert("RGBA")
    d = ImageDraw.Draw(sheet)

    ko = split(p["text"])
    fk_size = fit_size(ko, SERIF_B, 52, 680, 40)
    fk = font(SERIF_B, fk_size)
    fe = font(ITALIC, 38)
    en = wrap_words(p["en"].replace("\n", " "), fe, 640) if p.get("en") else []
    fq = font(SERIF_XB, 120)
    fn = font(SERIF, 44)
    fne = font(ITALIC, 46)

    x0 = 480
    block_h = len(ko) * fk_size * 1.55 + (len(en) * 54 + 20 if en else 0) + 210
    y = 460 + (900 - block_h) / 2
    d.text((x0 - 95, y - 40), "“", font=fq, fill=INK)
    y = draw_lines(d, ko, x0, y, fk, INK, fk_size * 1.55)
    if en:
        y += 8
        y = draw_lines(d, en, x0, y, fe, (60, 58, 56), 54)
    widest = max([text_w(fk, l) for l in ko] + [text_w(fe, l) for l in en] + [300])
    d.text((x0 + min(widest + 30, 700), y - 30), "”", font=fq, fill=INK)
    y += 80
    if p.get("author"):
        d.text((x0 + 30, y), p["author"], font=fn, fill=INK)
        y += 64
    if p.get("author_en"):
        d.text((x0 + 30, y), p["author_en"], font=fne, fill=(50, 48, 46))

    # 오른쪽 아래 모서리를 둥글게 말린 모양으로 자르고, 들린 부분에 음영
    mask = Image.new("L", (SW, SH), 255)
    md = ImageDraw.Draw(mask)
    p0, c, p1 = np.array([SW - 560, SH + 2]), np.array([SW - 150, SH - 120]), np.array([SW + 2, SH - 460])
    curve = [tuple((1 - t) ** 2 * p0 + 2 * (1 - t) * t * c + t * t * p1) for t in np.linspace(0, 1, 60)]
    md.polygon(curve + [(SW + 2, SH + 2)], fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    curl = np.clip(((xx / SW) + (yy / SH) - 1.35) / 0.45, 0, 1)
    arr = _arr(sheet.convert("RGB")) * (1 - 0.22 * curl[..., None])
    sheet = _img(arr).convert("RGBA")
    sheet.putalpha(mask)
    sheet = sheet.rotate(5, resample=Image.BICUBIC, expand=True)
    return drop_shadow(bg, sheet, (-250, -290), blur=22, offset=(14, 22), strength=0.6).convert("RGB")


def t_note(p):
    """스프링 노트 + 손글씨."""
    W, H = FEED
    bg = soft_paper(W, H, (226, 226, 224), seed=9, grain=3)
    d = ImageDraw.Draw(bg)
    top, gap = 150, 104
    for i in range(14):
        y = top + i * gap
        d.line([(0, y), (W, y)], fill=(176, 178, 182), width=2)
    bg = lighting(bg, 1.06, 0.84, (1.0, 0.7))
    d = ImageDraw.Draw(bg)
    # 스프링: 구멍 + 위로 넘어가는 철사 고리
    sh = Image.new("L", (W, H), 0)
    ds = ImageDraw.Draw(sh)
    for i in range(16):
        cy = 30 + i * 86
        ds.arc([4, cy - 10, 92, cy + 42], 180, 360, fill=150, width=12)
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    bg = Image.composite(Image.new("RGB", (W, H), (120, 120, 122)), bg, sh.transform((W, H), Image.AFFINE, (1, 0, -6, 0, 1, -8)))
    d = ImageDraw.Draw(bg)
    for i in range(16):
        cy = 30 + i * 86
        d.ellipse([70, cy + 14, 94, cy + 34], fill=(40, 40, 42))
        d.arc([-6, cy - 14, 84, cy + 40], 185, 352, fill=(16, 16, 18), width=11)
        d.arc([-2, cy - 10, 80, cy + 36], 215, 300, fill=(140, 140, 146), width=2)
    lines = split(p["text"])
    fs = fit_size(lines, PEN, 92, W - 300, 70)
    fp = font(PEN, fs)
    n = len(lines)
    first = max(1, (12 - n) // 2)
    ink = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    di = ImageDraw.Draw(ink)
    for i, ln in enumerate(lines):
        base_line = top + (first + i) * gap
        di.text((190, base_line - 8), ln, font=fp, fill=(22, 22, 26, 240), anchor="ls")
    ink = ink.rotate(1.2, resample=Image.BICUBIC, center=(190, top))
    bg.paste(ink, (0, 0), ink)
    return bg


def t_page(p):
    """펼친 책 페이지."""
    W, H = FEED
    bg = lighting(soft_paper(W, H, (214, 205, 192), seed=21, grain=5), 1.0, 0.85)
    SW, SH = 1250, 1500
    page = soft_paper(SW, SH, (224, 216, 203), seed=4, grain=3)
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    shade = 1 - 0.18 * np.clip((yy / SH - 0.55) / 0.45, 0, 1) - 0.08 * np.clip(1 - xx / 140, 0, 1)
    page = _img(_arr(page) * shade[..., None]).convert("RGBA")
    d = ImageDraw.Draw(page)
    # 왼쪽 페이지 단면(겹겹이)
    for i in range(36):
        x = 8 + i * 3
        c = 200 + (i % 3) * 12
        d.line([(x, 0), (x + 6, SH)], fill=(c, c - 8, c - 20, 255), width=1)
    d.rectangle([0, 0, 6, SH], fill=(196, 150, 90, 255))

    lines = split(p["text"])
    fs = fit_size(lines, SERIF, 50, 860, 40)
    fb = font(SERIF, fs)
    gap = fs * 1.75
    y = max(300, 640 - len(lines) * gap / 2)
    draw_lines(d, lines, 210, y, fb, (34, 32, 30, 255), gap)
    if p.get("source"):
        fsrc = font(SERIF, 46)
        d.text((960, 1210), p["source"], font=fsrc, fill=(34, 32, 30, 255), anchor="rs")
    page = page.rotate(-3, resample=Image.BICUBIC, expand=True)
    return drop_shadow(bg, page, (40, -60), blur=16, offset=(6, 10), strength=0.4).convert("RGB")


def t_list(p, label=None):
    """수채화지 + 형광펜 제목 + 번호 목록. label 이 있으면 맨 위에 작은 머리글."""
    W, H = FEED
    bg = watercolor_paper(W, H)
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dh = ImageDraw.Draw(hl)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dt = ImageDraw.Draw(txt)

    x = 150
    title = split(p["title"])
    ft = font(SERIF_B, fit_size(title, SERIF_B, 66, W - 2 * x - 20, 54))
    y = 190
    if label:
        dt.text((x, 118), label, font=font(SERIF, 30), fill=(110, 106, 100))
    for ln in title:
        w = text_w(ft, ln)
        dh.rectangle([x - 8, y + 4, x + w + 10, y + ft.size + 16], fill=(255, 236, 170, 200))
        dt.text((x, y), ln, font=ft, fill=INK)
        y += 100
    items = p["items"]
    fi_size = fit_size([f"{i + 1}. {t}" for i, t in enumerate(items)], SERIF, 46 if label else 42, W - 2 * x, 34)
    fi = font(SERIF, fi_size)
    y += 90 if label else 60
    gap = min(130 if label else 92, (1180 - y) / max(len(items), 1))
    for i, it in enumerate(items):
        s = f"{i + 1}. {it}"
        w = text_w(fi, s)
        dh.rectangle([x + 40, y + fi_size * 0.45, x + w + 6, y + fi_size * 1.12], fill=(255, 240, 190, 170))
        dt.text((x, y), s, font=fi, fill=INK)
        y += gap
    fh = font(ITALIC, 30)
    dt.text((W / 2, 1270), "@imaginereality.mind", font=fh, fill=(90, 88, 86), anchor="ms")
    bg = bg.convert("RGBA")
    bg = Image.alpha_composite(bg, hl)
    bg = Image.alpha_composite(bg, txt)
    return bg.convert("RGB")


def t_hook(p):
    """점심: 후킹 제목 리스트 (오늘의 저장 리스트)."""
    return t_list(p, label="오늘의 저장 리스트")


DAY = {"quote": t_quote, "note": t_note, "page": t_page, "list": t_list, "hook": t_hook}


# ───────────────────────── 밤 (릴스) ─────────────────────────

def night_layers(p, size=REEL):
    """검정 배경 + 줄별 알파 레이어. 반환: (배경, [(알파 L 이미지, 색)])"""
    W, H = size
    feed = H < 1500
    rng = np.random.default_rng(1)
    g = rng.normal(0, 2.2, (H, W)).astype(np.float32)
    bg = _img(np.stack([8 + g, 8 + g, 9 + g], -1))
    lines = split(p["text"])
    fs = fit_size(lines, SERIF, 52 if feed else 54, W - 200, 36)
    fb = font(SERIF, fs)
    gap = fs * 1.9
    block = len(lines) * gap + (150 if p.get("author") else 0)
    y = (H - block) / 2
    layers = []
    for ln in lines:
        a = Image.new("L", (W, H), 0)
        if ln:
            ImageDraw.Draw(a).text((W / 2, y), ln, font=fb, fill=255, anchor="ma")
            layers.append((a, (236, 234, 228)))
        y += gap
    if p.get("author"):
        a = Image.new("L", (W, H), 0)
        da = ImageDraw.Draw(a)
        da.text((W / 2, y + 70), "— " + p["author"], font=font(SERIF, 38), fill=255, anchor="ma")
        if p.get("source"):
            da.text((W / 2, y + 128), p["source"], font=font(SERIF, 30), fill=200, anchor="ma")
        layers.append((a, (150, 148, 144)))
    h = Image.new("L", (W, H), 0)
    ImageDraw.Draw(h).text((W / 2, H - (96 if feed else 260)), "@imaginereality.mind", font=font(ITALIC, 30), fill=255, anchor="ms")
    layers.append((h, (90, 88, 86)))
    if feed:  # 밤 피드 카드: 위쪽에 작은 머리글
        t = Image.new("L", (W, H), 0)
        dt_ = ImageDraw.Draw(t)
        dt_.text((W / 2, 118), "잠들기 전, 한 문장", font=font(SERIF, 30), fill=255, anchor="ma")
        dt_.line((W / 2 - 22, 178, W / 2 + 22, 178), fill=255, width=2)
        layers.append((t, (120, 118, 114)))
    return bg, layers


def apply(bg, layers, amounts=None):
    out = _arr(bg)
    for i, (a, col) in enumerate(layers):
        k = 1.0 if amounts is None else amounts[i]
        if k <= 0:
            continue
        m = _arr(a)[..., None] / 255 * k
        out = out * (1 - m) + np.array(col, np.float32) * m
    return _img(out)


def t_night(p):
    """밤: 검정 배경 명조 카드 (피드 4:5 이미지)."""
    bg, layers = night_layers(p, FEED)
    return apply(bg, layers)


def render_day(p, path=None) -> Path:
    img = t_night(p) if p["template"] == "night" else DAY[p["template"]](p)
    OUT.mkdir(exist_ok=True)
    path = path or OUT / f"{p['id']}.jpg"
    img.save(path, quality=93)
    return path
