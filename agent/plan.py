"""월별 콘텐츠 기획 → content/plans/YYYY-MM.json

- 낮(이미지): 템플릿 quote → page → list → note 순서로 돈다. 글은 agent/library.py 에서 차례로 꺼낸다.
  SPECIAL_DAY 에 있는 날짜는 그 글을 먼저 쓴다 (12월 첫날 인사, 연말, 새해 등).
- 밤(이미지): 검정 배경 명조 카드 "잠들기 전, 한 문장". 고전 → 인물 → … 섞인 순서(library.night_items).
- 라이브러리가 바닥나면(2월 이후) Claude 가 같은 형식으로 새 글을 기획한다. 그 글은 check=False 로
  표시해서 사람이 출처를 한 번 확인하게 한다.
"""
import calendar
import datetime as dt
import json
from pathlib import Path

from pydantic import BaseModel

from . import library as lib
from .hooks import HOOK_START, noon_items

NOON = "noon" in json.loads((Path(__file__).resolve().parent.parent / "config.json").read_text(encoding="utf-8"))["slots"]
from .captions import build_caption
from .design import DAY_TEMPLATES

ROOT = Path(__file__).resolve().parent.parent
PLANS = ROOT / "content" / "plans"
START = dt.date(2026, 12, 8)          # 12/8 = 첫 업로드(테스트, 낮 1개). 12/9 부터 하루 2개.
FIRST_NIGHT = dt.date(2026, 12, 9)


def load_cfg():
    return json.loads((ROOT / "config.json").read_text(encoding="utf-8"))


def _library_schedule():
    """라이브러리로 채울 수 있는 데까지 날짜별 (낮, 밤) 글을 정한다. 결정적(항상 같은 결과)."""
    pools = {t: list(v) for t, v in lib.DAY_POOLS.items()}
    by_key = {it["key"]: (t, it) for t, v in lib.DAY_POOLS.items() for it in v}
    special = {d: by_key[k] for d, k in lib.SPECIAL_DAY.items()}
    for t, it in special.values():
        pools[t].remove(it)
    day, night = {}, {}
    d, k = START, 0   # k = 템플릿 순서 포인터 (특별한 날엔 멈춤)
    while True:
        ds = d.isoformat()
        if ds in special:
            t, it = special[ds]
        else:
            order = DAY_TEMPLATES[k % 4:] + DAY_TEMPLATES[:k % 4]
            t = next((x for x in order if pools[x]), None)
            if t is None:
                break
            it = pools[t].pop(0)
            k += 1
        day[ds] = dict(it, template=t)
        d += dt.timedelta(days=1)
    d = FIRST_NIGHT
    for it in lib.night_items():
        night[d.isoformat()] = dict(it, template="night")
        d += dt.timedelta(days=1)
    return day, night


def _number(date: dt.date, slot: str) -> int:
    """게시 순번 (12/8 1개, 12/9부터 하루 2개: 아침 08시 · 저녁 19시)."""
    if date == START:
        return 1
    if slot == "late":   # 음악이 날마다 바뀌도록 하루에 1씩 오른다
        return (date - FIRST_NIGHT).days
    return (date - FIRST_NIGHT).days * 2 + (2 if slot == "day" else 3)


def _post(date: dt.date, slot: str, item: dict, cfg, check=True):
    p = {
        "id": f"{date.isoformat()}-{slot}",
        "number": _number(date, slot),
        "date": date.isoformat(),
        "slot": slot,
        "time_kst": cfg["slots"][slot]["time"],
        "format": "image",
        "check": check,
        **item,
    }
    p["caption"] = build_caption(p, cfg)
    return p


# ---- Claude 로 새 달 기획 (라이브러리 소진 후) ----
class DayItem(BaseModel):
    day: int
    text: str              # quote/page/note 본문 (\n 줄바꿈). list 면 빈 문자열
    en: str                # quote 만: 영어 원문/번역. 나머지 빈 문자열
    author: str            # quote 만: 인물/저자 한글
    author_en: str
    source: str            # quote/page: 책·편명·연설·연도
    title: str             # list 만 (2줄, \n)
    items: list[str]       # list 만 (6~7개)
    memo: str              # 캡션에 붙는 운영자 한마디 (반말 1~3줄)


class NightItem(BaseModel):
    day: int
    text: str
    author: str            # 계정 자체 문장이면 빈 문자열
    source: str
    memo: str


class NoonItem(BaseModel):
    day: int
    title: str             # 후킹 제목 2줄(\n), 한 줄 11자 안팎
    items: list[str]       # 정확히 5개, 각 18자 이하
    memo: str


class MonthPlan(BaseModel):
    days: list[DayItem]
    noons: list[NoonItem] = []
    nights: list[NightItem]


