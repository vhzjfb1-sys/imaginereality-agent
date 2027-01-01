"""imaginereality 인스타 에이전트 CLI

  python -m agent plan 2027-02            # 그 달 기획 (뱅크에 없으면 Claude 로 생성)
  python -m agent plan 2026-12 --from 8   # 12/8 부터 기획
  python -m agent render 2026-12          # 그 달 카드 이미지 전부 렌더
  python -m agent post                    # 지금 시각(KST) 기준 슬롯 발행 (GitHub Actions 가 하루 4번 실행)
  python -m agent post --date 2026-12-09 --slot day [--dry-run]
  python -m agent media                   # 계정에 올라간 게시물 목록
  python -m agent refresh-token           # 장기 토큰 연장 후 출력
"""
import argparse
import datetime as dt
import json
import sys

from . import plan as planner
from . import publish
from .design import OUT, apply, night_layers, render_day
from .captions import build_caption
from .reel import render_reel
from . import blackreel


def _black_cover(p):
    OUT.mkdir(exist_ok=True)
    f = OUT / f"{p['id']}-cover.jpg"
    blackreel.frame(p).save(f, quality=92)
    return f


def now_kst(cfg):
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=cfg["timezone_offset_hours"])))


def slot_now(now):
    """KST 시각으로 슬롯 결정: 17시 전 낮(12:30), 20시 전 저녁(18:30), 22:15 전 밤(21:00), 그 뒤 늦은 밤(22:30)."""
    return "day" if now.hour < 17 else "eve" if now.hour < 20 else "night" if (now.hour, now.minute) < (22, 15) else "late"


BACKUP_MIN = 12  # GitHub 은 예비: PC 가 정시에 올릴 시간을 주고 이만큼 뒤에 확인한다 (12/23 밤 동시 발행으로 중복된 적 있음)
LATE_MIN = 120  # 발행 시각보다 이만큼(분) 넘게 늦으면 GitHub 은 올리지 않는다 (PC 가 이미 올렸거나, 엉뚱한 시간 발행 방지)


def cmd_plan(a):
    y, m = map(int, a.month.split("-"))
    out, posts = planner.build_month(y, m, start_day=a.start, use_claude=not a.no_claude)
    print(f"기획 완료: {out} ({len(posts)}개 포스트)")


def cmd_render(a):
    cfg = planner.load_cfg()
    data = json.loads((planner.PLANS / f"{a.month}.json").read_text(encoding="utf-8"))
    for p in data["posts"]:
        if p.get("template") == "black":
            print(blackreel.render(p) if a.reels else _black_cover(p))
            continue
        if p["format"] == "reel":
            if a.reels:
                print(render_reel(p))
            else:  # 미리보기용 마지막 프레임만
                bg, layers = night_layers(p)
                OUT.mkdir(exist_ok=True)
                apply(bg, layers).save(OUT / f"{p['id']}-cover.jpg", quality=92)
                print(OUT / f"{p['id']}-cover.jpg")
        else:
            print(render_day(p))


def cmd_post(a):
    cfg = planner.load_cfg()
    now = now_kst(cfg)
    date = a.date or now.date().isoformat()
    slot = a.slot or slot_now(now)
    post = planner.find_post(date, slot)
    if not post:
        y, m = int(date[:4]), int(date[5:7])
        print(f"{date[:7]} 기획이 없어 새로 만듭니다...")
        planner.build_month(y, m)
        post = planner.find_post(date, slot)
    if not post:
        raise SystemExit(f"{date}-{slot}: 새 문구가 없어 올리지 않음 (같은 글은 다시 올리지 않는다)")
    log = publish.load_log()
    if post["id"] in log and not a.force:
        print(f"이미 발행됨: {post['id']} -> {log[post['id']]}")
        return
    post = planner.swap_if_repeated(post, log)
    if not post:
        raise SystemExit(f"{date}-{slot}: 새 문구가 없어 올리지 않음 (같은 글은 다시 올리지 않는다)")
    is_black = post.get("template") == "black"  # 12/12부터: 검은 화면 텍스트 릴스 + 자체 음원
    post["format"] = "reel" if is_black else "image"
    post["caption"] = build_caption(post, cfg)   # 캡션은 항상 최신 규칙으로
    is_reel = is_black
    media = blackreel.render(post) if is_black else render_day(post)
    print(f"[{post['id']}] {'릴스' if is_reel else '이미지'}({post['template']})\n파일: {media}")
    if not post.get("check", True):
        print("⚠️ Claude 가 기획한 글 (출처 미확인)")
    if a.dry_run:
        print("--- caption ---\n" + post["caption"])
        return
    # GitHub 예약과 PC 예약이 겹칠 수 있어서, 올리기 직전에 최신 발행 기록을 한 번 더 확인한다.
    import subprocess
    subprocess.run(["git", "pull", "-q", "--rebase", "--autostash"], cwd=publish.ROOT, check=False)
    log = publish.load_log()
    if post["id"] in log and not a.force:
        print(f"방금 다른 곳에서 발행됨: {post['id']} -> 건너뜀")
        return
    # 기록 파일이 어긋나도 중복되지 않게, 계정에 실제로 올라간 글도 확인한다.
    dup = None if a.force else publish.recent_same(post["caption"], cfg["slots"][slot]["time"], date)
    if dup:
        print(f"계정에 이미 올라가 있음: {post['id']} -> {dup['id']} (기록만 남김)")
        log[post["id"]] = {"media_id": dup["id"], "published_at": dup["timestamp"], "url": "", "format": post["format"]}
        publish.save_log(log)
        return
    url = publish.public_url(media)
    if is_reel:
        cover = publish.public_url(media.with_name(media.stem + "-cover.jpg"))
        media_id = publish.publish_reel(url, post["caption"], cover)
    else:
        media_id = publish.publish_image(url, post["caption"])
    log[post["id"]] = {"media_id": media_id, "published_at": now.isoformat(), "url": url, "format": post.get("format", "image")}
    publish.save_log(log)
    print(f"발행 완료 media_id={media_id}")


