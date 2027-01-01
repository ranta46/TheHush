#!/usr/bin/env python3
"""Template check: is a new film too close to the films posted just before it?

Deep analysis 2027-01-01 #4: Films 55 and 56 came out of the same template (same shot list and
cut times, only the prop and passenger change): 0-20 s audio envelope corr 0.87, picture corr 0.62 -
the closest pair of Films 43-56 (every other pair <= 0.71 audio). YouTube already gave 0 impressions
to near-duplicate uploads (re-cuts, 12-26..12-31), and Film 49 (audio corr 0.71 to Film 48) was the
worst PC film of its week (IG 116 / 49 % skip). Films 50/51 (audio 0.61, picture 0.61) still got
720 / 771 YouTube views, so the limits sit above that pair. A RISK check, not a proven cause.

usage: python3 film3d/similarity.py NEW.mp4 PREV1.mp4 [PREV2.mp4 ...]
prints audio (100 ms RMS, 0-20 s) and picture (2 fps 16x28 grey, 0-24 s) correlation per pair.
exit 1 if any pair has audio >= 0.75 or picture >= 0.65 (= too close: change the opener shot,
camera order and the score before posting; never post the pair back to back).
Needs ffmpeg + numpy. Runs in the cloud, no GPU.
"""
import subprocess, sys
import numpy as np

AUDIO_MAX, PIC_MAX = 0.75, 0.65


def rms(path, secs=20):
    out = subprocess.run(
        ["ffmpeg", "-v", "error", "-t", str(secs), "-i", path, "-af",
         "asetnsamples=4800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-",
         "-f", "null", "-"], capture_output=True, text=True).stdout
    v = []
    for line in out.splitlines():
        if "RMS_level=" in line:
            x = line.split("=")[1]
            v.append(-90.0 if x in ("-inf", "inf", "nan") else max(-90.0, float(x)))
    return np.array(v)


def pic(path, secs=24):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-t", str(secs), "-i", path, "-vf", "fps=2,scale=16:28,format=gray",
         "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, 16 * 28).astype(float)


def corr(a, b):
    n = min(len(a), len(b))
    return float(np.corrcoef(a[:n], b[:n])[0, 1]) if n > 2 else 0.0


def piccorr(a, b):
    n = min(len(a), len(b))
    c = [np.corrcoef(a[i], b[i])[0, 1] for i in range(n)]
    return float(np.nanmean(c)) if c else 0.0


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    new = sys.argv[1]
    ra, pa = rms(new), pic(new)
    bad = False
    for prev in sys.argv[2:]:
        a = corr(ra, rms(prev))
        p = piccorr(pa, pic(prev))
        flag = a >= AUDIO_MAX or p >= PIC_MAX
        bad |= flag
        print(f"{new} vs {prev}: audio {a:.2f} picture {p:.2f} {'TOO CLOSE' if flag else 'ok'}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
