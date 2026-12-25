import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch up (shorter, brighter tick)
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    rr = random.Random(54)
    STEPS = [0.25, 2.6, 3.6, 5.4, 6.6, 15.3]
    BLINK = [0.25, 2.6, 3.6, 5.4, 10.95, 11.55, 15.3]                               # his lamp-eye stutters dark (10.95 / 11.55 = no step: the fire holds it)
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # snow wind outside (same as Film 45)
    S.add(S.drone(2.0, 36), 0, 0.45)                                                 # its hum under frame 0 (= loop tail)
    for k in range(int(10.0 / 0.5)): S.add(S.clack(), 0.5 + k * 0.5, 0.03, 0.4)     # Rook's back key ticking (quiet)
    for t in BLINK: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)   # clockwork click: eye off / on
    for i, t in enumerate(STEPS):
        g = 0.3 if t == 15.3 else (0.6 + 0.04 * i)
        S.add(S.thump(), t - 0.02, g)                                                # FOOTSTEP boom (the far one quieter)
        if t != 15.3:
            for k in range(5): S.add(S.clack(), t + 0.03 + k * 0.045, 0.13 * (1 - k / 6), rr.uniform(-0.5, 0.5))   # the window rattles
            S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))   # lamps swing (tink)
    S.add(S.drone(5.5, 34), 0.3, 0.22)
    S.add(S.heartbeat(), 5.6, 0.25)
    S.silence_music(6.0, 7.1, 1.0)                                                   # the oil lamps gutter out: black and silent (one step in it)
    S.add(S.stinger(), 7.1, 0.55); S.add(S.drone(1.6, 31), 7.1, 0.35)              # embers: right at the glass
    S.add(S.clack(), 10.15, 0.5, 0.3); S.add(S.pluck(60, 0.5), 10.18, 0.12, 0.3)    # the stove door bangs open
    S.add(S.wind(2.5, 1.0), 10.2, 0.18, 0.3)                                         # the fire roars up
    for t in (10.95, 11.55): S.add(S.pluck(67, 0.4), t + 0.05, 0.1)                 # blink... and nothing (warm pluck = the fire held it)
    S.add(S.whistle(1.4), 12.2, 0.35)                                                # the train's whistle
    S.add(S.thump(), 12.3, 0.25)                                                     # the jolt (couplings)
    S.train_rhythm(12.6, 21.4, period=0.42, gain=0.14)                               # pulling away
    for i, t in enumerate((12.4, 12.48, 12.56)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.12)   # D-F-A: we're going
    S.add(S.clack(), 18.1, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(18.8, 19.9, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (19.1, 19.22, 19.34): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st)
    S.silence_music(21.5, dur, 0.9)                                                  # back to frame 0: near silence
    S.add(S.drone(dur - 21.5, 36), 21.5, 0.45)                                       # its hum (same as frame 0 -> loop)
