"""레퍼런스 계정에서 실제로 반응이 컸던 문구 원문 (2026-12-14 수집).

숫자는 수집 당시 좋아요(또는 조회수) / 공유. 반응 큰 순서대로 먼저 쓴다.
- joongsim.mind (3.5만): 검은 화면, 영어 이탤릭 + 한글 번역
- eligo.ku: 검은 화면 한글 문구 (조회수 기준)
- one_line.mindset: 검은 화면 짧은 한 줄
- 공유형: kdh__on(4만), goback_you(19.8만), 인스타 검색 '생각나는 사람에게 보내주세요'
"""

# 명언형 (오전·저녁 기본) — 반응 순
QUOTES = [
    # ── 공유 3천 회 이상 (2026-12-14 공유 수 확인) — 공유 많은 순 ──
    dict(en="Dream as if you'll live forever,\nBe desperate as if today is your last.", ko="영원히 살 것처럼 꿈꾸고,\n오늘이 마지막인 것처럼 간절하라."),  # joongsim 공유 2.3만
    dict(en="You can't change the beginning,\nBut you can change the ending.", ko="시작은 바꿀 수 없지만,\n결말은 바꿀 수 있다."),  # joongsim 공유 2.3만
    dict(en="For a heavenly day,\nEndure this hellish day.", ko="천국 같은 그날을 위하여,\n지옥 같은 오늘을 버텨내라."),  # joongsim 공유 1.7만
    dict(en="The greatest talent is\nto stand up again.", ko="가장 큰 재능은\n다시 일어서는 것이다."),  # joongsim 공유 1.1만
    dict(ko="모든 게 무너지는 순간에도\n끝까지 믿는 마음이 있다는 건,\n이미 충분히 강한 사람이라는 증거이다."),  # sixmeal.kr(3.5만) 공유 1만
    dict(ko="언제까지 조연으로 살 거냐.\n망설임은 길고\n행동은 짧다.\n들어가기 전이 지옥이지\n들어가면 별 거 아니다."),  # sixmeal.kr 공유 7931
    dict(en="Do not try to outdo others,\nBeat me.", ko="남을 이기려 하지 말고,\n나를 이겨라."),  # joongsim 공유 6786
    dict(en="When you feel like quitting,\nremember why you started.", ko="포기하고 싶을 때,\n시작했던 그 순간의 간절함을 기억하라."),  # joongsim 공유 5667
    dict(en="To the day the ones you once looked up to,\nStand right across from you.", ko="네가 동경하던 존재와,\n마주 설 그날을 위하여."),  # joongsim 공유 5276
    dict(en="The thing you want most is,\nwaiting where you fear most.", ko="네가 가장 두려워하는 그곳에,\n네가 가장 원하는 게 있다."),  # joongsim 공유 5272
    dict(title="일단 저장해 놓고 힘들 때마다 다시 보세요", ko="어차피 잘될 거였다면,\n왜 그리 두려워했을까"),  # hyunsight 공유 4435
    dict(ko="대운이 들어오기 전\n가장 큰 징조는 불행의 연속이다.\n잘 버티고 헤쳐나간다면\n반드시 행운이 있을 것이다."),  # sixmeal.kr 공유 4379
    dict(ko="주말 밤 여자들만 쫓지말고\n너의 일에 성과를 내어\n모두가 너에게 오게 만들어라."),  # sixmeal.kr 공유 4050
    dict(title="기적의 '4단어'", en="I do it anyways.", ko="그냥, 무조건 한다."),  # action.proof 공유 3528
    dict(title="너가 진것 같아?", ko="지는것같아도 지는것이 아니다\n포기하지 마라"),  # growing.mind.az 공유 3191
    dict(title="결국해내는 남자의마인드셋", ko="거울 보고 어깨 펴라.\n씻고, 다듬고, 향수 뿌리고, 밖으로 나가라.\n세상은 징징대는 남자의 사정 따위 봐주지 않는다.\n하지만 묵묵히 버티는 남자에겐 반드시 기회를 준다."),  # arde.male 공유 3098
    # ── 이하 12/14 1차 수집분 (좋아요·조회수 순) ──
    dict(en="You can't change the beginning,\nBut you can change the ending.", ko="시작은 바꿀 수 없지만,\n결말은 바꿀 수 있다."),  # joongsim 6.4만 / 공유 2.3만
    dict(ko="네 가문에서\n너 같은 아이가 나오기를\n너의 조상들이 하나같이 기다렸다."),  # eligo 조회 21.7만
    dict(en="Dream as if you'll live forever,\nBe desperate as if today is your last.", ko="영원히 살 것처럼 꿈꾸고,\n오늘이 마지막인 것처럼 간절하라."),  # 3.6만
    dict(en="The greatest talent is\nto stand up again.", ko="가장 큰 재능은\n다시 일어서는 것이다."),  # 3.5만
    dict(title="粉骨碎身 (분골쇄신)", ko="뼈를 가루 내고 몸을 부숴 뜻을 이룬다."),  # eligo 조회 17.9만
    dict(title="난 해낸다", ko="안 된다고 하는 사람이 많을수록 기어코 해내고\n말겠다는 결심은 더 굳세져야 한다.", by="故정주영 회장"),  # eligo 조회 10만
    dict(en="Do not try to outdo others,\nBeat me.", ko="남을 이기려 하지 말고,\n나를 이겨라."),  # 9557
    dict(en="To the day the ones you once looked up to,\nStand right across from you.", ko="네가 동경하던 존재와,\n마주 설 그날을 위하여."),  # 8960
    dict(en="The thing you want most is,\nwaiting where you fear most.", ko="네가 가장 두려워하는 그곳에,\n네가 가장 원하는 게 있다."),  # 8030
    dict(en="When you feel like quitting,\nremember why you started.", ko="포기하고 싶을 때,\n시작했던 그 순간의 간절함을 기억하라."),  # 6306
    dict(en="As long as you don't give up on dreams,\nEven my dreams won't give up on you.", ko="네가 꿈을 포기하지 않는 한,\n꿈도 너를 포기하지 않는다."),  # 4919
    dict(en="Hardships often prepare ordinary people\nfor an extraordinary destiny.", ko="고난은 종종 평범한 사람을\n비범한 운명으로 이끈다."),  # eligo 조회 4735
    dict(ko="그들은 내 날개를 자르려 했다\n근데 나는 그때 처음으로 알았다\n내게 날개가 있다는 걸"),  # eligo 조회 4771
    dict(ko="나는 반드시 이긴다\n지금이 아니라도\n죽기 전에 반드시 이긴다"),  # eligo 조회 4317
    dict(title="변화가 두렵다고?", ko="변화를 두려워하는 순간\n도태는 시작된다.", by="故이병철 회장"),  # eligo 조회 4237
    dict(en="A today stronger than yesterday,\nThat is my only goal.", ko="어제보다 강해진 오늘,\n그것이 내 유일한 목표다."),  # 4159
    dict(en="To every days that tried to break me,\nI will answer, in the end, with results.", ko="나를 무너뜨리려던 모든 날들에게,\n끝내 결과로 답하겠다."),  # 4068
    dict(en="Because my longing is greater than my fear,\nI will never give up.", ko="두려움보다 간절함이 컸기에,\n결코 포기하지 않겠다."),  # 3427
    dict(en="Hold an impossible dream in your heart,\ngive everything in this very moment.", ko="가슴속에는 불가능한 꿈을 품고,\n지금 이 순간에 치열하라."),  # 3426
    dict(en="Do not wish for less pain,\nWish for more strength.", ko="고통이 줄어들길 바라지 말고,\n내가 더 강해지길 바라라."),  # 3216
    dict(en="If it scares you,\nit's worth doing.", ko="겁이 난다면,\n해볼 만한 가치가 있다."),  # 3026
    dict(en="Yesterday is history,\nand today is the day to make history.", ko="어제는 역사가 되었고,\n오늘은 역사를 쓸 수 있는 날이다."),  # 2687
    dict(en="I can't change the beginning,\nbut Start now and change the ending.", ko="과거로 돌아가 시작을 바꿀 수는 없지만,\n지금 시작하여 결말을 바꿀 수 있다."),  # 2469
    dict(en="I swear,\ntrying to give meaning to today's pain.", ko="맹세한다,\n오늘의 고통에 의미를 만들겠다고."),  # 2349
    dict(en="No matter how long it takes,\nI will make it happen in the end.", ko="시간이 얼마나 걸리든 상관없다,\n결국 이뤄 내겠다."),  # 2215
    dict(en="If you are afraid of this path,\nMove forward, carrying your fears.", ko="네가 가는 길이 두렵다면,\n두려움을 안은 채로 나아가라."),  # 1676
    dict(en="Don't limit your challenges,\nChallenge your limits.", ko="네 도전에 한계를 두지 말고,\n네 한계에 끊임없이 도전하라."),  # 1447
    dict(en="It's supposed to be hard,\nThat's what makes it great.", ko="힘든 것이 당연하다,\n그래서 더 위대한 것이다."),  # 1118
    dict(en="Courage is, in any situation,\nIt is to move forward.", ko="용기란 어떠한 상황에서도,\n앞으로 나아가는 것이다."),  # 1103
    dict(en="Sometimes the smallest step,\nEnds up being the biggest change.", ko="때로는 가장 작은 한 걸음이,\n결국 가장 큰 변화가 된다."),  # 1086
    dict(en="Rather than turn back with regret,\nI will pour out everything and fall.", ko="후회를 안고 돌아서느니,\n내 전부를 쏟고 쓰러지겠다."),
    dict(en="To quit,\nYou've endured too much.", ko="너는 그만두기엔,\n너무 많은 걸 견뎌왔다."),
    dict(en="I swear,\nI won't collapse again for the same reason.", ko="맹세한다,\n다시는 같은 이유로 무너지지 않겠다고."),
    dict(en="I'll give it my all,\nSo that there is no regret.", ko="내 전부를 걸겠다,\n후회가 남지 않도록."),
    dict(en="Today is not all of me,\nBut today builds all of me.", ko="오늘은 내 전부가 아니다,\n그러나 오늘이 내 전부를 만든다."),
    dict(en="Prepare quietly and,\nprove yourself overwhelmingly.", ko="조용히 준비하고,\n압도적으로 증명하라."),
    dict(en="You only live once,\nGive it your all.", ko="한 번뿐인 인생이다,\n네 전부를 걸어라."),
    dict(en="So desperate, I couldn't give up.\nSo certain, I couldn't stop.", ko="그토록 간절했기에 포기할 수 없었고,\n그토록 믿었기에 멈출 수 없었다."),
    dict(en="Only you can make you quit,\nOnly you can make you go on.", ko="너를 포기하게 만들 수 있는 건 너뿐이고,\n너를 계속하게 만들 수 있는 것도 너뿐이다."),
    dict(en="Don't compare your beginning\nto someone else's middle.", ko="네 시작을 남의 중간과 비교하지 마라."),
    dict(en="Effort is,\nthe greatest talent everyone is given.", ko="노력이란,\n누구에게나 주어진 가장 큰 재능이다."),
    dict(en="Stop when you're done,\nNot when you're tired.", ko="지쳤을 때가 아니라,\n끝났을 때 멈춰라."),
    dict(en="Do not pray that life will become easier,\nPray that you become stronger.", ko="삶이 쉬워지길 기도하지 마라,\n네가 더 강해지길 기도하라."),
    dict(en="I can't promise the win,\nI promise I'll go the distance.", ko="결과는 약속할 수 없다,\n하지만 끝까지 가는 건 약속한다."),
    dict(en="Endure the darkest silence,\nProve it with a thunderous victory.", ko="가장 어두운 침묵을 견뎌라,\n천둥 같은 승리로 증명하라."),
    dict(en="Be humble as if you've lost everything,\nBe bold as if you've got nothing to lose.", ko="모든 걸 잃은 것처럼 겸손하고,\n잃을 게 없는 것처럼 담대하라."),
    dict(en="Fall as many times as you must,\nRise once again.", ko="몇 번을 넘어져도,\n또 한 번 일어나라."),
    dict(ko="아직 안끝났다\n여기까지 어떻게 왔는지를\n절대 잊지마라"),  # eligo
    # one_line.mindset — 짧은 한 줄
    dict(title="백절불굴 (百折不屈)", ko="백 번 꺾여도 굴하지 않는다."),
    dict(ko="지금 죽는다 치고 네 삶을 한번 평가해라."),
    dict(ko="편안함은 꿈을 죽인다."),
    dict(ko="억울하면 강해져라."),
    dict(ko="만약 네가\n1년 전의 너와 싸운다면 이길 자신이 있는가?"),
    dict(ko="포기하고 싶을 때가\n성공에 가장 가까운 순간이다."),
    dict(ko="진지하게 6개월 동안 뭐했냐?"),
    dict(ko="너가 이미 이긴 싸움이다,\n주저하지 마라."),
    dict(ko="도망칠 곳을 없애라."),
    dict(ko="후회 없이 살아라,\n나는 오늘도 전부를 건다."),
    dict(ko="네가 안 하면 누가 하나."),
    dict(ko="평범함에 안주하는 순간, 가능성은 멈춘다."),
    dict(ko="반복, 노력, 성공."),
    dict(ko="네가 졌다면 노력이 부족한 거다."),
    dict(ko="말보단 행동으로 옮겨라."),
    dict(ko="외로워 마라."),
    dict(ko="흔들리지 마라."),
    dict(ko="나에겐 불가능이란 없다."),
    dict(ko="아무도 못 하는 것:\n하루 동안 할 수 있는 최선을 다하는 것."),
    dict(ko="안 되면 될 때까지."),
    dict(ko="바뀌어라.\n너가 너조차 알아보지 못할 만큼"),
    dict(ko="하기 싫으면 그냥 하라.\n하고 싶다면 제대로 하라."),
    dict(ko="실패를 극도로 싫어하라."),
    dict(ko="안 되면 되게 하라."),
    dict(ko="과거는 과거다,\n현재에 집중하라."),
    dict(ko="무너지면 다시 쌓으면 된다."),
    dict(ko="머리가 안 되면 몸을 써라."),
    dict(ko="최고의 복수는 성공이다."),
]

