"""계획 전체에서 겹치는 글·빈자리·하루 개수 미달을 찾는다. 문제가 있으면 종료 코드 1.
실행: python scripts/lint_plans.py"""
import collections
import datetime as dt
import difflib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.stdout.reconfigure(encoding="utf-8")
from agent import plan as P

posts = [p for f in sorted(P.PLANS.glob("*.json")) for p in json.loads(f.read_text(encoding="utf-8"))["posts"]
         if p["date"] >= "2026-12-26"]
bad = 0
ids = collections.defaultdict(list)
for p in posts:
    ids[P.key_of(p)].append(p["id"])
for k, v in ids.items():
    if len(v) > 1:
        bad += 1
        print("겹침:", k[:30], v)
days = collections.Counter(p["date"] for p in posts)
d, last = dt.date(2026, 12, 27), dt.date.fromisoformat(max(days))
while d <= last:
    if days[d.isoformat()] != (4 if d >= P.LATE_FROM else 3):
        bad += 1
        print("개수가 안 맞음:", d, days[d.isoformat()])
    d += dt.timedelta(days=1)
keys = [(p["id"], P.key_of(p)) for p in posts]
for i, (a, x) in enumerate(keys):
    for b, y in keys[:i]:
        s = difflib.SequenceMatcher(None, x, y, autojunk=False)
        if len(x) > 8 and s.quick_ratio() > .72 and s.ratio() > .72:
            bad += 1
            print("너무 비슷함:", b, y[:25], "/", a, x[:25])
print("문제 없음" if not bad else f"문제 {bad}건", "·", len(posts), "개 ·", last, "까지")
sys.exit(bool(bad))