def _used_texts():
    out = []
    for f in sorted(PLANS.glob("*.json")):
        for p in json.loads(f.read_text(encoding="utf-8"))["posts"]:
            out.append((p.get("title") or p.get("text") or "").replace("\n", " "))
    return out[-160:]


def generate_with_claude(year, month, cfg, start_day=1):
    import anthropic

    n = calendar.monthrange(year, month)[1]
    k0 = (dt.date(year, month, start_day) - START).days
    want = {d: DAY_TEMPLATES[(k0 + i) % 4] for i, d in enumerate(range(start_day, n + 1))}
    guide = (ROOT / "content" / "COPY_GUIDE.md").read_text(encoding="utf-8")
    prompt = f"""너는 인스타그램 동기부여 계정 {cfg['handle']} 의 에디터다. 슬로건: "{cfg['slogan_ko']}"
{year}년 {month}월 {start_day}일~{n}일, 하루 2개(아침 08시, 저녁 19시 이미지)를 기획하라.
아침 = 하루를 여는 문장(등 떠미는 사람), 저녁 = 하루를 닫는 한 문장(옆에 앉아 주는 사람).
noons 는 빈 목록으로 둔다.

[낮] 날짜별 템플릿이 정해져 있다: {', '.join(f'{d}일={t}' for d, t in want.items())}
- quote: 짧은 명언. text=한국어(2~3줄, 한 줄 17자 이하), en=영어 원문(서양 인물) 또는 영어 번역(동양 고전), author/author_en/source 필수.
- page: 고전(논어·맹자·도덕경·순자·중용·대학·장자·손자병법·사기·삼국지·채근담·명심보감 등) 한 구절을 우리말로 옮긴 글.
  4~7줄, 한 줄 17자 이하, 빈 줄로 호흡. source=책(편명).
- list: title(2줄, \\n 구분) + items 6~7개(각 18자 이하). 저장하고 싶어지는 생활 지혜·고전 정리·습관 목록.
- note: 손글씨 편지. 반말 위로/응원, 4~6줄, 한 줄 10자 이하.
해당 템플릿이 아닌 필드는 빈 문자열/빈 목록.
[점심] 후킹 제목 리스트. title 은 '무조건·절대·실패하지 않는·성공·인생이 바뀌는' 같은 후킹 단어로
2줄(\n, 한 줄 11자 안팎) 예: "실패하지 않는\n긍정적인 태도 5가지". items 는 정확히 5개(각 18자 이하),
제목은 세게, 내용은 과장 없이 오늘 바로 해 볼 수 있는 것. 지어낸 통계(상위 1% 등)·지어낸 인용 금지.
아침 list 템플릿·다른 점심 리스트와 주제가 겹치지 않게. 요일(월요일·금요일 밤·주말)과 시즌에 맞춰라.
[밤] 검정 배경 카드 문장. 고전 명언, 실존 인물 명언, 계정 자체 문장(author 빈 문자열)을 섞는다. 2~5줄, 한 줄 16자 이하.

[memo] 모든 글에 캡션용 '운영자 한마디'를 붙인다. 실제 사람이 쓰는 반말 1~3줄(줄마다 
).
카드 글을 되풀이하지 말고 요일·계절·그날의 장면에 붙여라. 지어낸 개인 경험담, 이모지, 광고 톤 금지.

반드시 지킬 것
- 인물·고전 문장은 실제로 존재하고 출처(책·편명·연설·연도)를 댈 수 있는 것만. 엉뚱한 사람에게 붙은 명언 금지.
- 다른 SNS 계정의 문장을 그대로 베끼지 말고 새로 써라.
- 이미 쓴 문장과 겹치지 마라.

<카피가이드>
{guide}
</카피가이드>

이미 쓴 문장:
{chr(10).join('- ' + q for q in _used_texts())}
"""
    client = anthropic.Anthropic()
    resp = client.messages.parse(
        model=cfg.get("claude_model", "claude-opus-5-5"),
        max_tokens=32000,
        output_config={"effort": "medium"},
        messages=[{"role": "user", "content": prompt}],
        output_format=MonthPlan,
    )
    if resp.stop_reason == "refusal" or resp.parsed_output is None:
        raise RuntimeError(f"Claude 기획 실패: stop_reason={resp.stop_reason}")
    days = {x.day: x for x in resp.parsed_output.days}
    nights = {x.day: x for x in resp.parsed_output.nights}
    noons = {x.day: x for x in resp.parsed_output.noons}
    missing = [d for d in want if d not in days or d not in nights or (NOON and d not in noons)]
    if missing:
        raise RuntimeError(f"Claude 기획에 빠진 날짜: {missing}")
    out = {}
    for d, t in want.items():
        x, y = days[d], nights[d]
        if t == "list":
            di = dict(title=x.title, items=x.items)
        elif t == "quote":
            di = dict(text=x.text, en=x.en, author=x.author, author_en=x.author_en, source=x.source)
        elif t == "page":
            di = dict(text=x.text, source=x.source)
        else:
            di = dict(text=x.text)
        z = noons.get(d)
        out[d] = {"day": dict(di, template=t, memo=x.memo, key=f"ai-{year}{month:02d}{d:02d}d"),
                  "noon": z and dict(title=z.title, items=z.items, memo=z.memo, template="hook",
                                     key=f"ai-{year}{month:02d}{d:02d}l"),
                  "night": dict(text=y.text, author=y.author or None, source=y.source or None, template="night",
                                memo=y.memo, key=f"ai-{year}{month:02d}{d:02d}n")}
    return out