# 공유형 (수·일 저녁) — 날짜별. 원문 그대로, 캡션도 원문 한 줄.
SHARE = {
    "2026-12-16": "올해가 끝나기 전에\n가장 고마웠던 사람에게\n이 글을 꼭 보내주세요.",  # goback_you 1.3만 / 공유 907
    "2026-12-20": "나 진짜 너 사랑하나 봐.",  # kdh__on 23만 / 공유 3.2만
    "2026-12-23": "크리스마스에 할 거 없어?\n그럼 나랑 같이 보낼래?",  # kdh__on 3738 / 365
    "2026-12-27": "2026년이 가기 전\n가장 먼저 떠오르는 사람에게\n이 게시글을 보내주세요.",
    "2026-12-30": "올 한 해 가장 많이 생각났던 사람에게\n이 게시물을 보내주세요.",
    "2027-01-03": "2027년에도 잘 부탁해.",  # kdh__on
    "2027-01-06": "너가 정말 보고 싶다.",  # kdh__on 13.4만 / 공유 2만
    "2027-01-10": "나 정말 너 많이 좋아하는 거 같아.",  # kdh__on 897 / 132
    "2027-01-13": "언제나 사랑해.",  # 1804 / 174
    "2027-01-17": "정말 좋아하는 사람에게\n이 게시물을 보내주세요.",
    "2027-01-20": "좋아한다고 해주면 안 돼?",  # goback_you 4467 / 212
    "2027-01-24": "너 때문에 오늘이 특별해.",
    "2027-01-27": "너와 함께라서 행복해.",
    "2027-01-31": "세상에서 제일 좋아해.",
}

