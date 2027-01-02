"""Finish a 3D GLOAMRUN film (cloud). Input: raw.mp4 encoded by Blender (no sound, no text).
  python3 post3d.py films/film01 raw.mp4      -> films/film01/out/gloamrun_filmNN_16x9.mp4 + poster
films/filmNN/film.json: {"film_no","title","synopsis","poster_t","note","cold_open":[t0,t1] (optional),"lines":[[t0,t1,"text"],...]}
films/filmNN/score.py: def score(S): ...   (gloamrun_sound cues, seconds from film start)
Rook's lines are drawn exactly like the 2D canon (engine.draw_line). End card = film card from film_kit/film.py.
"""
import sys, os, json, subprocess, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.join(HERE, "..", "film_kit"); sys.path.insert(0, KIT)
import gloamrun_engine as E, gloamrun_sound as S, film as FK
from PIL import Image
def run(a): subprocess.run(a, check=True)
def burn_hook(poster, hook, corner="left"):
    """RUNBOOK_3D 2026-11-17: hook as big easy text, 2 short lines, white with a dark outline, in a top corner
    (film.json "hook_corner": "left"/"right"; pick the side away from the Hush's face and Rook)."""
    from PIL import ImageDraw
    parts = [x.strip() for x in hook.replace("! ", "!|").replace(". ", ".|").replace("? ", "?|").split("|") if x.strip()]
    if len(parts) != 2:
        w = hook.split(); parts = [" ".join(w[:(len(w) + 1) // 2]), " ".join(w[(len(w) + 1) // 2:])]
    im = Image.open(poster).convert("RGB") if isinstance(poster, str) else poster; W, H = im.size; d = ImageDraw.Draw(im)
    size = int(H * 0.105); f = E.font(E.FONT_BLACK, size)
    while max(d.textlength(t, font=f) for t in parts) > W * 0.46: size -= 2; f = E.font(E.FONT_BLACK, size)
    m = int(W * 0.035); y = int(H * 0.05); sw = max(4, size // 9)
    for t in parts:
        tw = d.textlength(t, font=f); x = m if corner == "left" else W - m - tw
        d.text((x, y), t, font=f, fill=(255, 255, 255), stroke_width=sw, stroke_fill=(12, 14, 26))
        y += int(size * 1.18)
    if isinstance(poster, str): im.save(poster, quality=92)
    return im
def main_v(fd, raw, meta):
    """RUNBOOK_3D "Viral format" (2026-11-27): vertical 720x1280 raw -> 1080x1920 short, no end card, hook on top
    for the first 3.2 s, "ask" after it, Rook's lines in the vertical style, sound from score.py. Ends hard (loop)."""
    sys.path.insert(0, HERE); import vcut
    tmp = os.path.join(fd, "tmp"); out = os.path.join(fd, "out"); os.makedirs(tmp, exist_ok=True); os.makedirs(out, exist_ok=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw]).decode().strip())
    ins, flt, last = ["-i", raw], "[0:v]scale=1080:1920:flags=lanczos[s0];", "[s0]"
    for i, (t0, t1, txt) in enumerate(meta["lines"]):
        img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); E.draw_line(img, (t0 + t1) / 2, [(t0, t1, txt)], "v")
        p = os.path.join(tmp, f"vline{i}.png"); img.save(p); ins += ["-i", p]
        flt += f"{last}[{i+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{i}];"; last = f"[v{i}]"
    n = len(meta["lines"]) + 1
    vcut.text_png(os.path.join(tmp, "hook.png"), vcut.split2(meta["hook"]), 104, 150)
    vcut.text_png(os.path.join(tmp, "ask.png"), vcut.split2(meta.get("ask", meta.get("question", "Would you stay still?"))), 80, 150, (255, 226, 140))
    ins += ["-i", os.path.join(tmp, "hook.png"), "-i", os.path.join(tmp, "ask.png")]
    et = meta.get("end_text")   # TWO NIGHTS (2026-12-23): [t0, "NIGHT 1 of 2", "Night 2 tomorrow"] burned over the last frames, replaces the ask
    ask_end = float(et[0]) if et else 1e9
    # DATA RULE 4 (2027-01-01): film.json "burn_hook": false = no hook text over frame 0 (caption only); the ask starts at "ask_t0"
    h_end = 3.2 if meta.get("burn_hook", True) else 0.0; a_t0 = float(meta.get("ask_t0", 3.2))
    flt += f"{last}[{n}:v]overlay=0:0:enable='lt(t,{h_end})'[h];[h][{n+1}:v]overlay=0:0:enable='between(t,{a_t0},{ask_end})'[ha]"
    last, k = "[ha]", n + 2
    if meta.get("night_tag"):   # small series tag at the left of the hook strip ("NIGHT 1"), until the end text
        from PIL import ImageDraw, ImageFont
        im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(vcut.FONT, 46)
        tw = d.textlength(meta["night_tag"], font=f); d.rounded_rectangle((36, 52, 36 + tw + 36, 52 + 66), 14, fill=(200, 30, 30, 235))
        d.text((54, 58), meta["night_tag"], font=f, fill=(255, 255, 255)); p = os.path.join(tmp, "nighttag.png"); im.save(p)
        ins += ["-i", p]; flt += f";{last}[{k}:v]overlay=0:0:enable='lt(t,{ask_end})'[nt]"; last, k = "[nt]", k + 1
    if et:
        vcut.text_png(os.path.join(tmp, "endtext.png"), [x for x in et[1:] if x], 96, 170, (255, 226, 140))
        ins += ["-i", os.path.join(tmp, "endtext.png")]; flt += f";{last}[{k}:v]overlay=0:0:enable='gte(t,{et[0]})'[et]"; last, k = "[et]", k + 1
    flt += f";{last}format=yuv420p[vo]"
    body = os.path.join(tmp, "vbody.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", flt, "-map", "[vo]", "-r", "24", "-c:v", "libx264", "-crf", "18", "-preset", "medium", body])
    sc = S.Score(dur); spec = importlib.util.spec_from_file_location("score", os.path.join(fd, "score.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.score(sc, dur)
    wav = os.path.join(tmp, "vaudio.wav"); sc.write(wav)
    tag = f"gloamrun_film{meta['film_no']:02d}"; final = os.path.join(out, f"{tag}_9x16.mp4")
    nov = os.path.join(tmp, "novoice.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", body, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", nov])
    try:   # Rook's voice (CANON 2026-12-04): every line spoken, music ducks under it
        import rook_voice
        vw = rook_voice.voice_track(meta["lines"], dur, os.path.join(tmp, "voice.wav"), meta.get("hums"))
        rook_voice.mix_over(nov, vw, os.path.join(tmp, "voiced.mp4"))
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(tmp, "voiced.mp4"), "-c", "copy", "-movflags", "+faststart", final])
    except Exception as e:
        print("VOICE FAILED (posting without voice):", e)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", nov, "-c", "copy", "-movflags", "+faststart", final])
    import lanternfold; lanternfold.safe_brand(final)   # LANTERNFOLD STUDIO watermark + 1 s ident (2026-12-07)
    poster = os.path.join(out, f"{tag}_poster.jpg")
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(min(1.0, dur / 2)), "-i", final, "-frames:v", "1", "-q:v", "3", poster])
    info = dict(meta, duration=round(dur + lanternfold.IDENT, 1), video=os.path.basename(final), poster=os.path.basename(poster), vertical=True, size_mb=round(os.path.getsize(final) / 1e6, 1))
    mo = meta.get("moment")   # SPREAD ENGINE (2026-12-10): {"t0":..,"t1":..,"word":".."} -> out/<tag>_moment.mp4 (clean picture + same sound)
    if mo:
        try:
            import microclip
            clean = os.path.join(tmp, "clean.mp4")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-i", final, "-map", "0:v", "-map", "1:a", "-t", str(dur),
                 "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", clean])
            mp = os.path.join(out, f"{tag}_moment.mp4"); microclip.make(clean, mo["t0"], mo["t1"], mo["word"], mp)
            info["moment_video"] = os.path.basename(mp)
        except Exception as e:
            print("MOMENT CLIP FAILED (main short unaffected):", e)
    info.pop("lines", None); json.dump(info, open(os.path.join(out, f"{tag}_meta.json"), "w"), indent=1); print(json.dumps(info))
