import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch up (shorter, brighter tick)
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    rr = random.Random(48)
    BLINKS = [(0.12, 0.27), (2.45, 2.60), (4.85, 5.00), (7.25, 7.40), (9.65, 9.80)]
    STEPS = [b for a, b in BLINKS] + [11.5]
    S.add(S.wind(dur, 0.3), 0, 0.1)                                                  # snow wind round the iron walkway
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.0), 0.0, 0.2)                    # its hum from frame 0
    for k in range(int(11.0 / 0.5)): S.add(S.clack(), 0.3 + k * 0.5, 0.03, 0.4)     # Rook's back key ticking (quiet)
    for a, b in BLINKS: S.add(S.clack(), a, 0.3, -0.2); S.add(S.clack(), b - 0.02, 0.2, -0.2)   # clockwork click: lamp off / on
    for i, t in enumerate(STEPS):
        S.add(S.thump(), t - 0.03, 0.55 + 0.04 * i)                                  # a step (boom), louder each time
        for k in range(5): S.add(S.clack(), t + k * 0.045, 0.12 * (1 - k / 6), rr.uniform(-0.5, 0.5))   # the windows rattle
        S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))   # the lamps swing (tink)
    S.add(S.drone(5.0, 34), 2.6, 0.22)
    for k in range(6): S.add(S.clack(), 4.3 + k * 0.42, 0.06, -0.3)                 # his little feet on the iron boards
    for i, t in enumerate((5.0, 5.08, 5.16)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.08)   # D-F-A: it turns to HIS lamp
    S.add(S.heartbeat(), 9.9, 0.25); S.add(S.heartbeat(), 10.45, 0.3)
    S.silence_music(11.0, 12.0, 1.0)                                                 # black and silent
    S.add(S.stinger(), 12.0, 0.6); S.add(S.drone(1.8, 31), 12.0, 0.35)             # light: it fills the last window
    for k in range(9): S.add(S.clack(), 13.85 + k * 0.18, 0.05, 0.2)                # he runs back in the dark
    S.add(S.whistle(1.2), 15.2, 0.25)                                                # the last car pulls out
    S.train_rhythm(15.6, 22.0, period=0.34, gain=0.11)
    S.add(S.clack(), 19.0, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(19.5, 20.6, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (19.8, 19.92, 20.04): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st, louder than normal)
    S.add(S.drone(dur - 22.0, 36), 22.0, 0.5); S.add(S.shh(0.5), 22.0, 0.2)        # loop: shot 1 sound