# 같은 문구가 두 번 들어가지 않게 (위 공유 순 목록이 우선)
_seen = set()
QUOTES = [q for q in QUOTES if not (q["ko"] in _seen or _seen.add(q["ko"]))]

# 특별편: 자막처럼 한 줄씩 넘어가는 형식. 표지·캡션은 원본 캡션.
SPECIAL = {
    # valvey_film 공유 2만 / 좋아요 5.1만 — "올 한해 소중한 사람한테 이걸 전해주세요"
    "2026-12-24-night": dict(
        share="올 한해 소중한 사람한테\n이걸 전해주세요",
        seq=["올해는 많은 일이 있었어", "좋은 일도 나쁜 일도 있었는데", "하지만 지금까지 열심히 일한 당신에게",
             "잘 견뎌냈다 말하고 싶어", "자신을 자랑스러워할 수 있다고 생각해", "수고했어", "잘했어", "고마워 잘 쉬어"],
    ),
}


# ════════════════════════════════════════════════════════════════════
# 12/17부터: 조회수 10만 이상 릴스만 그대로 (2026-12-16 수집, 사용자 지시
# "10만-20만 이상 터진 컨텐츠 그대로 카피 — 문구·문장·음악·업로드시간 싹다").
# 화면 글자·캡션은 원본 그대로. 원본 업로드 시각이 낮(11~17시)이면 DAY10, 저녁이면 NIGHT10.
# 음악: 원본은 인스타 음악(아래 song). API 로는 인스타 음악을 붙일 수 없어서
#       같은 결의 자체 음원을 쓴다 — 권동현 계열은 피아노(soft), 엘리고·심지는 펑크(night).
# ════════════════════════════════════════════════════════════════════
_K = dict(style="kdh", dur=9, music="soft")
_KL = dict(style="kdh_l", dur=9, music="soft")
_E = dict(style="eligo", dur=7, music="night", cap="#규율 #정신력 #동기부여 #마인드셋")
_EC = dict(style="eligo_c", dur=7, music="night", cap="#규율 #정신력 #동기부여 #마인드셋")
_S = dict(style="simji", dur=12, music="night", cap="당신의 마음에 불씨를 키워드리겠습니다.\n.\n.\n#동기부여 #명언 #자기계발")

