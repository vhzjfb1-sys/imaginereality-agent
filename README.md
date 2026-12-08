# @imaginereality.mind 인스타 자동 성장 에이전트

> 상상하고 행동해라. 현실로 돌아올 것이다.
> Imagine it. Act on it. It will come back as your reality.

하루 2번 자동으로 만들고 발행합니다. **템플릿(배경·폰트·글자 크기·줄 간격)은 항상 같고 글 내용만 바뀝니다.**

| | 낮 08:00 KST (이미지 4:5) | 밤 21:00 KST (릴스 9:16) |
|---|---|---|
| 디자인 | 레퍼런스 4종을 순서대로 번갈아: ① 콘크리트 위 책 모서리(“명언” + 영어 + 이름) ② 펼친 책 페이지(명조 + 오른쪽 아래 출처) ③ 수채화지 + 형광펜 목록 ④ 스프링 노트 손글씨 | 검정 배경, 흰 명조 글씨가 한 줄씩 떠오른 뒤 출처, 정지 |
| 내용 | 고전(논어·맹자·도덕경·순자·중용·대학·장자·손자병법·사기·삼국지) · 세계 인물 명언 · 저장각 리스트 · 손글씨 위로 편지 | 고전 명언 ↔ 인물 명언(정주영·이병철·이건희·잡스·조던·이순신…) 번갈아, 일주일에 한 번 계정 슬로건 문장 |

시간 근거: 국내 인스타 이용은 출근길(8시대)과 밤 9~11시가 가장 많습니다. GitHub 예약 실행은 몇 분~20분 늦게 시작되므로 07:47 / 20:47 에 걸어 두었습니다.

## 구조
```
agent/library.py    콘텐츠 라이브러리: 고전·명언(quote 14, page 14) · 리스트 14 · 손글씨 17 · 밤 문장 26+인물 (출처 포함)
agent/quotes.py     인물 명언 54개 (출처·원문·확인 여부) — check=True 인 것만 밤 릴스에 사용
agent/design.py     고정 템플릿 렌더러 (낮 4종 + 밤 1종). 질감은 고정 시드로 매번 동일
agent/reel.py       밤 릴스 영상 (검정 배경, 한 줄씩 페이드인, 무음 트랙)
content/COPY_GUIDE.md  카피 원칙 (Claude가 매달 이 규칙대로 다음 달 기획)
agent/plan.py       월별 기획 → content/plans/YYYY-MM.json (라이브러리가 끝나면 Claude가 같은 형식으로 다음 달 기획)
agent/captions.py   캡션: 훅 → 공감 한 줄 → 저장/공유/좋아요/댓글 CTA → 슬로건 → 해시태그
fonts/              나눔명조·나눔손글씨 펜(OFL), Liberation Serif Italic(OFL) — 상업 이용 가능
agent/publish.py    Instagram 공식 API 발행 / 토큰 연장
.github/workflows/post.yml  하루 2회 자동 발행
.github/workflows/plan.yml  매월 25일 다음 달 기획 + 토큰 연장
CALENDAR.md         12월·1월 전체 캘린더
```

## 처음 한 번만 설정 (약 20분)

### 1. 인스타 계정 준비
- 인스타 앱 → 설정 → 계정 유형 → **프로페셔널(크리에이터 또는 비즈니스)** 로 전환
- **기존 게시물 삭제는 앱에서 직접** 해주세요. 인스타 공식 API는 게시물 삭제를 지원하지 않습니다.
  (게시물 ⋯ → 삭제. 아니면 '보관'하면 나중에 되살릴 수 있어요.)

### 2. 발행 토큰 만들기 (Instagram API with Instagram Login)
1. https://developers.facebook.com → 앱 만들기 → 유형 "비즈니스" → **Instagram** 제품 추가
2. "Instagram 로그인으로 API 설정" → 내 인스타 계정 추가 → **토큰 생성**
   권한: `instagram_business_basic`, `instagram_business_content_publish`
3. 생성된 **장기 토큰(IG_ACCESS_TOKEN)** 과 **Instagram 계정 ID(IG_USER_ID)** 를 복사

