"""검은 화면 텍스트 릴스 (2026-12-12부터 아침 08시·저녁 19시).

레퍼런스(joongsim.mind 좋아요 6.4만, eligo.ku 공유 3,330 등)에서 터진 형식:
- 검은 화면, 글자는 한두 줄. 2~5어절 명령형, '너'에게 직접 말하기.
- 영어 원문(기울임, 회색) + 한글 번역 / 굵은 한마디 + 짧은 본문 / 한 줄 단독.
- 펑크·슬로우 트랩 음악이 처음부터 깔리고 7~8초 안에 끝나 반복 재생된다.
- 캡션은 문장 한 줄 + 해시태그 몇 개. 출처·긴 설명 없음.
음악은 힉스필드(ElevenLabs Music)로 만든 자체 음원(assets/music)을 영상에 넣는다.
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .design import ITALIC, OUT, REEL, SERIF, SERIF_B, SERIF_XB, font

ROOT = Path(__file__).resolve().parent.parent
MUSIC = ROOT / "assets" / "music"
SANS = ROOT / "fonts" / "NotoSansKR-VF.ttf"
SERIF_VF = ROOT / "fonts" / "NotoSerifKR-VF.ttf"  # 한자까지 있는 가는 명조 (belxo)
FPS = 30
DUR = 8.0

# 각 항목: ko(필수, \n 로 줄바꿈) / en(영어 원문) / by(인물·출처) / title(굵은 한마디)
# 인용은 출처를 댈 수 있는 것만. 나머지는 계정 자체 문장(by 없음).
DAY = [
    dict(title="난 해낸다", ko="안 된다는 말을 들을수록\n더 조용히, 끝까지 간다."),
    dict(en="The best way out is always through.", ko="빠져나가는 가장 좋은 길은\n언제나 뚫고 지나가는 것이다.", by="로버트 프로스트"),
    dict(ko="핑계 댈 시간에\n한 번 더 해."),
    dict(title="증명해", ko="말로 말고, 결과로."),
    dict(en="Stay hungry. Stay foolish.", ko="늘 배고프게, 늘 우직하게.", by="스티브 잡스 · 2005 스탠퍼드 연설"),
    dict(ko="오늘 안 하면\n내일도 안 한다."),
    dict(title="일어나", ko="누워서 바뀌는 인생은 없다."),
    dict(en="Hard choices, easy life.\nEasy choices, hard life.", ko="어려운 선택은 쉬운 삶을,\n쉬운 선택은 어려운 삶을 만든다.", by="예지 그레고렉"),
    dict(ko="남들이 쉴 때\n차이가 벌어진다."),
    dict(title="멈추지 마", ko="느려도 된다. 멈추지만 마."),
    dict(en="Fall seven times,\nstand up eight.", ko="일곱 번 넘어지면\n여덟 번 일어나라.", by="일본 속담"),
    dict(ko="지금 힘든 건\n올라가고 있어서다."),
    dict(title="해 봤어?", ko="안 해 보고 안 된다고 하지 마.", by="정주영"),
    dict(en="Discipline equals freedom.", ko="규율이 곧 자유다.", by="조코 윌링크"),
    dict(ko="기분이 내킬 때까지\n기다리지 마."),
    dict(title="버텨", ko="버티는 놈이 결국 이긴다."),
    dict(en="What stands in the way\nbecomes the way.", ko="길을 막는 것이\n곧 길이 된다.", by="마르쿠스 아우렐리우스 · 명상록"),
    dict(ko="비교할 사람은\n어제의 나 하나뿐."),
    dict(title="시작해", ko="완벽한 때는 오지 않는다."),
    dict(en="You miss 100% of the shots\nyou don't take.", ko="던지지 않은 슛은\n100% 빗나간다.", by="웨인 그레츠키"),
    dict(ko="몸이 지치면 쉬고,\n마음이 지치면 움직여."),
    dict(title="독해져라", ko="착하게만 살면\n아무것도 지킬 수 없다."),
    dict(en="Be so good\nthey can't ignore you.", ko="무시할 수 없을 만큼\n잘해져라.", by="스티브 마틴"),
    dict(ko="네가 포기한 그 자리에서\n누군가는 시작한다."),
    dict(title="필사즉생", ko="죽고자 하면 살 것이요,\n살고자 하면 죽을 것이다.", by="이순신 · 난중일기"),
    dict(en="Well done is better\nthan well said.", ko="잘한 일이\n잘한 말보다 낫다.", by="벤저민 프랭클린"),
    dict(ko="아무도 안 볼 때\n하는 게 실력이다."),
    dict(title="닥치고 해", ko="생각은 충분히 했다."),
    dict(en="Pressure is a privilege.", ko="압박감은 특권이다.", by="빌리 진 킹"),
    dict(ko="오늘의 땀은\n내일의 변명을 없앤다."),
    dict(title="괴물이 돼라", ko="평범하게 노력하면\n평범하게 산다."),
    dict(en="The journey of a thousand miles\nbegins with one step.", ko="천 리 길도\n한 걸음에서 시작된다.", by="노자 · 도덕경"),
    dict(ko="힘들다고 말하는 동안에도\n시간은 간다."),
    dict(title="다시", ko="넘어진 횟수는 중요하지 않다.\n일어난 횟수만 남는다."),
    dict(en="I can accept failure.\nBut I can't accept not trying.", ko="실패는 받아들일 수 있다.\n시도하지 않는 건 못 받아들인다.", by="마이클 조던"),
    dict(ko="게으름은\n가장 비싼 습관이다."),
    dict(title="지금", ko="나중은 없다. 지금 해."),
    dict(en="Waste no more time arguing\nwhat a good man should be.\nBe one.", ko="좋은 사람이 뭔지 따지지 말고\n그냥 그런 사람이 돼라.", by="마르쿠스 아우렐리우스 · 명상록"),
    dict(ko="꿈만 크고 행동이 작으면\n그건 망상이다."),
    dict(title="상상해", ko="그리고 오늘, 하나만 해.\n현실로 돌아온다."),
    dict(en="Fortune favors the bold.", ko="운은 용감한 자의 편이다.", by="베르길리우스 · 아이네이스"),
    dict(ko="쉬운 길만 고르면\n쉬운 인생은 오지 않는다."),
    dict(title="두려워도 가", ko="용기는 겁이 없는 게 아니라\n겁나도 가는 거다."),
    dict(en="First say to yourself\nwhat you would be;\nthen do what you have to do.", ko="먼저 어떤 사람이 될지 정하고,\n그다음 해야 할 일을 해라.", by="에픽테토스"),
    dict(ko="오늘 미룬 일은\n내일 두 배로 온다."),
    dict(title="이겨", ko="남이 아니라\n어제의 나를."),
    dict(en="Hard work beats talent\nwhen talent doesn't work hard.", ko="재능이 노력하지 않을 때\n노력이 재능을 이긴다.", by="팀 노트키"),
    dict(ko="1년 뒤의 너는\n오늘의 너에게 고마워할까."),
    dict(title="나는 된다", ko="믿는 순간부터\n방법이 보인다."),
    dict(en="No pain, no gain.", ko="고통 없이는 얻는 것도 없다.", by="속담"),
    dict(ko="새해 결심 말고\n오늘 행동."),
]

NIGHT = [
    dict(ko="오늘 못 했으면\n내일 두 배로 하면 된다."),
    dict(en="He who has a why to live\ncan bear almost any how.", ko="살아야 할 이유가 있는 사람은\n어떤 상황도 견딘다.", by="니체"),
    dict(title="수고했다", ko="근데 아직 안 끝났다."),
    dict(ko="오늘의 너를\n내일의 네가 넘어서면 된다."),
    dict(en="We suffer more often\nin imagination than in reality.", ko="우리는 현실보다\n상상 속에서 더 자주 괴로워한다.", by="세네카"),
    dict(title="쉬어도 돼", ko="포기만 하지 마."),
    dict(ko="남들이 모르는 밤이\n너를 만든다."),
    dict(en="That which does not kill us\nmakes us stronger.", ko="죽지 않을 만큼의 고통은\n나를 더 강하게 만든다.", by="니체"),
    dict(title="외로워도 가", ko="큰 길은 원래\n혼자 걷는 길이다."),
    dict(ko="결과가 안 보여도\n쌓이고 있다."),
    dict(en="I am the master of my fate,\nI am the captain of my soul.", ko="나는 내 운명의 주인이며\n내 영혼의 선장이다.", by="윌리엄 헨리 · 인빅터스"),
    dict(title="조용히", ko="말없이 해내고\n결과로 놀라게 해."),
    dict(ko="오늘 흘린 땀은\n배신하지 않는다."),
    dict(en="A smooth sea never made\na skilled sailor.", ko="잔잔한 바다는\n노련한 선원을 만들지 못한다.", by="속담"),
    dict(title="기억해", ko="처음 시작한 이유를."),
    dict(ko="무너져도 괜찮다.\n다시 쌓으면 된다."),
    dict(en="I've failed over and over.\nAnd that is why I succeed.", ko="나는 계속 실패했다.\n그래서 성공했다.", by="마이클 조던"),
    dict(title="신에게는", ko="아직 열두 척의 배가\n남아 있습니다.", by="이순신"),
    dict(ko="지금 힘든 너에게.\n그만두지 마, 거의 다 왔다."),
    dict(en="Everybody has a plan\nuntil they get punched.", ko="누구나 그럴싸한 계획이 있다.\n한 대 맞기 전까지는.", by="마이크 타이슨"),
    dict(title="내일은", ko="오늘보다 1%만 더."),
    dict(ko="잘하고 있다.\n아무도 말 안 해 줘도."),
    dict(en="The only way to do great work\nis to love what you do.", ko="위대한 일을 하는 유일한 방법은\n하는 일을 사랑하는 것이다.", by="스티브 잡스"),
    dict(title="시련은 있어도", ko="실패는 없다.", by="정주영"),
    dict(ko="잠들기 전에 물어봐.\n오늘 나는 나를 이겼나."),
    dict(en="The harder the conflict,\nthe more glorious the triumph.", ko="싸움이 힘들수록\n승리는 더 빛난다.", by="토머스 페인"),
    dict(title="참아", ko="지금 참는 게\n나중에 웃는 법이다."),
    dict(ko="네가 원하는 삶은\n네가 피하는 일 뒤에 있다."),
    dict(en="Rome wasn't built in a day.", ko="로마는 하루아침에\n세워지지 않았다.", by="속담"),
    dict(title="혼자여도", ko="끝까지 가는 사람이\n결국 남는다."),
    dict(ko="오늘 하루도\n도망치지 않은 너, 됐다."),
    dict(en="Slow and steady\nwins the race.", ko="느려도 꾸준한 쪽이\n결국 이긴다.", by="이솝 우화"),
    dict(title="견뎌", ko="이 시간도\n언젠가 네 이야기가 된다."),
    dict(ko="상처는 굳은살이 된다.\n그게 강해지는 거다."),
    dict(en="Don't wish it were easier.\nWish you were better.", ko="쉬워지길 바라지 말고\n네가 나아지길 바라라.", by="짐 론"),
    dict(title="올해", ko="버틴 너에게 박수."),
    dict(ko="불안한 건\n잘하고 싶어서다."),
    dict(en="Champions keep playing\nuntil they get it right.", ko="챔피언은\n될 때까지 한다.", by="빌리 진 킹"),
    dict(title="믿어", ko="아무도 안 믿어 줘도\n너는 너를 믿어."),
    dict(ko="끝은 또 다른 시작이다.\n다시 가자."),
    dict(en="No man is free\nwho is not master of himself.", ko="스스로를 다스리지 못하는 자는\n자유롭지 않다.", by="에픽테토스"),
    dict(title="한 번 더", ko="딱 한 번만 더."),
    dict(ko="오늘 버린 시간은\n다시 안 온다."),
    dict(title="천천히", ko="천천히 가도 괜찮다.\n멈추지만 않는다면."),
    dict(title="잊지 마", ko="네가 왜 여기까지 왔는지."),
    dict(ko="안 보이는 노력이\n제일 크게 돌아온다."),
    dict(en="Courage is grace\nunder pressure.", ko="용기란\n압박 속의 품위다.", by="어니스트 헤밍웨이"),
    dict(title="내일 봐", ko="오늘보다 나은 너로."),
    dict(ko="누군가는 지금\n네가 포기하길 바란다."),
    dict(en="Success is the sum\nof small efforts,\nrepeated day in and day out.", ko="성공은 작은 노력이\n매일 쌓인 합이다.", by="로버트 콜리어"),
    dict(title="1월 끝", ko="2월은 더 세게 가자."),
]

TAGS = "#동기부여 #마인드셋 #명언 #자기계발 #imaginereality"
SHARE_TAGS = "#공감 #감성 #글귀 #imaginereality"



def caption(p):
    if p.get("cap"):  # 원본 캡션 그대로
        return p["cap"]
    if p.get("share"):
        return p["share"].replace("\n", " ") + "\n.\n.\n" + SHARE_TAGS
    line = p["ko"].replace("\n", " ")
    if p.get("title"):
        line = f"{p['title']}. {line}"
    by = f"\n— {p['by']}" if p.get("by") else ""
    return f"{line}{by}\n.\n.\n{TAGS}"


def _han(text, base, size, weight="Bold"):
    """한자가 들어간 줄은 명조체에 글자가 없어서 Noto Sans KR 로 그린다."""
    if any("\u4e00" <= ch <= "\u9fff" for ch in text):
        f = ImageFont.truetype(str(SANS), size)
        f.set_variation_by_name(weight)
        return f
    return font(base, size)


# 조회수 10만+ 원본 화면 그대로 (2026-12-16 수집)
#  kdh   : 권동현 — 작은 고딕, 가운데, 줄 사이 넓게 (첫사랑 소설 107.7만 등)
#  kdh_l : 권동현 꽃말 시리즈 — 같은 글씨, 왼쪽 정렬
#  eligo : 엘리고 — 굵은 고딕, 왼쪽 정렬 (이건희 43만)
#  eligo_c : 엘리고 — 굵은 고딕, 가운데 (이봐, 해봤어? 17.4만)
#  simji : 심지 — 굵은 명조, 가운데, 『 인물 』 (척준경 30.2만)
# 줄 앞 표시: "# " 큰 제목, "~ " 작은 회색 줄, 빈 줄은 한 줄 띄움
STYLE = {
    "kdh": dict(face="sans", w="Regular", size=40, lh=1.55, align="c", y=0.46, col=(228, 228, 228)),
    "kdh_l": dict(face="sans", w="Regular", size=38, lh=1.55, align="l", x=95, y=0.44, col=(228, 228, 228)),
    # kdh__on 게시물: 검은 화면에 그대로 보낼 수 있는 한 줄, 왼쪽으로 치우친 작은 고딕 (좋아요 23만, 2027-01-01 수집)
    "one": dict(face="sans", w="Regular", size=50, lh=1.25, align="l", x=170, y=0.46, col=(235, 235, 235)),
    "eligo": dict(face="sans", w="Bold", size=46, lh=1.5, align="l", x=80, y=0.43, col=(240, 240, 240)),
    "eligo_c": dict(face="sans", w="Bold", size=58, lh=1.5, align="c", y=0.42, col=(240, 240, 240)),
    "simji": dict(face="serif", w="Bold", size=60, lh=1.4, align="c", y=0.45, col=(245, 245, 245)),
    # areum_motivation: 검은 화면 가운데 흰 띠(세로 33~68%), 띠 안에 작은 검은 글자 왼쪽 정렬, 띠 위 흰 머리글(^ )
    "areum": dict(face="sans", w="Regular", size=36, lh=1.65, align="l", x=95, y=0.505, col=(25, 25, 25),
                  band=(0.33, 0.68)),
    # dokjon1: 검은 화면, 가는 명조 가운데, 사자성어 + [한자] + 풀이 (기호지세 30.5만, 2026-12-20 수집)
    "dokjon": dict(face="serif_r", w="Light", size=50, lh=1.55, align="c", y=0.5, col=(236, 236, 236)),
    # belxo.kr: 검은 화면, 작고 가는 명조에 자간 넓게, 『 인물 』, 아래 흐린 계정명 (제천대성 267만·공유 5.2만, 2026-12-21 수집)
    "belxo": dict(face="serif_vf", w="Light", size=38, lh=1.5, align="c", y=0.5, col=(232, 232, 232),
                  track=0.12, mark=("imaginereality.mind", 0.81, (58, 58, 58))),
}


def _text_tracked(d, xy, t, f, track, anchor):
    """자간을 넓혀 한 글자씩 그린다 (anchor ma=가운데, la=왼쪽)."""
    gap = f.size * track
    ws = [f.getlength(ch) for ch in t]
    total = sum(ws) + gap * (len(t) - 1)
    x, y = xy
    if anchor == "ma":
        x -= total / 2
    for ch, w in zip(t, ws):
        d.text((x, y), ch, font=f, fill=255, anchor="la")
        x += w + gap
    return total


def _sans(size, w):
    f = ImageFont.truetype(str(SANS), size)
    f.set_variation_by_name(w)
    return f


def _ref_layers(p):
    W, H = REEL
    st = STYLE[p["style"]]
    rows = []  # (글자, 글꼴, 색)
    layers = []
    lines = p["text"].split("\n")
    if st.get("band"):
        top, bot = st["band"]
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).rectangle((0, int(H * top), W, int(H * bot)), fill=255)
        layers.append((m, (255, 255, 255)))
        heads = [l[2:] for l in lines if l.startswith("^ ")]
        lines = [l for l in lines if not l.startswith("^ ")]
        for i, t in enumerate(heads):
            m = Image.new("L", (W, H), 0)
            ImageDraw.Draw(m).text((W / 2, int(H * top) - 95 + i * 60), t, font=_sans(34, "Regular"), fill=255, anchor="ma")
            layers.append((m, (240, 240, 240)))
    for raw in lines:
        if raw.startswith("# "):
            t = raw[2:]
            rows.append((t, _sans(int(st["size"] * 1.6), "Bold") if st["face"] == "sans" else _han(t, SERIF_XB, int(st["size"] * 1.5)), st["col"]))
        elif raw.startswith("~ "):
            t = raw[2:]
            rows.append((t, _sans(int(st["size"] * 0.6), "Regular"), (170, 170, 170)))
        else:
            if st["face"] == "sans":
                f = _sans(st["size"], st["w"])
            elif st["face"] == "serif_vf":
                f = ImageFont.truetype(str(SERIF_VF), st["size"])
                f.set_variation_by_name(st["w"])
            elif st["face"] == "serif_r":
                f = _han(raw, SERIF, st["size"], "Light")
            else:
                f = _han(raw, SERIF_XB, st["size"])
            rows.append((raw, f, st["col"]))
    # 화면 폭을 넘으면 전체를 줄인다
    limit = W - 2 * st.get("x", 90)
    tr = st.get("track", 0)
    scale = min(1.0, min(limit / max(f.getbbox(t)[2] + f.size * tr * (len(t) - 1), 1) for t, f, _ in rows if t))
    if scale < 1:
        rows = [(t, f.font_variant(size=max(24, int(f.size * scale))), c) for t, f, c in rows]
        if st["face"] == "serif_vf":
            for _, f, _ in rows:
                f.set_variation_by_name(st["w"])
    heights = [int((f.size if t else st["size"] * scale) * st["lh"]) for t, f, _ in rows]
    y = int(H * st["y"] - sum(heights) / 2)
    for (t, f, c), h in zip(rows, heights):
        if t:
            m = Image.new("L", (W, H), 0)
            d = ImageDraw.Draw(m)
            if tr:
                _text_tracked(d, (W / 2 if st["align"] == "c" else st["x"], y), t, f, tr,
                              "ma" if st["align"] == "c" else "la")
            elif st["align"] == "c":
                d.text((W / 2, y), t, font=f, fill=255, anchor="ma")
            else:
                d.text((st["x"], y), t, font=f, fill=255, anchor="la")
            layers.append((m, c))
        y += h
    if st.get("mark"):  # 원본 워터마크 자리에 우리 계정명
        t, my, mc = st["mark"]
        m = Image.new("L", (W, H), 0)
        mf = ImageFont.truetype(str(SERIF_VF), 26)
        mf.set_variation_by_name("Light")
        _text_tracked(ImageDraw.Draw(m), (W / 2, int(H * my)), t, mf, 0.12, "ma")
        layers.append((m, mc))
    return layers


def _layers(p, share=True):
    """검은 화면 위 글자 층 (알파 마스크, 색). share=False 면 '보내주세요' 줄을 뺀다."""
    W, H = REEL
    if p.get("style"):
        return _ref_layers(p)
    if p.get("share"):
        # 레퍼런스(kdh__on·goback_you) 그대로: 검은 바탕, 작은 고딕 한두 줄, 장식 없음
        f = ImageFont.truetype(str(SANS), 46)
        f.set_variation_by_name("Regular")
        lines = p["share"].split("\n")
        lh = int(46 * 1.75)
        m = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(m)
        y0 = int(H * 0.47 - lh * len(lines) / 2)
        for i, l in enumerate(lines):
            d.text((W / 2, y0 + i * lh), l, font=f, fill=255, anchor="ma")
        return [(m, (235, 235, 235))]
    blocks = []  # (마스크, 색)

    def block(lines, f, fill, gap):
        lh = int(f.size * 1.25)
        h = lh * len(lines) + gap * (len(lines) - 1)
        m = Image.new("L", (W, h + 10), 0)
        d = ImageDraw.Draw(m)
        for i, l in enumerate(lines):
            d.text((W / 2, i * (lh + gap)), l, font=f, fill=255, anchor="ma")
        blocks.append((m, fill))

    if p.get("title"):
        ts = 92 if len(p["title"]) < 9 else 72
        while ts > 40 and _han(p["title"], SERIF_XB, ts).getbbox(p["title"])[2] > 960:
            ts -= 2
        block([p["title"]], _han(p["title"], SERIF_XB, ts), (255, 255, 255), 0)
    if p.get("en"):
        en = p["en"].split("\n")
        en[0] = "“" + en[0]
        en[-1] = en[-1] + "”"
        block(en, font(ITALIC, 40), (150, 150, 150), 8)
    ko = p["ko"].split("\n")
    if p.get("en"):
        ko[0] = "“" + ko[0]
        ko[-1] = ko[-1] + "”"
    size = 54 if p.get("title") else 58
    while size > 36 and max(font(SERIF_B, size).getbbox(l)[2] for l in ko) > 960:
        size -= 2
    block(ko, font(SERIF_B, size), (240, 240, 240), 18)
    if p.get("by"):
        block([f"— {p['by']}"], _han(p["by"], SERIF, 32, "Regular"), (130, 130, 130), 0)

    gaps = [56] * (len(blocks) - 1)
    total = sum(m.size[1] for m, _ in blocks) + sum(gaps)
    y = int(H * 0.46 - total / 2)
    layers = []
    for i, (m, c) in enumerate(blocks):
        full = Image.new("L", (W, H), 0)
        full.paste(m, (0, y))
        layers.append((full, c))
        y += m.size[1] + (gaps[i] if i < len(gaps) else 0)
    brand = Image.new("L", (W, H), 0)
    ImageDraw.Draw(brand).text((W / 2, H - 330), "imaginereality", font=font(ITALIC, 30), fill=255, anchor="ma")
    layers.append((brand, (85, 85, 85)))
    return layers


def frame(p, share=True):
    from .paper import DRAW
    if p.get("style") in DRAW:   # 밝은 종이 화면 (손글씨 목록·댓글·엽서)
        return DRAW[p["style"]](p)
    W, H = REEL
    out = np.zeros((H, W, 3), np.float32)
    for m, c in _layers(p, share):
        a = np.asarray(m, np.float32)[..., None] / 255
        out = out * (1 - a) + np.array(c, np.float32) * a
    return Image.fromarray(out.astype(np.uint8))


# 곡마다 가장 센 구간에서 시작 (첫 소리부터 바로 치고 들어가게)
START = {"day-1": 14, "day-4": 20, "night-2": 10}


def pick_music(p):
    kind = p.get("music") or ("soft" if p.get("share") else "night" if p["slot"] == "night" else "day")
    tracks = sorted(MUSIC.glob(f"{kind}-*.mp3")) or sorted(MUSIC.glob("*.mp3"))
    return tracks[p["number"] % len(tracks)] if tracks else None


def render(p):
    """8초 MP4: 0.15초부터 글자가 빠르게 떠오르고 끝까지 유지, 음악은 처음부터 깔리고 끝에서 살짝 줄어든다."""
    W, H = REEL
    OUT.mkdir(exist_ok=True)
    path = OUT / f"{p['id']}.mp4"
    img = frame(p)
    img.save(OUT / f"{p['id']}-cover.jpg", quality=92)
    still = np.asarray(img, np.float32)
    seq = p.get("seq")  # 자막처럼 한 줄씩 넘어가는 형식 (valvey_film 원본 구성)
    if seq:
        STEP = 2.8
        cards = [np.asarray(frame({**p, "share": l, "seq": None}), np.float32) for l in seq]
        dur = STEP * len(cards) + 0.3
    else:
        dur = float(p.get("dur") or DUR)
    track = pick_music(p)
    audio = (["-ss", str(START.get(track.stem, 0)), "-i", str(track)] if track else
             ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"])
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           *audio, "-map", "0:v", "-map", "1:a", "-t", str(dur),
           "-af", f"loudnorm=I=-12:TP=-1.0:LRA=11,afade=t=in:d=0.05,afade=t=out:st={dur - 0.8}:d=0.8",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", str(path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        t = i / FPS
        if seq:
            j = min(int(t // STEP), len(cards) - 1)
            u = t - j * STEP
            k = 1.0 if j == 0 else min(u / 0.4, 1.0)
            if j < len(cards) - 1:
                k = min(k, max((STEP - u) / 0.3, 0.0))
            k = k * k * (3 - 2 * k)
            proc.stdin.write((cards[j] * k).astype(np.uint8).tobytes())
            continue
        # 첫 프레임부터 글자가 완전히 보인다 (검은 첫 화면은 바로 넘겨져서 시청 지속이 떨어짐)
        proc.stdin.write(still.astype(np.uint8).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg 실패")
    return path