NIGHT10 = [  # 원본 저녁·밤 업로드 → 21:00
    dict(_K, text="너의 첫사랑을 소설로 쓴다면\n\n첫 줄은 뭐라고 적을 거야?",
         cap="만약 당신의 첫사랑을 소설로 쓴다면 첫 문장은 어떻게 적으실 건가요?\n#사랑 #이별 #연애 #추천 #fyp",
         src="kdh__on DcqYL5OJiCZ 조회 107.7만 · 20:15 · emptiness - here with me (electric guitar)"),
    dict(_E, text="가장 불쌍한 인생은 배운 대로만 사는 인생이다\n\n-故이건희 회장",
         src="eligo.ku DXbxO24AUCa 조회 43만 · 21:26 · 오리지널 오디오"),
    dict(_K, text="너의 인생을 소설로 쓴다면\n\n그 책의 첫 줄은 뭐라고 적고 싶어?",
         cap="여러분의 인생 소설, 첫 문장은 어떤 글일까요?\n지금 떠오르는 문장을 댓글로 남겨주세요 📖\n#추천 #사랑 #글 #책 #fyp",
         src="kdh__on DcYh4vzpUzh 조회 41.9만 · 21:52 · 송희채 - 미련을 적은 종이"),
    dict(_KL, text="라일락 (Lilac)\n\n\n꽃말은 첫사랑.\n\n\n처음이라서 서툴렀고 더 오래 기억에 남는 사람에게\n전하고 싶은 꽃이라고 합니다.",
         cap="라일락(Lilac)\n#라일락 #꽃말 #추천 #fyp #사랑",
         src="kdh__on DcqRx54pkBS 조회 34.5만 · 19:17 · 문문 - 결혼"),
    dict(_KL, text="해바라기 (Sunflower)\n\n\n꽃말은 당신만을 바라봅니다.\n\n\n좋아하는 사람에게 전하고 싶은 꽃이라고 합니다.",
         cap="해바라기(Sunflower)🌻\n#해바라기 #꽃 #꽃말 #추천 #fyp",
         src="kdh__on DcqlDsoTCsl 조회 31.1만 · 22:06 · 기석 - 리시안셔스"),
    dict(_S, text="적군이 만 명이라 한들,\n물러서지 않는다\n\n~ 『 척준경 拓俊京 』",
         src="simji.mind DdoBTJMTJ1M 조회 30.2만 · 18:46 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_EC, text="누가 리더인지 모를 만큼\n너의 팀을 강하게 만들어라",
         src="eligo.ku DYFUQIih8je 조회 26.6만 · 00:41 · The xx - Intro"),
    dict(_K, text="나 진짜 너 사랑하나 봐.", cap="나 진짜 너 사랑하나 봐.\n#사랑 #추천 #fyp",
         src="kdh__on 좋아요 23만 / 공유 3.2만"),
    dict(_EC, text="이봐, 해봤어?\n\n\n-故정주영 회장",
         src="eligo.ku DXZYRloASL5 조회 17.4만 · 23:09 · 오리지널 오디오"),
    dict(_K, text="너가 정말 보고 싶다.", cap="너가 정말 보고 싶다.\n#사랑 #추천 #fyp",
         src="kdh__on 좋아요 13.4만 / 공유 2만"),
    dict(_K, text="당신의 가장 행복했던 날을 소설로 쓴다면\n\n첫 문장은 무엇인가요?",
         cap="행복\n#행복 #사랑 #사랑글귀 #추천 #fyp",
         src="kdh__on DciompZpfvm 조회 12.1만 · 20:04 · Moisés Nieto - Sky Clearing Up & Time With Family"),
    dict(_KL, text="물망초 (Forget-me-not)\n\n\n꽃말은 나를 잊지 마세요.\n\n\n오랫동안 기억하고 싶은 사람에게 전하고 싶은\n꽃입니다.",
         cap="물망초(Forget-me-not)\n#물망초 #꽃말 #연애 #추천 #fyp",
         src="kdh__on Dcviv-7TTlS 조회 10.3만 · 20:21 · The Black Skirts - EVERYTHING"),
]

