"""콘텐츠 라이브러리 v4 — 고전 명언 · 인물 명언 · 리스트 · 손글씨 편지.

원칙
- 고전(논어·맹자·도덕경·손자·순자·중용·대학·장자·사기·삼국지)은 원문이 공공 영역이라
  원문 뜻을 살려 직접 우리말로 옮겼다. 출처는 편명까지 적는다.
- 인물 명언은 agent/quotes.py 중 출처를 확인한 것(check=True)만 쓴다.
- 다른 계정 게시물을 그대로 베끼지 않는다. 형식(리스트·손글씨·책 페이지)만 따르고 문장은 새로 쓴다.
  (저작권 문제 + 인스타가 중복 콘텐츠의 노출을 줄이기 때문)
- 템플릿별 필드
    quote : text, en, author, author_en, source
    page  : text, source
    list  : title, items
    note  : text
    night : text, author, source   (밤 릴스)
"""
import re

from .quotes import QUOTES

# ───────────── 낮: quote (책 모서리) ─────────────
QUOTE = [
    dict(key="thoreau", text="꿈을 향해 당당히 나아가고\n상상한 삶을 살려 애쓰면\n뜻밖의 성공을 만난다.",
         en="If one advances confidently in the direction of his dreams,\nhe will meet with a success unexpected in common hours.",
         author="헨리 데이비드 소로", author_en="Henry David Thoreau", source="『월든』 맺음말 (1854)", tags=["#소로", "#월든"]),
    dict(key="einstein", text="상상력은\n지식보다 중요하다.",
         en="Imagination is more important than knowledge.",
         author="알베르트 아인슈타인", author_en="Albert Einstein", source="〈What Life Means to Einstein〉 인터뷰 (1929)", tags=["#아인슈타인"]),
    dict(key="seneca", text="우리는 현실보다\n상상 속에서\n더 자주 괴로워한다.",
         en="We suffer more often in imagination than in reality.",
         author="세네카", author_en="Seneca", source="『루킬리우스에게 보내는 편지』 13", tags=["#세네카", "#스토아"]),
    dict(key="aurelius", text="길을 막는 것이\n곧 길이 된다.",
         en="What stands in the way becomes the way.",
         author="마르쿠스 아우렐리우스", author_en="Marcus Aurelius", source="『명상록』 5권 20", tags=["#명상록", "#스토아"]),
    dict(key="confucius-enjoy", text="아는 사람은\n좋아하는 사람만 못하고\n좋아하는 사람은\n즐기는 사람만 못하다.",
         en="To know it is not as good as to love it;\nto love it is not as good as to delight in it.",
         author="공자", author_en="Confucius", source="논어 옹야편", tags=["#논어", "#공자"]),
    dict(key="laozi-self", text="남을 이기는 사람은\n힘이 있고\n자신을 이기는 사람은\n강하다.",
         en="He who conquers others is strong;\nhe who conquers himself is mighty.",
         author="노자", author_en="Laozi", source="도덕경 33장", tags=["#도덕경", "#노자"]),
    dict(key="xunzi-steps", text="반걸음이 쌓이지 않으면\n천 리에 이를 수 없다.",
         en="Without piling up small steps,\nno one reaches a thousand miles.",
         author="순자", author_en="Xunzi", source="순자 권학편", tags=["#순자"]),
    dict(key="sunzi-win", text="이기는 군대는\n먼저 이겨 놓고 싸우고\n지는 군대는\n싸우면서 이기려 한다.",
         en="The victorious win first, then go to war;\nthe defeated go to war, then seek to win.",
         author="손자", author_en="Sun Tzu", source="손자병법 군형편", tags=["#손자병법"]),
    dict(key="hill", text="마음이 그리고\n믿을 수 있는 것은\n무엇이든 이룰 수 있다.",
         en="Whatever the mind can conceive and believe, it can achieve.",
         author="나폴레온 힐", author_en="Napoleon Hill", source="『Think and Grow Rich』 (1937)", tags=["#나폴레온힐"]),
    dict(key="nietzsche-why", text="살아야 할 이유가 있는 사람은\n어떤 상황도\n견뎌낸다.",
         en="He who has a why to live can bear almost any how.",
         author="프리드리히 니체", author_en="Friedrich Nietzsche", source="『우상의 황혼』 잠언 12", tags=["#니체"]),
    dict(key="jobs-dots", text="앞을 보며\n점을 이을 수는 없다.\n지나고 나서야 이어진다.",
         en="You can't connect the dots looking forward;\nyou can only connect them looking backwards.",
         author="스티브 잡스", author_en="Steve Jobs", source="스탠퍼드대 졸업 연설 (2005)", tags=["#스티브잡스"]),
    dict(key="chensheng", text="제비와 참새가\n어찌 큰 기러기의\n뜻을 알겠는가.",
         en="How could a sparrow know the ambition of a great swan?",
         author="진승", author_en="Chen Sheng", source="사기 진섭세가", tags=["#사기", "#사마천"]),
    dict(key="jordan", text="나는 살면서 실패하고\n또 실패했다.\n그래서 성공했다.",
         en="I've failed over and over and over again in my life.\nAnd that is why I succeed.",
         author="마이클 조던", author_en="Michael Jordan", source="나이키 광고 〈Failure〉 (1997)", tags=["#마이클조던"]),
    dict(key="nietzsche-stronger", text="나를 죽이지 못하는 것은\n나를 더 강하게 만든다.",
         en="What does not kill me makes me stronger.",
         author="프리드리히 니체", author_en="Friedrich Nietzsche", source="『우상의 황혼』 잠언 8", tags=["#니체"]),
]

