#!/usr/bin/env python3
"""Build a YouTube Playables bundle of Gloamrun (strategy #82).
The web game (index.html) already has a guarded Playables adapter (cloud save via
ytgame.game.saveData/loadData, onPause/onResume, mute, firstFrameReady/gameReady).
This script only adds the required SDK tag before any game code and zips the bundle.
Upload happens in the YouTube Playables developer portal (invite-only; owner's account).
Usage: python3 playables/build.py  ->  playables/gloamrun-playables.zip"""
import os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SDK = '<script src="https://www.youtube.com/game_api/v1"></script>'
src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
i = src.index("<head>") + len("<head>")
out = src[:i] + "\n" + SDK + src[i:]
for tag in ('<link rel="apple-touch-icon" href="apple-touch-icon.png">', '<link rel="manifest" href="manifest.json">'):
    out = out.replace(tag, "")  # not used inside YouTube
assert out.index(SDK) < out.index("<script>"), "SDK must load before game code"
z = os.path.join(ROOT, "playables", "gloamrun-playables.zip")
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
    f.writestr("index.html", out)
    for n in ("icon-192.png",):
        f.write(os.path.join(ROOT, n), n)
print(z, os.path.getsize(z), "bytes")