DAY10 = [  # 원본 낮 업로드 → 12:30
    dict(_K, text="2025년 12월 31일로 돌아간다면\n\n나에게 무슨 말을 해주고 싶나요?",
         cap="2025년 12월 31일\n#위로 #감성 #추천 #06 #fyp",
         src="kdh__on DfjDqrvp01w 조회 32.1만 · 13:33 · 기석 - 리시안셔스"),
    dict(_KL, text="은방울꽃 (Lily of the Valley)\n\n\n꽃말은 다시 찾은 행복.\n\n\n다시 행복해지고 싶은 사람에게 전하고 싶은\n꽃이라고 합니다.",
         cap="은방울꽃(Lily of the Valley)\n#은방울꽃 #꽃말 #추천 #fyp #사랑",
         src="kdh__on DcpolP-pjV- 조회 25만 · 13:18 · DANIEL - 은방울"),
    dict(_S, text="자신이 없다\n질 자신이.\n\n~ 『 이세돌 』",
         src="simji.mind DeIu1TSzbCs 조회 24.7만 · 11:41 · DYGO, Mxng0 - FUNK INFERNAL"),
    dict(_EC, text="네 가문에서\n너 같은 아이가 나오기를\n너의 조상들이 하나같이 기다렸다.",
         src="eligo.ku DX9ZSeuhAr7 조회 21.7만"),
    dict(_EC, text="# 粉骨碎身 (분골쇄신)\n\n뼈를 가루 내고 몸을 부숴 뜻을 이룬다.",
         src="eligo.ku DXnbXCWkp4P 조회 17.9만"),
    dict(_K, text="가장 좋아하는 영화는 무엇인가요?",
         cap="당신이 가장 좋아하는 영화를 알려주세요!\n#영화 #영화추천 #사랑 #추천 #fyp",
         src="kdh__on Dcpw5T3pc6_ 조회 17.7만 · 14:30 · RADWIMPS - Dream Lantern"),
    dict(_K, text="평생 한 사람의 음악만 들어야 한다면?",
         cap="음.. 너무 어려운데\n#노래 #추천 #노래추천 #평생 #fyp",
         src="kdh__on DcX0D6lJi7r 조회 12.9만 · 15:12 · She & Him - I Thought I Saw Your Face Today"),
    dict(_S, text="# 광기\n적당히 해서 될 거였으면,\n시작도 안했다.",
         src="simji.mind DdlNdxgxlyb 조회 12.8만 · 16:34 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_S, text="나는 막는다.\n그게 뭐든지\n\n~ 『 김민재 』",
         src="simji.mind DeYP_z5zbLP 조회 10.2만 · 12:18 · DYGO, Mxng0 - FUNK INFERNAL"),
    dict(_E, text="# 난 해낸다\n\n안 된다고 하는 사람이 많을수록 기어코 해내고\n말겠다는 결심은 더 굳세져야 한다.\n\n-故정주영 회장",
         src="eligo.ku DXlaS62gQZR 조회 10만 · 15:18 · TKandz, CXSPER - NOW OR NEVER"),
]