# ───────────── 낮: page (펼친 책) ─────────────
PAGE = [
    dict(key="mencius-well", text="아홉 길을 파고도\n샘이 나오지 않았다면\n그건 우물이 아니라\n버린 구덩이다.\n\n그만두는 순간\n지금까지가 다 사라진다.",
         source="맹자(진심 상)", tags=["#맹자"]),
    dict(key="mencius-heaven", text="하늘이 큰일을 맡기려는 사람에겐\n먼저 마음을 괴롭게 하고\n몸을 고단하게 하며\n하는 일마다 어긋나게 한다.\n\n참을성을 길러\n못 하던 일을 하게 하려고.",
         source="맹자(고자 하)", tags=["#맹자"]),
    dict(key="analects-mountain", text="산을 쌓다가\n흙 한 삼태기가 모자라\n멈췄다면\n\n멈춘 건\n나다.",
         source="논어(자한)", tags=["#논어", "#공자"]),
    dict(key="analects-line", text="힘이 모자란 사람은\n가다가 쓰러진다.\n\n그런데 너는\n가 보지도 않고\n스스로 선을 긋는구나.",
         source="논어(옹야)", tags=["#논어", "#공자"]),
    dict(key="zhongyong", text="남이 한 번에 하면\n나는 백 번 하고\n남이 열 번에 하면\n나는 천 번 한다.\n\n그러면 어리석어도 밝아지고\n약해도 반드시 강해진다.",
         source="중용(20장)", tags=["#중용"]),
    dict(key="xunzi-horse", text="천리마도 한 번 뛰어서는\n열 걸음을 못 가고\n둔한 말도 열흘을 달리면\n천 리를 간다.\n\n성과는\n멈추지 않는 데 있다.",
         source="순자(권학)", tags=["#순자"]),
    dict(key="zhuge-son", text="마음이 담백하지 않으면\n뜻을 밝힐 수 없고\n마음이 고요하지 않으면\n멀리 갈 수 없다.",
         source="제갈량, 「계자서」", tags=["#제갈량", "#삼국지"]),
    dict(key="liubei", text="악이 작다고 해서\n해서는 안 되고\n선이 작다고 해서\n하지 않아서도 안 된다.",
         source="유비의 유언, 『삼국지』 촉서", tags=["#유비", "#삼국지"]),
    dict(key="lumeng", text="선비는 사흘만 떨어져 있어도\n눈을 비비고 다시 봐야 한다.\n\n사흘이면 충분하다.\n사람이 달라지기에는.",
         source="『삼국지』 오서 여몽전", tags=["#괄목상대", "#삼국지"]),
    dict(key="caocao", text="늙은 천리마는\n마구간에 엎드려 있어도\n뜻은 천 리 밖에 있고\n\n열사는 나이가 들어도\n큰 뜻이 그치지 않는다.",
         source="조조, 「귀수수」", tags=["#조조", "#삼국지"]),
    dict(key="laozi-tree", text="아름드리 나무도\n털끝 같은 싹에서 자라고\n구층 누대도\n한 줌 흙에서 올라간다.",
         source="도덕경(64장)", tags=["#도덕경", "#노자"]),
    dict(key="daxue", text="진실로 하루를 새롭게 했다면\n날마다 새롭게 하고\n또 날마다 새롭게 하라.",
         source="대학(전 2장)", tags=["#대학", "#일신우일신"]),
    dict(key="analects-pine", text="날이 추워진 뒤에야\n소나무와 잣나무가\n늦게 시든다는 걸 안다.",
         source="논어(자한)", tags=["#논어", "#세한도"]),
    dict(key="zhuangzi", text="우물 안 개구리에게\n바다를 말할 수 없는 건\n사는 곳에\n갇혀 있기 때문이다.",
         source="장자(추수)", tags=["#장자"]),
]