def cmd_wait(a):
    """예약 실행이 일찍 오면 발행 시각까지 기다린다. 이미 발행됐으면 SKIP=1 을 남긴다.
    (GitHub 예약 실행은 늦게 시작될 때가 많아서 여러 번 일찍 걸어 두고, 여기서 시각을 맞춘다.)"""
    import os
    import time
    cfg = planner.load_cfg()
    now = now_kst(cfg)
    slot = a.slot or slot_now(now)
    date = a.date or now.date().isoformat()
    pid = f"{date}-{slot}"
    env = os.environ.get("GITHUB_ENV")
    if pid in publish.load_log():
        print(f"이미 발행됨: {pid} → 이번 실행은 건너뜀")
        if env:
            with open(env, "a") as f:
                f.write("SKIP=1\n")
        return
    hh, mm = map(int, cfg["slots"][slot]["time"].split(":"))
    target = now.replace(hour=hh, minute=mm, second=0, microsecond=0) + dt.timedelta(minutes=BACKUP_MIN) - dt.timedelta(seconds=a.lead)
    wait = (target - now).total_seconds()
    manual = bool(a.slot or a.date)
    if not manual and (wait > a.max_wait * 60 or -wait > LATE_MIN * 60):
        # GitHub 예약 실행이 몇 시간씩 밀려 엉뚱한 시간(00:44, 13:19)에 올라간 적이 있어서 막는다
        print(f"{pid}: 발행 시각({hh:02d}:{mm:02d})과 너무 멀어서 건너뜀 (지금 {now:%H:%M})")
        if env:
            with open(env, "a") as f:
                f.write("SKIP=1\n")
        return
    if env:
        with open(env, "a") as f:
            f.write(f"SLOT={slot}\n")
    if date == now.date().isoformat() and 0 < wait <= a.max_wait * 60:
        print(f"{pid}: {int(wait // 60)}분 {int(wait % 60)}초 기다렸다가 발행")
        time.sleep(wait)
    else:
        print(f"{pid}: 바로 발행")


def cmd_stock(a):
    last, n, left = planner.stock(now_kst(planner.load_cfg()).date())
    print(f"계획: {last}까지 {n}일치 · 안 쓴 문구 {left}개 · " + " ".join(f"{k}={len(v)}" for k, v in planner.unused().items()))


def cmd_media(a):
    for m in publish.list_media():
        print(m.get("timestamp"), m.get("permalink"), (m.get("caption") or "")[:40].replace("\n", " "))


def cmd_refresh(a):
    print(publish.refresh_token())


def main(argv=None):
    for st in (sys.stdout, sys.stderr):  # 캡션 이모지(🔥💬) 출력 시 cp949 오류 방지
        try:
            st.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(prog="agent")
    sp = ap.add_subparsers(required=True)
    p = sp.add_parser("plan"); p.add_argument("month"); p.add_argument("--from", dest="start", type=int, default=1)
    p.add_argument("--no-claude", action="store_true"); p.set_defaults(fn=cmd_plan)
    p = sp.add_parser("stock"); p.set_defaults(fn=cmd_stock)
    p = sp.add_parser("render"); p.add_argument("month"); p.add_argument("--reels", action="store_true", help="릴스 영상도 렌더")
    p.set_defaults(fn=cmd_render)
    p = sp.add_parser("post"); p.add_argument("--date"); p.add_argument("--slot", choices=["day", "eve", "night", "late"])
    p.add_argument("--dry-run", action="store_true"); p.add_argument("--force", action="store_true"); p.set_defaults(fn=cmd_post)
    p = sp.add_parser("wait"); p.add_argument("--date"); p.add_argument("--slot", choices=["day", "eve", "night", "late"])
    p.add_argument("--lead", type=int, default=60, help="발행 시각보다 몇 초 먼저 깨어날지 (렌더·업로드 시간)")
    p.add_argument("--max-wait", type=int, default=150, help="최대 대기(분)"); p.set_defaults(fn=cmd_wait)
    p = sp.add_parser("media"); p.set_defaults(fn=cmd_media)
    p = sp.add_parser("refresh-token"); p.set_defaults(fn=cmd_refresh)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