# ── 12/17 추가 수집 (조회 10만+, 원본 그대로) ──
_A = dict(style="areum", dur=9, music="soft")
_ACAP = "\n\n🔥 @imaginereality.mind 팔로우하고, 함께 성장해요.\n\n#인생글귀 #인생명언 #응원글귀 #힘나는글 #짧은글귀긴여운"

NIGHT10 += [
    dict(_K, text="당신의 인생을 바꾼 애니 명대사\n\n딱 하나만 꼽는다면?",
         cap="여러분의 인생을 바꾼 최애 애니 명대사가 있다면 댓글로 들려주세요 💬\n\n#애니 #애니추천 #애니메이션 #사진 #영상",
         src="kdh__on DcOAKqyJIAJ 조회 64.4만 · 19:44 · (원본은 하늘 영상 배경)"),
    dict(_A, text="단 한 번뿐인 삶을 위해\n내가 가진 모든 것을 던져보자던 그날의 다짐은\n평생 가슴에 남아 삶의 길잡이가 되어줄 것이다.\n\n-서울대학교 합격생",
         cap="단 한 번뿐인 삶을 위해." + _ACAP,
         src="areum_motivation DGN86ryy6xt 조회 75.5만 · 공유 1.5만 · 23:45 · Em Beihold - Numb Little Bug (slowed)"),
    dict(_KL, text="안개꽃 (Baby's Breath)\n\n\n꽃말은 영원한 사랑.\n\n\n변하지 않는 마음을 전하고 싶을 때\n어울리는 꽃입니다.",
         cap="안개꽃(Baby’s Breath)\n\n#안개꽃 #꽃말 #추천 #사랑해 #fyp",
         src="kdh__on Dc-8PDOTU2j 조회 41.2만 · 19:54 · how r u - need some rest"),
    dict(_EC, text="적당히는 없다\n진짜 이걸 생각으로 시작했다",
         src="eligo.ku DXRficqgem4 조회 11.7만 · 21:39"),
]

DAY10 += [
    dict(_A, text="^ <인생에서 중요한 선택을 앞두고 있는 사람들에게>\n여기가 좋아서 있는 게 아니라\n저기로 가기가 두려워서 여기 있는 것이라면\n반드시 저기로 가야 한다.",
         dur=12, cap="인생에서 중요한 선택을 앞두고 있는 사람들에게" + _ACAP,
         src="areum_motivation DFw0jgkSXnA 조회 38.4만 · 16:15"),
    dict(_S, text="배가 열두 척뿐이라 해도,\n나는 아직 지지 않았다.\n\n~ 『 이순신 장군 』",
         src="simji.mind DdISmWKBWIA 조회 15.8만 · 11:02"),
    dict(_S, text="세상이 나를 작게 보고 있다면,\n그 눈앞에서 크게 일어서 주겠다\n\n~ 『 제천대성 齊天大聖 』",
         src="simji.mind DcsBmpFhRSw 조회 15.8만 · 11:34"),
    dict(_S, text="천 개의 손이 나를 끌어내린다 해도,\n나는 한 뼘씩 다시 기어오른다\n\n~ 『 제천대성 齊天大聖 』",
         src="simji.mind DdGAvmXx5yf 조회 12.9만 · 13:47"),
]


# ── 12/20 추가 수집: dokjon1 (팔로워 적은데 30만 터짐, 공유 3~4천) ──
_D = dict(style="dokjon", dur=8, music="night")
_DSIG = "@imaginereality.mind"