def main():
    fd, raw = sys.argv[1], sys.argv[2]; meta = json.load(open(os.path.join(fd, "film.json")))
    wh = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", raw]).decode().strip().split(",")
    if int(wh[1]) > int(wh[0]):
        for _, _, t in meta["lines"]:
            E.check_english(t); assert len(t) <= 36 and len(t.split()) <= 7, t
        return main_v(fd, raw, meta)
    for _, _, t in meta["lines"]:
        E.check_english(t); assert len(t) <= 44 and len(t.split()) <= 9, t
    tmp = os.path.join(fd, "tmp"); out = os.path.join(fd, "out"); os.makedirs(tmp, exist_ok=True); os.makedirs(out, exist_ok=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw]).decode().strip())
    # subtitle overlays (one transparent PNG per line, same look as the 2D films)
    ins, flt, last = ["-i", raw], "", "[0:v]"
    for i, (t0, t1, txt) in enumerate(meta["lines"]):
        img = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); E.draw_line(img, (t0 + t1) / 2, [(t0, t1, txt)], "h")
        p = os.path.join(tmp, f"line{i}.png"); img.save(p); ins += ["-i", p]
        flt += f"{last}[{i+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'[v{i}];"; last = f"[v{i}]"
    flt += f"{last}fade=t=out:st={dur-0.6}:d=0.6,format=yuv420p[vo]"
    body = os.path.join(tmp, "body.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", flt, "-map", "[vo]", "-r", "24", "-c:v", "libx264", "-crf", "19", "-preset", "medium", body])
    card = os.path.join(tmp, "card.mp4"); FK.render_card(card, meta["film_no"], meta["title"], meta.get("note"))
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write(f"file '{os.path.abspath(body)}'\nfile '{os.path.abspath(card)}'\n")
    vid = os.path.join(tmp, "video.mp4"); run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid])
    total = dur + FK.CARD; sc = S.Score(total)
    spec = importlib.util.spec_from_file_location("score", os.path.join(fd, "score.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.score(sc, dur)
    t0 = total - FK.CARD; sc.add(sc.drone(FK.CARD, 38), t0, 0.4); sc.play([(74, 1), (77, 1), (81, 2)], t0 + 0.2, 0.4, 0.22)
    for i, mm in enumerate([62, 69, 74, 81]): sc.add(sc.bell(mm, 3.5), t0 + 1.8 + i * 0.05, 0.09, -0.3 + i * 0.2)
    wav = os.path.join(tmp, "audio.wav"); sc.write(wav)
    # cold open: the scariest 3 s first, then the film from the start (RUNBOOK_3D "Cold open")
    co = meta.get("cold_open")
    if not co:
        hit = [l for l in meta["lines"] if "Don't move" in l[2] or "Not a sound" in l[2]]
        co = [max(0.0, hit[0][0] - 0.6), hit[0][0] + 2.6] if hit else None
    if co:
        c0, c1 = float(co[0]), float(co[1]); cl = c1 - c0
        cv = os.path.join(tmp, "cold.mp4")
        # RUNBOOK_3D 2026-11-25: the film.json "hook" is burned as big text over the cold open (same look as the poster)
        if meta.get("hook"):
            hp = os.path.join(tmp, "hook_cold.png"); burn_hook(Image.new("RGBA", (1280, 720), (0, 0, 0, 0)), meta["hook"], meta.get("hook_corner", "left")).save(hp)
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(c0), "-t", str(cl), "-i", body, "-i", hp, "-filter_complex", f"[0:v][1:v]overlay=0:0,fade=t=out:st={cl-0.3}:d=0.3,format=yuv420p[v]", "-map", "[v]", "-r", "24", "-an", "-c:v", "libx264", "-crf", "19", "-preset", "medium", cv])
        else:
            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(c0), "-t", str(cl), "-i", body, "-vf", f"fade=t=out:st={cl-0.3}:d=0.3,format=yuv420p", "-r", "24", "-an", "-c:v", "libx264", "-crf", "19", "-preset", "medium", cv])
        vid2 = os.path.join(tmp, "video_co.mp4")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", cv, "-i", vid, "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]", "-map", "[v]", "-r", "24", "-c:v", "libx264", "-crf", "19", "-preset", "medium", vid2])
        wav2 = os.path.join(tmp, "audio_co.wav")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-filter_complex", f"[0:a]atrim={c0}:{c1},asetpts=PTS-STARTPTS,afade=t=out:st={cl-0.3}:d=0.3[a0];[0:a]asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1[a]", "-map", "[a]", wav2])
        vid, wav, total = vid2, wav2, total + cl
    tag = f"gloamrun_film{meta['film_no']:02d}"; final = os.path.join(out, f"{tag}_16x9.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final])
    sys.path.insert(0, HERE); import lanternfold; lanternfold.safe_brand(final); total += lanternfold.IDENT
    poster = os.path.join(out, f"{tag}_poster.jpg")
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(meta.get("poster_t", 30)), "-i", raw, "-frames:v", "1", "-q:v", "3", poster])
    if meta.get("hook"): burn_hook(poster, meta["hook"], meta.get("hook_corner", "left"))
    info = dict(meta, duration=round(total, 1), video=os.path.basename(final), poster=os.path.basename(poster), size_mb=round(os.path.getsize(final) / 1e6, 1))
    info.pop("lines", None); json.dump(info, open(os.path.join(out, f"{tag}_meta.json"), "w"), indent=1); print(json.dumps(info))
if __name__ == "__main__":
    main()
