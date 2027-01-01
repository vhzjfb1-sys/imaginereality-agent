"""이 PC에서 정시 발행 (윈도우 작업 스케줄러가 매일 12:28·18:28·20:58·22:28 실행).

GitHub 예약 실행이 통째로 빠지거나 몇 시간 늦는 일이 있어서, PC가 한 번 더 확인하고 올린다.
이미 GitHub에서 올라갔으면 아무것도 하지 않는다 (content/posted.json 기준).

필요한 것: 저장소 맨 위 .env 파일 (git 에 올라가지 않음)
  IG_USER_ID=...
  IG_ACCESS_TOKEN=...
토큰은 7일마다 스스로 연장해서 .env 에 다시 저장한다.

실행: python -m agent.local_run          (지금 시각의 슬롯)
      python -m agent.local_run --slot day
"""
import argparse
import datetime as dt
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / ".env"
LOG = ROOT / "logs" / "local_run.log"
REPO = "vhzjfb1-sys/imaginereality-agent"


def log(msg):
    LOG.parent.mkdir(exist_ok=True)
    line = f"[{dt.datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_env():
    if not ENV.exists():
        raise SystemExit(".env 파일이 없습니다 (IG_USER_ID, IG_ACCESS_TOKEN 필요).")
    for raw in ENV.read_text(encoding="utf-8-sig").splitlines():
        if "=" in raw and not raw.strip().startswith("#"):
            k, v = raw.split("=", 1)
            os.environ[k.strip()] = v.strip()
    if not os.environ.get("IG_ACCESS_TOKEN"):
        raise SystemExit(".env 의 IG_ACCESS_TOKEN 이 비어 있습니다.")
    os.environ.setdefault("PUBLIC_BASE_URL", f"https://raw.githubusercontent.com/{REPO}/main")
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")


def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} 실패: {r.stderr.strip()}")
    return r


def sync():
    """원격과 맞춘다. 발행 기록이 충돌하면 양쪽을 합쳐서 스스로 푼다 (12/24~26 발행이 충돌로 멈췄던 일 방지)."""
    import json
    gd = ROOT / ".git"
    if (gd / "rebase-merge").exists() or (gd / "rebase-apply").exists():
        log("이전 rebase 가 멈춰 있어 되돌림")
        git("rebase", "--abort", check=False)
    if (gd / "MERGE_HEAD").exists():
        git("merge", "--abort", check=False)
    if git("pull", "-q", "--rebase", "--autostash", check=False).returncode == 0:
        return
    git("rebase", "--abort", check=False)
    git("fetch", "-q")
    rel = "content/posted.json"
    mine = json.loads(git("show", f"HEAD:{rel}").stdout)
    theirs = json.loads(git("show", f"origin/main:{rel}").stdout)
    r = git("merge", "-q", "-X", "ours", "-m", "발행 기록 합치기 (PC 자동)", "origin/main", check=False)
    if r.returncode != 0:
        git("merge", "--abort", check=False)
        raise RuntimeError(f"원격과 합치기 실패: {r.stderr.strip()[:300]}")
    both = dict(sorted({**theirs, **mine}.items()))
    (ROOT / rel).write_text(json.dumps(both, ensure_ascii=False, indent=2), encoding="utf-8")
    git("add", rel)
    git("commit", "-q", "-m", "발행 기록 합치기 (PC 자동)", check=False)
    log("발행 기록 충돌을 합쳐서 해결함")


def agent(*args):
    r = subprocess.run([sys.executable, "-m", "agent", *args], cwd=ROOT, capture_output=True,
                       text=True, encoding="utf-8", env=os.environ)
    out = (r.stdout + r.stderr).strip()
    if out:
        log(out.replace("\n", " | ")[:1500])
    if r.returncode != 0:
        raise RuntimeError(f"agent {' '.join(args)} 실패")
    return out


def maybe_refresh_token():
    """7일마다 장기 토큰을 연장해 .env 에 저장 (60일 만료 방지)."""
    stamp = ROOT / "logs" / "token_refreshed"
    if stamp.exists() and time.time() - stamp.stat().st_mtime < 7 * 86400:
        return
    from . import publish
    try:
        new = publish.refresh_token()
    except Exception as e:  # 연장 실패해도 발행은 계속
        log(f"토큰 연장 실패: {e}")
        return
    text = ENV.read_text(encoding="utf-8-sig")
    lines = [f"IG_ACCESS_TOKEN={new}" if l.startswith("IG_ACCESS_TOKEN=") else l for l in text.splitlines()]
    ENV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.environ["IG_ACCESS_TOKEN"] = new
    stamp.parent.mkdir(exist_ok=True)
    stamp.write_text(dt.datetime.now().isoformat(), encoding="utf-8")
    log("토큰 연장 완료")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", choices=["day", "eve", "night", "late"])
    a = ap.parse_args()
    load_env()
    from .__main__ import now_kst, slot_now
    from . import plan as planner, publish
    now = now_kst(planner.load_cfg())
    slot = a.slot or slot_now(now)
    if not a.slot and not (11 <= now.hour < 15 or 18 <= now.hour < 24):
        log(f"발행 시간대가 아님({now:%H:%M}) -> 끝")   # 꺼져 있다 새벽에 켜졌을 때 다음 날 글을 미리 올리지 않게
        return
    pid = f"{now.date().isoformat()}-{slot}"
    log(f"== {pid} 확인 시작")
    sync()
    if pid in publish.load_log():
        log(f"이미 발행됨 (GitHub) -> 끝")
        return
    agent("post", "--slot", slot, "--dry-run")          # 영상 렌더
    git("add", "output", "content")
    git("commit", "-q", "-m", f"render(PC): {pid}", check=False)
    git("push", "-q")
    time.sleep(30)                                       # 공개 주소에 파일이 뜰 때까지
    agent("post", "--slot", slot)                        # 직전에 한 번 더 중복 확인 후 발행
    git("add", "content/posted.json")
    git("commit", "-q", "-m", f"posted(PC): {pid}", check=False)
    sync()
    git("push", "-q", check=False)
    maybe_refresh_token()
    log(f"== {pid} 끝")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        log(f"중단: {e}")
        raise
    except Exception as e:
        log(f"오류: {e}")
        raise