NIGHT10 += [
    dict(_D, text="기호지세\n[ 騎 虎 之 勢 ]\n\n호랑이 등에 올라탄 뒤에는\n겁이 난다고 마음대로 내려설 수 없다.\n어떤 선택은 시작한 순간 각오가 된다.",
         cap="겁이 나는 순간부터가, 진짜 승부다.\n\n기호지세 [騎虎之勢]\n騎 말 탈 기 · 虎 범 호 · 之 갈 지 · 勢 형세 세\n\n어떤 선택은\n결심하는 순간보다\n중간에 흔들릴 때 더 많은 용기를 요구한다.\n\n그때 돌아서지 않는 사람이\n끝내 자기 선택을 자기 것으로 만든다.\n\n물러서고 싶은 순간 다시 꺼내 보세요.\n매일 한 문장, 다시 해낼 마음을.\n" + _DSIG + "\n\n#기호지세 #승부 #투지 #동기부여",
         src="dokjon1 DfKAUhzzcBC 조회 30.5만 · 공유 4007 · 20:03 · HIMXEL - Faster Boy"),
    dict(_D, text="용행호보\n[ 龍 行 虎 步 ]\n\n용처럼 나아가고 호랑이처럼 걷는다.\n목적지는 크게 보고 걸음은 무겁게 두며,\n자기 길 위에서 기세를 잃지 않는다.", dur=9,
         cap="큰 사람은 급하게 자신을 증명하지 않는다.\n\n용행호보 [龍行虎步]\n龍 용 룡 · 行 다닐 행 · 虎 범 호 · 步 걸음 보\n\n멀리 볼수록 걸음은 더 무거워지고,\n뜻이 클수록 움직임은 더 신중해진다.\n\n서두르지 않아도 된다.\n내가 가야 할 방향이 분명하다면\n한 걸음에도 기세는 드러난다.\n\n큰 뜻을 품고 걷고 있다면 저장해 두세요.\n매일 한 문장, 다시 해낼 마음을.\n" + _DSIG + "\n\n#용행호보 #기세 #야망 #마인드셋",
         src="dokjon1 DfZayLBhGU7 조회 22.6만 · 공유 4237 · 19:43 · ZAYN - Dusk Till Dawn"),
]

DAY10 += [
    dict(_D, text="급하다고 아무 손이나 잡지 않겠다.\n외롭다고 아무 곁이나 택하지 않겠다.\n늦어진다고 가고 싶지도 않은 곳을\n내 목적지라 부르지 않겠다.", dur=12,
         cap="조급할수록 내 기준부터 버리게 된다.\n\n평소라면 거절했을 제안에 마음이 흔들리고,\n맞지 않는 관계에도 이유를 붙인다.\n당장의 불안을 덜고 싶어서\n오래 지켜온 마음을 뒤로 미루는 것이다.\n\n선택하기 전에 한 번은 물어라.\n마음이 편안한 날에도\n나는 이것을 원했을까.\n\n선택이 흔들리는 날, 다시 꺼내 보세요.\n\n매일 한 문장, 다시 해낼 마음을.\n" + _DSIG,
         src="dokjon1 DebiolwhrW1 조회 17.8만 · 공유 2915 · 18:58 · Ashriver - Gangsta's Paradise"),
    dict(_D, text="집념\n[ 執 念 ]\n\n재능은 어디서 시작할지를 정하고\n집념은 어디서 끝날지를 정한다.", dur=7,
         cap="출발선은 고를 수 없어도,\n결승선은 내가 고를 수 있다.\n\n집념 [執念]\n執 잡을 집 · 念 생각 념\n\n누구는 남들보다 앞에서 출발한다.\n타고난 몸, 타고난 머리, 타고난 환경.\n그건 억울해도 어쩔 수 없다.\n\n하지만 어디서 멈출지는\n누구도 대신 정해주지 않는다.\n\n먼저 출발한 사람이\n먼저 그만두는 경우도\n생각보다 많다.\n\n다시 꺼내볼 수 있게 저장해 두세요.\n매일 한 문장, 다시 해낼 마음을.\n" + _DSIG + "\n\n#집념 #재능 #마인드셋 #동기부여",
         src="dokjon1 DeWVn9BvNGM 조회 11만 · 공유 3465 · 18:28 · bxkq - LUZ ROJA (Slowed)"),
    dict(_A, text="새벽에 일어나서 운동도 하고 공부를 하고\n사람들을 사귀면서\n최대한으로 노력하고 있는데도\n인생에서 좋은 일이 전혀 일어나지 않는다고\n말하는 사람을 여태껏 나는 본 적이 없다.\n-앤드류 매트슈, 세계적인 동기부여 전문가", dur=12,
         cap="핑계 대지 말자.\n핑계는 핑계일 뿐이다." + _ACAP,
         src="areum_motivation DHA6T0ohvgV 조회 17.2만 · 공유 3155 · 18:44 · 작곡하는 경영학도 - Waltz for the ..."),
]


def _views(q):
    """src 의 '조회 N만' / '좋아요 N만' 으로 정렬용 숫자."""
    import re
    m = re.search(r"(?:조회|좋아요) ([\d.]+)만", q["src"])
    return float(m.group(1)) if m else 0


