"""Instagram 발행 (공식 Instagram API — 비즈니스/크리에이터 계정).

필요한 환경변수
  IG_USER_ID       : 인스타 비즈니스 계정 ID
  IG_ACCESS_TOKEN  : 장기 액세스 토큰 (60일, refresh 로 연장)
  IG_GRAPH_HOST    : 기본 graph.instagram.com (Instagram 로그인 방식)
                     페이스북 페이지 연결 방식이면 graph.facebook.com
  PUBLIC_BASE_URL  : 이미지가 공개로 올라가 있는 주소의 앞부분
                     (비워두면 GitHub 공개 저장소의 raw 주소를 자동 사용)
"""
import json
import os
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "content" / "posted.json"
API_VERSION = os.environ.get("IG_API_VERSION", "v23.0")


def _base():
    return f"https://{os.environ.get('IG_GRAPH_HOST', 'graph.instagram.com')}/{API_VERSION}"


def _token():
    t = os.environ.get("IG_ACCESS_TOKEN")
    if not t:
        raise SystemExit("IG_ACCESS_TOKEN 이 설정되지 않았습니다.")
    return t


def public_url(image_path: Path) -> str:
    rel = image_path.relative_to(ROOT).as_posix()
    base = os.environ.get("PUBLIC_BASE_URL")
    if not base:
        repo = os.environ.get("GITHUB_REPOSITORY")
        branch = os.environ.get("GITHUB_REF_NAME", "main")
        if not repo:
            raise SystemExit("PUBLIC_BASE_URL 또는 GITHUB_REPOSITORY 가 필요합니다 (인스타 API는 공개 이미지 URL만 받음).")
        base = f"https://raw.githubusercontent.com/{repo}/{branch}"
    return f"{base.rstrip('/')}/{rel}"


def load_log():
    return json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}


def save_log(log):
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")


def _check(r):
    if r.status_code >= 400:
        raise RuntimeError(f"Instagram API 오류 {r.status_code}: {r.text}")
    return r.json()


def publish_image(image_url: str, caption: str) -> str:
    return _publish({"image_url": image_url, "caption": caption})


def publish_reel(video_url: str, caption: str, cover_url: str | None = None) -> str:
    data = {"media_type": "REELS", "video_url": video_url, "caption": caption, "share_to_feed": "true"}
    if cover_url:
        data["cover_url"] = cover_url
    return _publish(data, wait_tries=60)


def _publish(data: dict, wait_tries=30) -> str:
    uid, tok = os.environ["IG_USER_ID"], _token()
    c = _check(requests.post(f"{_base()}/{uid}/media", data={**data, "access_token": tok}, timeout=120))
    cid = c["id"]
    for _ in range(wait_tries):  # 컨테이너 처리 대기 (영상은 더 오래 걸림)
        st = _check(requests.get(f"{_base()}/{cid}", params={"fields": "status_code", "access_token": tok}, timeout=30))
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") == "ERROR":
            raise RuntimeError(f"컨테이너 처리 실패: {st}")
        time.sleep(5)
    res = _check(requests.post(f"{_base()}/{uid}/media_publish",
                               data={"creation_id": cid, "access_token": tok}, timeout=60))
    return res["id"]


def list_media(limit=50):
    uid, tok = os.environ["IG_USER_ID"], _token()
    return _check(requests.get(f"{_base()}/{uid}/media",
                               params={"fields": "id,caption,timestamp,permalink", "limit": limit, "access_token": tok},
                               timeout=30)).get("data", [])


def recent_same(caption: str, hhmm: str, date: str):
    """그날 그 시간대(앞뒤 2시간)에 같은 캡션으로 이미 올라간 게시물. 없으면 None."""
    import datetime as dt
    at = dt.datetime.fromisoformat(f"{date}T{hhmm}:00+09:00")
    norm = lambda s: "".join((s or "").split())
    for m in list_media(10):
        ts = dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        if abs((ts - at).total_seconds()) < 7200 and norm(m.get("caption")) == norm(caption):
            return m
    return None


def refresh_token() -> str:
    """장기 토큰 연장 (Instagram 로그인 방식). 새 토큰 문자열을 반환."""
    r = _check(requests.get("https://graph.instagram.com/refresh_access_token",
                            params={"grant_type": "ig_refresh_token", "access_token": _token()}, timeout=30))
    return r["access_token"]