# ───────────── 낮: list (형광펜 목록) ─────────────
LIST = [
    dict(key="list-analects", title="논어가 알려 주는\n흔들리지 않는 7문장",
         items=["모르면 모른다고 말해라", "잘못하고 안 고치는 게 진짜 잘못이다", "급하면 오히려 못 간다",
                "남 탓하기 전에 나부터 봐라", "세 사람이 걸으면 스승이 있다", "아는 사람은 즐기는 사람을 못 이긴다",
                "추워진 뒤에야 소나무가 보인다"], tags=["#논어", "#공자"]),
    dict(key="list-imagine", title="지갑에 넣어 두고 읽는\n상상을 현실로 만드는 7문장",
         items=["상상만 하면 꿈, 움직이면 계획이다", "오늘 한 걸음이 1년 뒤의 나다", "남들이 비웃는 건 아직 안 보여서다",
                "완벽한 때는 안 온다, 지금 해라", "원하는 장면을 매일 한 번 그려라", "결과는 늦게 와도 반드시 온다",
                "상상하고 행동해라, 현실로 돌아온다"], tags=["#상상의힘"]),
    dict(key="list-elders", title="인생 선배들이\n늦게 깨달은 7가지",
         items=["건강은 잃고 나서야 값을 안다", "돈보다 시간이 먼저 떨어진다", "걱정한 일은 대부분 안 일어난다",
                "남들은 생각보다 나에게 관심 없다", "미루면 일이 아니라 후회가 쌓인다", "좋은 사람 곁에 있으면 나도 좋아진다",
                "지금이 남은 날 중 가장 젊은 날이다"], tags=["#인생조언"]),
    dict(key="list-sunzi", title="손자병법에서 배우는\n이기는 사람의 6가지",
         items=["적을 알고 나를 알면 위태롭지 않다", "이겨 놓고 싸운다", "싸우지 않고 이기는 게 최고다",
                "바람처럼 빠르게, 산처럼 무겁게", "화난 채로 결정하지 않는다", "단단한 곳 말고 빈틈을 친다"], tags=["#손자병법"]),
    dict(key="list-shaken", title="흔들릴 때\n꺼내 읽는 6문장",
         items=["지금 힘든 건 올라가고 있어서다", "비교는 어제의 나와만 해라", "멈추지만 않으면 늦은 게 아니다",
                "하기 싫은 날엔 딱 10분만", "오늘 버틴 너, 충분히 잘했다", "끝까지 가는 사람이 결국 이긴다"], tags=["#위로글귀"]),
    dict(key="list-morning", title="잘되는 사람들의\n아침 습관 6가지",
         items=["눈 뜨자마자 휴대폰 보지 않기", "이불부터 개기", "물 한 잔 마시기", "오늘 할 일 딱 세 개만 적기",
                "10분이라도 몸 움직이기", "제일 하기 싫은 일부터 하기"], tags=["#아침습관", "#미라클모닝"]),
    dict(key="list-people", title="멀리해야 할\n사람 유형 6가지",
         items=["남 잘되는 걸 배 아파하는 사람", "말만 하고 움직이지 않는 사람", "내 꿈을 비웃는 사람",
                "없는 사람 험담하는 사람", "받기만 하고 줄 줄 모르는 사람", "만나고 나면 기운 빠지는 사람"], tags=["#인간관계"]),
    dict(key="list-mencius", title="맹자가 말한\n큰일 할 사람에게 오는 6가지",
         items=["마음이 먼저 괴롭다", "몸이 먼저 고단하다", "배고픔을 먼저 안다", "하는 일마다 꼬인다",
                "그래서 참을성이 자란다", "결국 못 하던 일을 하게 된다"], tags=["#맹자"]),
    dict(key="list-money", title="돈이 모이는 사람들의\n6가지 습관",
         items=["쓰기 전에 먼저 떼어 놓는다", "작은 돈을 우습게 보지 않는다", "남에게 보여 주려고 사지 않는다",
                "배우는 데는 아끼지 않는다", "빚으로 기분 내지 않는다", "시간을 돈처럼 쓴다"], tags=["#부자습관", "#재테크"]),
    dict(key="list-samguk", title="삼국지가 남긴\n인생 문장 6개",
         items=["사흘이면 사람이 달라진다 (여몽)", "작은 선도 해라 (유비)", "꾸미는 건 사람, 이루는 건 하늘",
                "늙어도 뜻은 천 리 밖에 (조조)", "인재는 세 번 찾아가 얻는다", "고요해야 멀리 간다 (제갈량)"], tags=["#삼국지", "#제갈량"]),
    dict(key="list-20s", title="20대에 알았으면\n좋았을 7가지",
         items=["꾸준함이 재능을 이긴다", "모두에게 사랑받을 필요 없다", "운동은 미래의 나에게 주는 돈이다",
                "책 한 권이 인생을 바꾼다", "혼자 있는 시간을 견뎌라", "실패는 기록이지 낙인이 아니다", "하고 싶으면 지금 해라"], tags=["#20대"]),
    dict(key="list-letgo", title="새해가 오기 전에\n버려야 할 6가지",
         items=["'내일부터'라는 말", "남과 비교하는 습관", "끝난 인연에 대한 미련", "해 보지도 않은 걱정",
                "나를 깎아내리는 말버릇", "침대 위 휴대폰"], tags=["#연말", "#새해준비"]),
    dict(key="list-newyear", title="새해에 하는\n나와의 약속 7가지",
         items=["하루 한 페이지라도 읽기", "일주일에 세 번은 땀 흘리기", "하고 싶은 말은 부드럽게 하기",
                "매일 감사한 일 하나 적기", "미루고 싶은 일부터 하기", "잘 자고 잘 먹기", "작년의 나보다 1%만 나아지기"], tags=["#새해다짐", "#새해목표"]),
    dict(key="list-laozi", title="도덕경이 알려 주는\n조용히 강해지는 법",
         items=["물처럼 낮은 곳으로 흘러라", "남을 이기면 힘, 나를 이기면 강함", "만족을 아는 사람이 부자다",
                "큰 그릇은 늦게 완성된다", "어려운 일은 쉬운 데서 시작된다", "천 리 길도 발밑에서 시작된다"], tags=["#도덕경", "#노자"]),
]

