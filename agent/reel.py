"""밤 릴스 (1080x1920, 30fps): 검정 배경, 흰 명조 글씨가 한 줄씩 천천히 떠오르고, 출처가 나온 뒤 정지.
소리는 무음 트랙 (인스타 API 로는 음원 라이브러리를 붙일 수 없음)."""
import subprocess

import numpy as np

from .design import OUT, REEL, apply, night_layers

FPS = 30


def _ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def render_reel(post, cfg=None):
    W, H = REEL
    bg, layers = night_layers(post)
    plan, t = [], 0.8
    for i in range(len(layers)):
        last = i >= len(layers) - 2
        plan.append((t, 1.2))
        t += 1.3 if last else 1.0
    total = max(t + 3.5, 9.0)
    OUT.mkdir(exist_ok=True)
    path = OUT / f"{post['id']}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
           "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    base = np.asarray(bg, np.float32)
    masks = [(np.asarray(a, np.float32)[..., None] / 255, np.array(c, np.float32)) for a, c in layers]
    for i in range(int(total * FPS)):
        tt = i / FPS
        out = base.copy()
        for (m, col), (s, d) in zip(masks, plan):
            k = _ease((tt - s) / d)
            if k > 0:
                mk = m * k
                out = out * (1 - mk) + col * mk
        proc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg 실패")
    apply(bg, layers).save(OUT / f"{post['id']}-cover.jpg", quality=92)
    return path