### 3. GitHub 저장소에 올리기
1. 이 폴더를 **공개(public)** 저장소로 push (인스타 API는 공개 이미지 URL만 받기 때문에 카드 이미지를 raw.githubusercontent.com 주소로 넘깁니다)
   - 비공개로 하고 싶으면 이미지를 다른 공개 호스팅에 올리고 저장소 Variables 에 `PUBLIC_BASE_URL` 설정
2. Settings → Secrets and variables → Actions → **Secrets** 에 추가
   - `IG_USER_ID`, `IG_ACCESS_TOKEN`
   - `ANTHROPIC_API_KEY` (2월부터 Claude가 자동 기획. 없으면 2월부터 기획이 멈춥니다)
   - `GH_PAT` (선택: 60일 만료되는 인스타 토큰을 매달 자동 연장. repo 권한 있는 개인 토큰)
3. Actions 탭에서 워크플로 활성화 → "Instagram 자동 발행" → **Run workflow** → date `2026-12-08`, slot `day` 로 첫 업로드(소로 『월든』 카드) 1회

끝. 이후엔 매일 08:00 / 21:00 쯤 자동으로 올라갑니다.

### 기존 게시물 삭제
인스타 공식 API에는 게시물 삭제 기능이 없습니다. 앱에서 직접 지우거나, 여러 개면 앱의 **내 활동 → 게시물 → 선택 → 삭제**로 한 번에 지우세요. (보관만 하려면 '보관'을 선택)

## 직접 실행하기
```bash
pip install -r requirements.txt          # + sudo apt-get install ffmpeg (릴스)
python -m agent post --date 2026-12-08 --slot day --dry-run   # 미리보기 (발행 안 함)
python -m agent plan 2027-02             # 2월 기획 (Claude)
python -m agent render 2027-02           # 2월 카드 전부 렌더
python -m agent media                    # 내 계정 게시물 확인
```

## 성장 운영 팁
- 첫 줄이 곧 훅: 캡션 첫 줄은 카드 문장을 그대로 반복해 피드에서 바로 읽히게 했습니다.
- **저장**이 가장 강한 신호: 낮엔 "흔들릴 때 꺼내보기", 밤엔 "힘든 밤에 다시 보기" 저장 유도.
- **공유**: "이 말이 필요한 한 사람에게" — DM 공유를 유도하는 문구를 번갈아 사용.
- 월 3~4회 밤 포스트는 댓글 참여형(12/31 "내년의 나에게 한 줄" 등).
- 레퍼런스 계정·핀터레스트 이미지는 **형식(책 페이지·노트·리스트·검정 릴스)만 따르고** 문장은 고전 원문을 직접 옮기거나 새로 썼습니다. 다른 계정 글을 그대로 올리면 저작권 신고 위험이 있고, 인스타가 재업로드 콘텐츠의 노출을 줄입니다.

## 인물 명언: 출처 확인 원칙
- `agent/quotes.py`의 `check=False` 항목(캘린더에서 ⚠️)은 널리 인용되지만 1차 출처를 아직 확인하지 못한 명언입니다. 발행 전에 한 번 더 확인하거나 다른 명언으로 바꾸세요.
- 2월부터 Claude가 고르는 명언은 전부 `check=False`로 저장됩니다. 매달 25일에 기획이 커밋되면 `content/plans/YYYY-MM.json`의 출처를 한 번 훑어봐 주세요.
- 잘못 알려진 명언(엉뚱한 사람에게 붙은 말)은 계정 신뢰도를 한 번에 무너뜨립니다.

## 릴스 운영 메모
- 인스타 API로는 음원 라이브러리를 붙일 수 없어서 영상은 무음 트랙으로 올라갑니다. 트렌드 음원을 쓰려면 `output/`의 mp4를 받아 앱에서 직접 올리세요.
- 영상은 공개 URL이 필요해서 저장소에 커밋됩니다(편당 1MB 안팎). 저장소가 커지면 오래된 `output/*.mp4`를 지워 주세요.