# ───────────── 낮: note (손글씨 노트) ─────────────
NOTE = [
    dict(key="hello-dec", text="안녕, 12월아.\n올해 못 다 한 건\n조금만 기다려 줘.\n남은 날은\n후회 없이 살게."),
    dict(key="tired", text="오늘 하루도\n애썼어.\n티 안 나도\n다 쌓이고 있어."),
    dict(key="just-do", text="잘하고 싶은 마음이\n클수록\n시작이 무거워져.\n\n그냥 해.\n잘하는 건 그다음이야."),
    dict(key="you-can", text="누가 뭐래도\n네가 상상한 그 모습,\n진짜 될 수 있어.\n오늘 한 걸음만\n걸어 보자."),
    dict(key="first-day", text="포기하고 싶은 날엔\n처음 시작한 날을\n떠올려 봐.\n그날의 너는\n지금의 너를\n믿었잖아."),
    dict(key="slow", text="괜찮아,\n늦어도 돼.\n\n멈추지만 마."),
    dict(key="year-end", text="올해도\n여기까지 온 나에게.\n\n고생했다.\n진짜로."),
    dict(key="bye-year", text="안녕, 올해야.\n많이 힘들었지만\n덕분에 단단해졌어.\n고마웠어."),
    dict(key="hello-jan", text="안녕, 1월아.\n이번 해엔\n상상만 하지 않고\n움직여 볼게.\n지켜봐 줘."),
    dict(key="own-time", text="남들 속도에\n맞추지 마.\n너는 너의 시간에\n피어날 거야."),
    dict(key="tomorrow", text="오늘 못 했으면\n내일 하면 돼.\n\n대신\n내일은 꼭 하자."),
    dict(key="anxious", text="불안한 건\n네가 진지해서야.\n대충 사는 사람은\n불안하지도 않아."),
    dict(key="compare", text="남의 하이라이트랑\n내 비하인드를\n비교하지 마.\n\n다들 안 보이는 데서\n울고 있어."),
    dict(key="rest", text="쉬는 것도\n가는 거야.\n\n오늘은 푹 자고\n내일 다시 걷자."),
    dict(key="proud", text="1년 전의 너는\n지금의 너를 보면\n분명 놀랄 거야.\n\n그러니까\n조금만 더."),
    dict(key="imagine-note", text="자기 전에\n원하는 내일을\n한 번만 그려봐.\n\n그리고 일어나서\n하나만 해."),
    dict(key="three-days", text="작심삼일이어도\n괜찮아.\n사흘마다\n다시 시작하면\n되니까."),
]

