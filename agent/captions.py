"""캡션: 카드 글 → 출처 → 운영자 한마디(memo) → 한 줄 권유 → 해시태그.

사람이 직접 운영하는 계정처럼 보이게:
- 영어 슬로건·핸들 반복, 이모지 나열 같은 '봇 냄새'는 뺀다.
- memo 는 운영자가 독자에게 건네는 1~3줄 반말. 카드 글을 반복하지 말고 오늘 장면에 붙인다.
- 해시태그는 8개 안팎만.
"""
import hashlib

CTA_DAY = [
    "필요한 날 다시 꺼내 보게 저장해 둬.",
    "이 문장이 생각나는 사람이 있다면 보내 줘.",
    "오늘 하루, 이 문장 하나만 들고 가자.",
    "마음에 남은 줄이 있다면 댓글로 알려 줘.",
]
CTA_NOON = [
    "까먹기 전에 저장해 두고 하나씩 해 봐.",
    "이거 같이 하고 싶은 사람 태그해 줘.",
    "몇 번이 제일 와닿았는지 댓글로 알려 줘.",
    "저장해 두고 일주일 뒤에 몇 개 했는지 체크해 보자.",
]
CTA_NIGHT = [
    "지친 날 다시 보고 싶으면 저장해 둬.",
    "오늘 유난히 힘들었을 누군가에게 보내 줘.",
    "오늘 하루 어땠는지, 편하게 한 줄 남겨 줘.",
    "잘 자. 내일 아침에 또 올게.",
]

TAGS_BASE = ["#좋은글", "#글귀", "#오늘의문장", "#상상의힘"]
TAGS = {
    "quote": ["#명언", "#인생명언"],
    "page": ["#고전", "#책속의한줄"],
    "list": ["#저장각", "#인생조언"],
    "hook": ["#저장각", "#성공습관", "#자기계발"],
    "note": ["#위로", "#위로글귀"],
    "night": ["#밤에읽는글", "#위로"],
}


def _pick(options, key):
    return options[int(hashlib.md5(key.encode()).hexdigest(), 16) % len(options)]


def _cite(who, src):
    if who and src:
        if src.startswith(who + " "):          # "맹자", "맹자 이루 상" → 『맹자』 이루 상
            return f"— 『{who}』{src[len(who):]}"
        return f"— {who}, {src}"
    return f"— {who or src}" if (who or src) else ""


def body(post):
    if post["template"] in ("list", "hook"):
        return post["title"].replace("\n", " ") + "\n\n" + "\n".join(f"{i + 1}. {t}" for i, t in enumerate(post["items"]))
    s = post["text"]
    if post.get("en"):
        s += "\n\n" + post["en"].replace("\n", " ")
    c = _cite(post.get("author"), post.get("source"))
    return s + ("\n\n" + c if c else "")


def build_caption(post, cfg):
    if post.get("template") == "black":
        from .blackreel import caption
        return caption(post)
    night = post["slot"] == "night"
    parts = [body(post)]
    if post.get("memo"):
        parts.append(post["memo"].strip())
    cta = CTA_NIGHT if night else CTA_NOON if post["slot"] == "noon" else CTA_DAY
    parts.append(_pick(cta, post["id"]))
    tags = TAGS_BASE + TAGS.get(post["template"], []) + post.get("tags", [])
    if post.get("author") and not post.get("tags"):
        tags.append("#" + post["author"].replace(" ", ""))
    seen, uniq = set(), []
    for t in tags:
        if t not in seen:
            seen.add(t); uniq.append(t)
    parts.append(" ".join(uniq[:9]))
    return "\n\n".join(parts)