NIGHT10.sort(key=_views, reverse=True)
DAY10.sort(key=_views, reverse=True)


# ── 12/21 추가 수집: belxo.kr (검은 화면 작은 명조, 『인물』, 공유 1~5만) ──
# 캡션은 원본 첫 문단 그대로, 상품(각인 팔찌) 홍보 줄만 뺐다.
_B = dict(style="belxo", dur=9, music="night")
_BF = "팔로우하시면 더딜지는 몰라도 확실하게\n당신의 마인드셋에 변화를 드리겠습니다."
_BT = "\n\n팔로우하고 자극 받고 가세요.\n@imaginereality.mind"
NIGHT10 += [
    dict(_B, text="신들이 내 자리를 허락하지 않는다면\n기꺼이 신과 대적하면 그뿐이다.\n\n『제천대성 齊天大聖』", dur=8,
         cap="천명이 나를 거부한다면，\n기꺼이 나의 천명을 세우겠다.😈" + _BT,
         src="belxo.kr DcQZSm3u9hO 조회 267.4만 · 공유 5.2만 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_B, text="나를 막으려거든\n관우[關羽]와 장비[張飛]를 세우거라.\n그래도 내가 보인다면 성문을 닫고 하늘에 빌어라.\n\n『여포 呂布』", dur=10,
         cap="천명 『天命』이 나를 거부한다면，\n그 위에 나의 천명 『天命』을 세우겠다. 😈" + _BT,
         src="belxo.kr DciboYxuJCR 조회 158.9만 · 공유 3.1만 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_B, text="때로는 포기할 줄 아는 것이 지혜라 하던가.\n그렇다면 나는 평생 어리석겠다.\n\n『관우 關羽』", dur=10,
         cap="내 갑옷이 보인다면， 성문을 닫고 하늘에 기도해라.😈" + _BT,
         src="belxo.kr DcvShxouxXR 조회 141.6만 · 공유 5.4만 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_B, text="천명[天命]이 나를 거부한다면,\n결코 따르지 않고 나의 천명을 세우겠다.\n\n『제천대성 齊天大聖』", dur=10,
         cap=_BF + _BT,
         src="belxo.kr DcS-1hGOyVQ 조회 111.9만 · 공유 2.2만 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_B, text="옥황이 막으면 천상계를,\n염라가 막으면 저승을 뒤엎겠다.\n신군[神君]이 막아선들 꺾으면 그뿐이다.\n\n『제천대성 齊天大聖』", dur=8,
         cap="오래 기억될 수 있게 특별한 형태로 남겨두었습니다.\n\n" + _BF + _BT,
         src="belxo.kr DcVjp22uyoO 조회 97.5만 · 공유 2만 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
]
DAY10 += [
    dict(_B, text="세상이 나를 지옥으로 밀어 넣는다면,\n기꺼이 그곳에서 왕이 되어 돌아오겠다.\n\n『하데스』", dur=8,
         cap=_BF + _BT,
         src="belxo.kr DcN38jvO0i9 조회 29.6만 · slxughter - fragment (slowed)"),
    dict(_B, text="거센 폭풍이 나를 막는다면,\n기꺼이 돛을 펼쳐 더 빠르게 가겠다.\n\n『영화 오디세우스』", dur=8,
         cap="오래 기억될 수 있게 특별한 형태로 남겨두었습니다.\n\n" + _BF + _BT,
         src="belxo.kr DcLPiRqOxZQ 조회 25.9만 · 공유 4086 · bxkq - LUZ ROJA (Slowed)"),
    dict(_B, text="날 막는 화살이 하늘을 가린다면,\n기꺼이 그 어둠 속에서 싸우겠다.\n\n『스파르타 300』", dur=7,
         cap=_BF + _BT,
         src="belxo.kr Db5NMuZuo1x 조회 16만 · bxkq - LUZ ROJA (Slowed)"),
    dict(_B, text="품은 뜻은 하나였고 정해둔 끝 또한 하나였다.\n필히 집중했고 감히 흔들리지 않았으니\n결과는 필연[必然]이다.\n\n일념통천\n[ 一 念 通 天 ]", dur=10,
         cap=_BF + _BT,
         src="belxo.kr Dcf0d20uKbe 조회 11.9만 · 공유 1566 · 1HXSX, wnorg17 - REVENGE (Super Slowed)"),
    dict(_B, text="천외천\n[ 天 外 天 ]\n\n하늘[天]이 나를 부정한다면\n그 하늘 위에 나의 하늘을 세우겠다.", dur=10,
         cap=_BF + _BT,
         src="belxo.kr Dc73-MeO-1n 조회 11.4만 · 공유 3976 · gef7est, Plur - GODMODE"),
]
NIGHT10.sort(key=_views, reverse=True)
DAY10.sort(key=_views, reverse=True)