# 특정 날짜에 꼭 올릴 것 (그 외에는 템플릿 순서대로)
SPECIAL_DAY = {
    "2026-12-08": "thoreau",       # 첫 업로드: 계정 슬로건과 맞닿은 문장
    "2026-12-09": "hello-dec",
    "2026-12-24": "year-end",
    "2026-12-29": "list-letgo",
    "2026-12-31": "bye-year",
    "2027-01-01": "hello-jan",
    "2027-01-02": "list-newyear",
    "2027-01-05": "three-days",
}

# ───────────── 밤: 검정 릴스 ─────────────
CLASSIC_NIGHT = [
    dict(text="천 리 길도\n발밑 한 걸음에서\n시작된다.", author="노자", source="도덕경 64장"),
    dict(text="왕후장상의 씨가\n따로 있더냐.", author="진승", source="사기 진섭세가"),
    dict(text="뜻이 있는 사람은\n끝내 그 일을 이룬다.", author="광무제", source="후한서 경엄전"),
    dict(text="잘못하고도 고치지 않는 것,\n그것이 진짜 잘못이다.", author="공자", source="논어 위령공편"),
    dict(text="군자는 자기에게서 구하고\n소인은 남에게서 구한다.", author="공자", source="논어 위령공편"),
    dict(text="빨리 하려 하면\n이르지 못하고\n작은 이익을 보면\n큰일을 이루지 못한다.", author="공자", source="논어 자로편"),
    dict(text="스스로를 해치는 사람과는\n말할 수 없고\n스스로를 버리는 사람과는\n함께 일할 수 없다.", author="맹자", source="맹자 이루 상"),
    dict(text="사람은 반드시\n스스로를 업신여긴 뒤에\n남에게 업신여김을 당한다.", author="맹자", source="맹자 이루 상"),
    dict(text="일을 꾸미는 것은 사람이고\n이루는 것은 하늘이다.", author="제갈량", source="삼국지연의 103회"),
    dict(text="몸을 굽혀 온 힘을 다하고\n죽은 뒤에야 멈춘다.", author="제갈량", source="후출사표"),
    dict(text="적을 알고 나를 알면\n백 번 싸워도\n위태롭지 않다.", author="손자", source="손자병법 모공편"),
    dict(text="물은 만물을 이롭게 하면서도\n다투지 않는다.", author="노자", source="도덕경 8장"),
    dict(text="만족할 줄 아는 사람이\n부자다.", author="노자", source="도덕경 33장"),
    dict(text="큰 그릇은\n늦게 이루어진다.", author="노자", source="도덕경 41장"),
    dict(text="배우기만 하고 생각하지 않으면\n얻는 게 없고\n생각만 하고 배우지 않으면\n위태롭다.", author="공자", source="논어 위정편"),
    dict(text="덕은 외롭지 않다.\n반드시 이웃이 있다.", author="공자", source="논어 이인편"),
    dict(text="세 사람이 길을 가면\n그중에 반드시\n나의 스승이 있다.", author="공자", source="논어 술이편"),
    dict(text="어진 이를 보면\n같아지기를 생각하고\n그렇지 못한 이를 보면\n속으로 나를 돌아본다.", author="공자", source="논어 이인편"),
    dict(text="아침에 도를 들으면\n저녁에 죽어도 좋다.", author="공자", source="논어 이인편"),
    dict(text="멀리 내다보지 않으면\n반드시\n가까운 근심이 생긴다.", author="공자", source="논어 위령공편"),
    dict(text="하늘의 때는\n땅의 이로움만 못하고\n땅의 이로움은\n사람의 화합만 못하다.", author="맹자", source="맹자 공손추 하"),
    dict(text="책을 전부 믿을 거라면\n책이 없는 것이 낫다.", author="맹자", source="맹자 진심 하"),
    dict(text="푸른색은 쪽에서 나왔지만\n쪽보다 더 푸르다.", author="순자", source="순자 권학편"),
    dict(text="작은 물줄기가 모이지 않으면\n강과 바다를 이룰 수 없다.", author="순자", source="순자 권학편"),
    dict(text="아는 것을 안다 하고\n모르는 것을 모른다 하는 것,\n그것이 아는 것이다.", author="공자", source="논어 위정편"),
    dict(text="근심 속에서 살고\n안락 속에서 죽는다.", author="맹자", source="맹자 고자 하"),
]