# ---- 12/26부터: 하루 3개, 터진 형식 순환 (API 키 필요 없음) ----
ROTATE_FROM = dt.date(2026, 12, 26)
LATE_FROM = dt.date(2027, 1, 1)   # 이날부터 하루 4개
# 같은 날 같은 형식이 겹치지 않게 3일 주기로 돈다. 밤에는 가장 잘 터진 형식을 둔다.
# 2027-01-01 조정: 조회가 늘 140 안팎이던 낮에는 밝은 종이 화면 3종, 가장 잘 터진 흰 띠 글(3.2만·7,270)은 밤에 더 자주.
PATTERN = {
    "day": ["memo", "comment", "letter"],
    "eve": ["question", "orig", "decl"],
    "night": ["band", "idiom", "band"],
    "late": ["warm", "warm", "warm"],   # 22:30 감성 글 (develop4, 2027-01-01 추가)
}
_SKIP_ORIG = ("Dc-8PDOTU2j", "DcqRx54pkBS", "DcqlDsoTCsl", "Dcviv-7TTlS")  # 꽃말: 동기부여가 아니고 우리 계정에서 233회로 부진


SOURCES = ["develop", "develop2", "develop3", "develop4"]   # 새 문구 파일. 더 만들면 여기에 이름을 추가한다


def key_of(p):
    """같은 글인지 가리는 열쇠. 사자성어는 풀이가 달라도 이름이 같으면 같은 글로 본다."""
    import re
    t = p.get("text") or " ".join(filter(None, (p.get("title"), p.get("ko") or "".join(p.get("items") or []))))
    m = re.match(r"(?:\^ )?([가-힣]{2,7})\n\[", t)
    return m.group(1) if m else re.sub(r"[^0-9a-zA-Z가-힣]", "", t)


def _pools():
    import importlib
    from . import viral
    pools = {k: [] for k in ("orig", "question", "idiom", "band", "decl", "memo", "comment", "letter", "warm")}
    for name in SOURCES:
        m = importlib.import_module("agent." + name)
        for k, v in (("question", "QUESTIONS"), ("idiom", "IDIOMS"), ("band", "BANDS"), ("decl", "DECLS")):
            pools[k] += getattr(m, v, [])
        for k, v in getattr(m, "EXTRA", {}).items():   # 종이 화면 3종 (develop3)
            pools[k] += v
    for q in viral.NIGHT10 + viral.DAY10:
        if any(k in q["src"] for k in _SKIP_ORIG) or "사랑하나 봐" in q["text"] or "보고 싶다" in q["text"] or "2025년" in q["text"]:
            continue
        pools["question" if q["style"] == "kdh" else "orig"].append(q)
    return pools


def _used(posts=None):
    """지금까지 계획에 넣은 모든 글의 열쇠."""
    if posts is None:
        posts = [p for f in sorted(PLANS.glob("*.json")) for p in json.loads(f.read_text(encoding="utf-8"))["posts"]]
    return {key_of(p) for p in posts}


def unused():
    """아직 한 번도 안 쓴 글 (형식별)."""
    u = _used()
    return {k: [q for q in v if key_of(q) not in u] for k, v in _pools().items()}


def stock(today: dt.date):
    """(오늘 이후 짜 둔 마지막 날, 비어 있는 자리 없이 이어지는 날 수, 안 쓴 문구 수)"""
    n, d, slots = 0, today + dt.timedelta(days=1), list(load_cfg()["slots"])
    while all(find_post(d.isoformat(), s) for s in slots):
        n, d = n + 1, d + dt.timedelta(days=1)
    return d - dt.timedelta(days=1), n, sum(len(v) for v in unused().values())


def swap_if_repeated(post, log):
    """이미 발행한 글과 같으면 안 쓴 글로 바꾼다. 남은 글이 없으면 None (같은 글은 절대 다시 올리지 않는다)."""
    done = _used([p for i in log if i != post["id"] and (p := find_post(i[:10], i[11:]))])
    if key_of(post) not in done:
        return post
    f = PLANS / f"{post['date'][:7]}.json"
    data = json.loads(f.read_text(encoding="utf-8"))
    data["posts"] = [p for p in data["posts"] if p["id"] != post["id"]]
    f.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    d = dt.date.fromisoformat(post["date"])
    rotate(d.year, d.month, start=d)
    return find_post(post["date"], post["slot"])


