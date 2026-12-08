"""캡션: 본문(카드와 같은 글) → 출처 → 저장·공유 유도 한 줄 → 슬로건 → 해시태그."""
import hashlib

CTA_DAY = [
    "🔖 다시 꺼내 보려면 저장\n📤 이 말이 필요한 사람에게 공유",
    "🔖 저장해 두고 흔들릴 때 한 번 더\n📤 생각나는 사람 한 명에게 보내 줘",
    "💬 마음에 남은 문장 번호를 댓글로\n🔖 저장해 두기",
    "📤 같이 읽고 싶은 사람 태그\n🔖 저장해 두면 필요할 때 보인다",
]
CTA_NIGHT = [
    "🔖 잠들기 전에 다시 보려면 저장\n📤 오늘 힘들었을 사람에게 보내 줘",
    "💬 오늘 하루 버틴 나에게 한마디\n🔖 저장해 두기",
    "📤 말로 못 한 응원, 이 글로 대신\n🔖 저장",
    "🔖 내일 아침에 다시 보려면 저장\n📤 공유해서 같이 버티기",
]

TAGS_BASE = ["#명언", "#좋은글", "#글귀", "#동기부여", "#오늘의명언", "#자기계발", "#상상의힘", "#imaginereality"]
TAGS = {
    "quote": ["#명언모음", "#인생명언", "#영어명언"],
    "page": ["#고전", "#고전명언", "#책속의한줄"],
    "list": ["#좋은글귀", "#인생조언", "#저장각"],
    "note": ["#위로", "#위로글귀", "#감성글귀"],
    "night": ["#밤에읽는글", "#새벽감성", "#명언릴스"],
}


def _pick(options, key):
    return options[int(hashlib.md5(key.encode()).hexdigest(), 16) % len(options)]


def body(post):
    if post["template"] == "list":
        return post["title"].replace("\n", " ") + "\n\n" + "\n".join(f"{i + 1}. {t}" for i, t in enumerate(post["items"]))
    s = post["text"]
    if post.get("en"):
        s += "\n\n" + post["en"].replace("\n", " ")
    who = post.get("author")
    src = post.get("source")
    if who and src:
        s += f"\n\n— {who}, {src}"
    elif who:
        s += f"\n\n— {who}"
    elif src:
        s += f"\n\n— {src}"
    return s


def build_caption(post, cfg):
    cta = _pick(CTA_NIGHT if post["slot"] == "night" else CTA_DAY, post["id"])
    tags = TAGS_BASE + TAGS.get(post["template"], []) + post.get("tags", [])
    if post.get("author") and post["template"] == "night":
        tags.append("#" + post["author"].replace(" ", ""))
    seen, uniq = set(), []
    for t in tags:
        if t not in seen:
            seen.add(t); uniq.append(t)
    return f"{body(post)}\n\n{cta}\n\n{cfg['slogan_ko']}\n{cfg['slogan_en']}\n{cfg['handle']}\n\n{' '.join(uniq[:20])}"