BRAND_NIGHT = [
    dict(text="상상하고 행동해라.\n\n현실로\n돌아올 것이다."),
    dict(text="머릿속에만 있으면\n상상이고\n\n오늘 하나라도 하면\n시작이다."),
    dict(text="아무도 안 믿어 줘도\n괜찮다.\n\n결과가 대신\n말해 줄 테니까."),
    dict(text="오늘 버틴 너는\n어제의 너보다\n분명히 강하다."),
]


# 낮 quote 템플릿에서 이미 쓰는 인물 명언은 밤에서 뺀다 (조던 실패, 나폴레온 힐, 잡스 점 잇기)
_DAY_DUP = {("마이클 조던", "나이키"), ("나폴레온 힐", "Think"), ("스티브 잡스", "점을")}


def _figure_nights():
    out = []
    for q in QUOTES:
        if any(p == q["person"] and (w in q["source"] or w in q["ko"]) for p, w in _DAY_DUP):
            continue
        if not q.get("check"):
            continue
        text = "\n".join(l for l in q["ko"].split("\n"))
        src = re.sub(r"\s*[(（][^)）]*[\u4e00-\u9fff][^)）]*[)）]", "", q["source"].split(" — ")[0])
        src = re.sub(r"[\u4e00-\u9fff]+", "", src).strip()
        out.append(dict(text=text, author=q["person"], source=src))
    return out


def night_items():
    """고전 · 인물 · 브랜드 문장을 섞어서 순서를 만든다 (고전 → 인물 → 고전 → 인물 … 6번째마다 브랜드)."""
    classic, figure, brand = list(CLASSIC_NIGHT), _figure_nights(), list(BRAND_NIGHT)
    out, i = [], 0
    while classic or figure or brand:
        if i % 7 == 6 and brand:
            out.append(brand.pop(0))
        elif i % 2 == 0 and classic:
            out.append(classic.pop(0))
        elif figure:
            out.append(figure.pop(0))
        elif classic:
            out.append(classic.pop(0))
        else:
            out.append(brand.pop(0))
        i += 1
    for n, it in enumerate(out):
        it.setdefault("key", f"night-{n}")
    return out


DAY_POOLS = {"quote": QUOTE, "page": PAGE, "list": LIST, "note": NOTE}
