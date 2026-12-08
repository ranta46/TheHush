"""Rook's voice (decided 2026-12-04 from data: LOVE score low, 0 follows; the strongest evidence for a loved character is a
warm, young real-sounding voice - Lucas the Spider). CANON: Rook talks fast, short, brave, jokes when scared, WHISPERS at the
peak ("...Don't move."). The Hush never speaks - never voice it.
Voice = Piper TTS, libritts-high speaker 148 (young, quick, expressive), pitched up 2 semitones (small clockwork crow), a faint
brass ring (very short comb) - same settings in every film forever (consistency rule).
  from rook_voice import voice_track
  voice_track([(t0, t1, "Hold the bar!"), ...], total_seconds, "voice.wav")  -> 48 kHz mono wav, lines start at t0
"""
import os, re, wave, subprocess, tempfile, urllib.request, tarfile
import numpy as np

SPEAKER = 148
SEMITONES = 2.0
MODEL_URL = "https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-libritts-high.tar.gz"
CACHE = os.path.join(tempfile.gettempdir(), "rook_voice_model")
SR = 48000
_voice = None


def _load():
    global _voice
    if _voice is not None:
        return _voice
    onnx = os.path.join(CACHE, "en-us-libritts-high.onnx")
    if not os.path.exists(onnx):
        os.makedirs(CACHE, exist_ok=True)
        tgz = os.path.join(CACHE, "v.tgz")
        urllib.request.urlretrieve(MODEL_URL, tgz)
        with tarfile.open(tgz) as t:
            t.extractall(CACHE)
    try:
        from piper_tts import PiperVoice
    except ImportError:
        subprocess.run(["pip", "install", "-q", "--break-system-packages", "piper-tts"], check=True)
        from piper_tts import PiperVoice
    _voice = PiperVoice.load(onnx)
    return _voice


def _is_whisper(text):
    t = text.strip().lower()
    return t.startswith("...") or "don't move" in t or "not a sound" in t or "shh" in t or "quiet" in t


def _say(text):
    from piper_tts.config import SynthesisConfig
    v = _load()
    whisper = _is_whisper(text)
    clean = re.sub(r"\.{3}", ", ", text).strip(" ,")
    cfg = SynthesisConfig(speaker_id=SPEAKER, length_scale=1.12 if whisper else 0.92, noise_scale=0.5, noise_w_scale=0.7)
    d = tempfile.mkdtemp(); raw = os.path.join(d, "r.wav"); out = os.path.join(d, "o.wav")
    with wave.open(raw, "wb") as w:
        v.synthesize_wav(clean, w, syn_config=cfg)
    sr0 = wave.open(raw).getframerate(); k = 2 ** (SEMITONES / 12)
    vol = 0.55 if whisper else 1.0
    # pitch up without changing speed, brass ring = tiny comb (1.3 ms) mixed low, gentle high-pass, whisper = quieter + airier
    af = (f"asetrate={int(sr0 * k)},aresample={SR},atempo={1 / k:.5f},highpass=f=140,"
          f"aecho=0.8:0.35:1.3:0.25,volume={vol}" + (",highpass=f=300,treble=g=4" if whisper else ""))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ac", "1", "-ar", str(SR), out], check=True)
    with wave.open(out) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a


def _hum(semi, length, cut=False):
    """ROOK'S BRAVE HUM (RUNBOOK 2026-12-08): a soft whispered "Hm." take, pitched by `semi` semitones (D-F-A = 0, +3, +7
    relative to his own hum), trimmed to `length` s. cut=True = the Hush swallows it: no fade-out, it just stops."""
    a = _say("...Hm.")
    nz = np.nonzero(np.abs(a) > 0.02 * max(1e-6, float(np.abs(a).max())))[0]
    if len(nz): a = a[nz[0]:nz[-1] + 1]
    if semi:
        d = tempfile.mkdtemp(); i_ = os.path.join(d, "i.wav"); o_ = os.path.join(d, "o.wav")
        with wave.open(i_, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
        k = 2 ** (semi / 12)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i_, "-af", f"asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f}",
                        "-ac", "1", "-ar", str(SR), o_], check=True)
        with wave.open(o_) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = int(length * SR)
    if len(a) < n:   # hold the hum: loop the middle of the take softly
        mid = a[len(a) // 4: 3 * len(a) // 4] if len(a) > 400 else a
        while len(a) < n: a = np.concatenate([a, mid])
    a = a[:n].copy(); fi = min(len(a), int(0.03 * SR)); a[:fi] *= np.linspace(0, 1, fi)
    if not cut:
        fo = min(len(a), int(0.08 * SR)); a[-fo:] *= np.linspace(1, 0, fo)
    return a * 0.8


def voice_track(lines, total, out_wav, hums=None):
    """hums (optional, film.json "hums"): [[t0, semitones, length_s, cut(0/1)], ...] = Rook's brave hum notes."""
    buf = np.zeros(int(total * SR) + SR, np.float32)
    for t0, t1, text in lines:
        a = _say(text)
        i = int(max(0, t0) * SR); j = min(len(buf), i + len(a))
        buf[i:j] += a[: j - i]
    for h in (hums or []):
        a = _hum(h[1], h[2], bool(h[3]) if len(h) > 3 else False)
        i = int(max(0, h[0]) * SR); j = min(len(buf), i + len(a))
        buf[i:j] += a[: j - i]
    peak = max(1e-6, float(np.abs(buf).max())); buf = buf / peak * 0.89
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((buf[: int(total * SR)] * 32767).astype(np.int16).tobytes())
    return out_wav


def mix_over(video_or_audio_in, voice_wav, out_path, duck=0.45):
    """Put the voice over an existing soundtrack; the music/effects dip while Rook talks (sidechain)."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video_or_audio_in, "-i", voice_wav, "-filter_complex",
                    f"[0:a]aresample={SR}[m];[1:a]asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[d];"
                    f"[d]volume=1.0[dm];[dm][v2]amix=inputs=2:weights=1 1.15:normalize=0,alimiter=limit=0.89:level=false[a]",
                    "-map", "0:v?", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", out_path], check=True)
    return out_path


if __name__ == "__main__":
    import sys
    voice_track([(0.3, 2.0, "Hold the bar!"), (2.6, 4.2, "Full steam, everyone!"), (5.0, 7.5, "...Don't move.")], 8, sys.argv[1] if len(sys.argv) > 1 else "rook_test.wav")
