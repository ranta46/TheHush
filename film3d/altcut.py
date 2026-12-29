"""ALT CUT of a finished PC vertical film (9:16, 1080x1920).  RUNBOOK_3D Current rules 2026-12-08 / 12-12.
  python3 altcut.py <film_9x16.mp4> <altcut.json> <out.mp4> [--b]   (--b = use hook_b, for the IG trial reel)
altcut.json: {"segs": [[t0, t1], ...] or [[t0, t1, {"crop": [w, h, x, y]}], ...]  (play order),
              "hook": ["line 1", "line 2"], "hook_b": [...], "ask": "Count its steps.",
              "band_px": 400, "hook_until_s": 3.2}
The old top text is covered by an opaque band; the new hook shows for hook_until_s, then the ask. Rook's voice and
the film sound stay. Lanternfold ident is added at the end (lanternfold.safe_brand).
"""
import sys, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
W, H = 1080, 1920
def run(a): subprocess.run(a, check=True)
def text_png(path, lines, size, band, color):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, size)
    while max(d.textlength(t, font=f) for t in lines) > W * 0.9: size -= 4; f = ImageFont.truetype(FONT, size)
    lh = int(size * 1.2); y = (band - lh * len(lines)) // 2 + 10
    for t in lines:
        d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=color, stroke_width=max(5, size // 10), stroke_fill=(8, 10, 20))
        y += lh
    im.save(path)
def main():
    src, cfg, out = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
    hook = cfg["hook_b"] if "--b" in sys.argv else cfg["hook"]
    band = int(cfg.get("band_px", 400)); hu = float(cfg.get("hook_until_s", 3.2))
    tmp = tempfile.mkdtemp(); parts = []
    for i, sg in enumerate(cfg["segs"]):
        a, b = sg[0], sg[1]; o = sg[2] if len(sg) > 2 else {}
        vf = "scale=1080:1920,setsar=1,fps=30"
        if "crop" in o:
            cw, ch, cx, cy = o["crop"]; vf = f"crop={cw}:{ch}:{cx}:{cy},scale=1080:1920:flags=lanczos,setsar=1,fps=30"
        p = os.path.join(tmp, f"s{i}.mp4"); parts.append(p)
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", src, "-vf", vf,
             "-af", "aresample=48000", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", p])
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    body = os.path.join(tmp, "body.mp4"); run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body])
    text_png(os.path.join(tmp, "hook.png"), hook, 100, band, (255, 255, 255))
    text_png(os.path.join(tmp, "ask.png"), [cfg["ask"]], 86, band, (255, 226, 140))
    flt = (f"[0:v]drawbox=x=0:y=0:w={W}:h={band}:color=0x07080f@1:t=fill[bg];"
           f"[bg][1:v]overlay=0:0:enable='lt(t,{hu})'[a];[a][2:v]overlay=0:0:enable='gte(t,{hu})',format=yuv420p[v]")
    ins = ["-i", body, "-i", os.path.join(tmp, "hook.png"), "-i", os.path.join(tmp, "ask.png")]
    if cfg.get("hud"):  # 2026-12-29 rule: small fixed tag "ROOK'S LOG - NIGHT N" top-left, under the band, whole short
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 46)
        tw = d.textlength(cfg["hud"], font=f); y0 = band + 18
        d.rounded_rectangle([36, y0, 36 + tw + 36, y0 + 70], radius=14, fill=(7, 8, 15, 170))
        d.text((54, y0 + 6), cfg["hud"], font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(8, 10, 20))
        im.save(os.path.join(tmp, "hud.png")); ins += ["-i", os.path.join(tmp, "hud.png")]
        flt = flt.replace(",format=yuv420p[v]", "[h];[h][3:v]overlay=0:0,format=yuv420p[v]")
    if cfg.get("end_text"):  # 2026-12-24 rule: the LAST 1.0 s is the follow promise (["NEW NIGHT EVERY DAY", "Follow - next night 19:03"])
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", body],
                                   capture_output=True, text=True).stdout)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle([0, H // 2 - 210, W, H // 2 + 210], fill=(7, 8, 15, 225))
        for j, (t, sz, col) in enumerate(zip(cfg["end_text"], (92, 70), ((255, 255, 255), (255, 226, 140)))):
            f = ImageFont.truetype(FONT, sz)
            while d.textlength(t, font=f) > W * 0.9: sz -= 4; f = ImageFont.truetype(FONT, sz)
            d.text(((W - d.textlength(t, font=f)) / 2, H // 2 - 150 + j * 150), t, font=f, fill=col, stroke_width=6, stroke_fill=(8, 10, 20))
        im.save(os.path.join(tmp, "end.png")); ins += ["-i", os.path.join(tmp, "end.png")]; ei = len(ins) // 2 - 1
        flt = flt.replace(",format=yuv420p[v]", f"[b];[b][{ei}:v]overlay=0:0:enable='gte(t,{dur - 1.0:.2f})',format=yuv420p[v]")
    run(["ffmpeg", "-y", "-loglevel", "error"] + ins + [
         "-filter_complex", flt, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
         "-c:a", "copy", "-movflags", "+faststart", out])
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lanternfold; lanternfold.safe_brand(out)
if __name__ == "__main__":
    main()