def rotate(year: int, month: int, start: dt.date | None = None, replace_from: str | None = None):
    """비어 있는 자리를 한 번도 안 쓴 글로만 채운다. 이미 있는 글은 그대로 두고, 새 글이 모자라면 자리를 비워 둔다.
    replace_from='YYYY-MM-DD-slot' 이면 그 자리부터는 새로 짠다."""
    from .develop import DATED
    cfg, pools = load_cfg(), _pools()
    order = list(cfg["slots"])
    key = lambda p: (p["date"], order.index(p["slot"]) if p["slot"] in order else 0)
    out = PLANS / f"{year:04d}-{month:02d}.json"
    posts = json.loads(out.read_text(encoding="utf-8"))["posts"] if out.exists() else []
    if replace_from:
        lim = (replace_from[:10], order.index(replace_from[11:]))
        posts = [p for p in posts if key(p) < lim]
        out.write_text(json.dumps({"month": out.stem, "posts": posts}, ensure_ascii=False, indent=2), encoding="utf-8")
    have = {p["id"] for p in posts}
    left, short = unused(), []

    def pick(kind, taken):
        # 정해진 형식 → 그날 아직 안 나온 형식 중 많이 남은 것 → 아무거나 많이 남은 것
        rest = sorted((k for k in left if left[k] and (k != "warm" or kind == "warm")), key=lambda k: (k in taken, -len(left[k])))
        k = kind if left[kind] else (rest[0] if rest else None)
        return left[k].pop(0) if k else None

    for d in range(1, calendar.monthrange(year, month)[1] + 1):
        date = dt.date(year, month, d)
        if date < (start or ROTATE_FROM):
            continue
        n = (date - ROTATE_FROM).days
        for slot in order:
            pid = f"{date.isoformat()}-{slot}"
            if pid in have or (replace_from and (date.isoformat(), order.index(slot)) < lim):
                continue
            if slot == "late" and date < LATE_FROM:
                continue
            kind = PATTERN[slot][n % 3]
            if kind == "mix":
                kind = ("orig", "question")[n // 3 % 2]
            taken = {p.get("kind", "orig") for p in posts if p["date"] == date.isoformat()}
            item = DATED.get(pid) or pick(kind, taken)
            if not item:
                short.append(pid)
                continue
            posts.append(_post(date, slot, dict(item, format="reel", template="black", ko=item["text"]), cfg))
    if short:
        print(f"⚠️ 새 문구가 모자라 {len(short)}자리를 비워 둠: {short[0]} ~ {short[-1]}")
    posts.sort(key=key)
    out.write_text(json.dumps({"month": out.stem, "posts": posts}, ensure_ascii=False, indent=2), encoding="utf-8")
    return out, posts


def build_month(year: int, month: int, start_day: int = 1, use_claude: bool = True):
    if (year, month) >= (2026, 12):   # 이미 짜 둔 일정은 덮어쓰지 않고 빈자리만 채운다
        return rotate(year, month, start=max(ROTATE_FROM, dt.date(year, month, start_day)))
    cfg = load_cfg()
    day_lib, night_lib = _library_schedule()
    noon_lib = noon_items()
    n = calendar.monthrange(year, month)[1]
    posts, ai = [], None
    for d in range(start_day, n + 1):
        date = dt.date(year, month, d)
        if date < START:
            continue
        ds = date.isoformat()
        for slot, src in (("day", day_lib), ("noon", noon_lib), ("night", night_lib)):
            if slot == "night" and date < FIRST_NIGHT:
                continue
            if slot not in cfg["slots"] or (slot == "noon" and date < HOOK_START):
                continue
            if ds in src:
                posts.append(_post(date, slot, src[ds], cfg))
                continue
            if ai is None:
                if not use_claude:
                    raise RuntimeError(f"{ds} {slot}: 라이브러리 소진 (Claude 사용 꺼짐)")
                ai = generate_with_claude(year, month, cfg, start_day=d)
            posts.append(_post(date, slot, ai[d][slot], cfg, check=False))
    PLANS.mkdir(parents=True, exist_ok=True)
    out = PLANS / f"{year:04d}-{month:02d}.json"
    out.write_text(json.dumps({"month": f"{year:04d}-{month:02d}", "posts": posts}, ensure_ascii=False, indent=2), encoding="utf-8")
    return out, posts


def find_post(date: str, slot: str):
    f = PLANS / f"{date[:7]}.json"
    if not f.exists():
        return None
    for p in json.loads(f.read_text(encoding="utf-8"))["posts"]:
        if p["date"] == date and p["slot"] == slot:
            return p
    return None
