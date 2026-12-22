import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch up (shorter, brighter tick)
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    rr = random.Random(50)
    BLINKS = [(0.12, 0.27), (0.85, 1.00), (5.00, 5.15), (5.65, 5.80), (6.30, 6.45)]
    STEPS = [b for a, b in BLINKS] + [7.3, 10.4]
    S.add(S.wind(dur, 0.3), 0, 0.1)                                                  # wind over the frozen lake
    S.add(S.drone(2.5, 36), 0, 0.35)                                                 # its low hum under frame 0
    for k in range(int(7.0 / 0.5)): S.add(S.clack(), 0.3 + k * 0.5, 0.03, 0.4)      # Rook's back key ticking (quiet)
    for a, b in BLINKS: S.add(S.clack(), a, 0.3, -0.2); S.add(S.clack(), b - 0.02, 0.2, -0.2)   # clockwork click: lamp off / on
    for i, t in enumerate(STEPS):
        S.add(S.thump(), t - 0.03, 0.6 + 0.04 * i)                                   # a step (boom), louder each time
        for k in range(4): S.add(S.clack(), t + 0.03 + k * 0.05, 0.1 * (1 - k / 5), rr.uniform(-0.6, 0.6))   # ice cracks / snow
        if t < 9.0: S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))   # platform lamp swings (tink)
    S.add(S.drone(4.5, 34), 1.0, 0.22)
    for k in range(3): S.add(S.clack(), 3.95 + k * 0.2, 0.08, -0.3)                 # down the platform step
    for k in range(9): S.add(S.clack(), 4.45 + k * 0.25, 0.03, 0.3)                 # little steps on the sleepers
    S.add(S.heartbeat(), 6.6, 0.25)
    S.silence_music(7.0, 7.6, 1.0)                                                   # black and silent (one step in it)
    S.add(S.stinger(), 7.6, 0.6); S.add(S.drone(1.8, 31), 7.6, 0.35)               # embers: it is right over him
    S.add(S.shh(0.4), 9.4, 0.15)                                                     # wing over the lamp
    for k in range(14): S.add(S.clack(), 9.6 + k * 0.17, 0.04, 0.2)                 # he runs
    S.add(S.whistle(1.0), 10.9, 0.25)                                                # the train starts
    S.train_rhythm(11.2, 18.2, period=0.2, gain=0.13)
    S.add(S.clack(), 12.2, 0.15, 0.0)                                                # hop onto the platform
    for i, t in enumerate((12.4, 12.48, 12.56)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.08)   # D-F-A: his lamp shines back
    S.add(S.clack(), 19.0, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(19.5, 20.6, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (19.8, 19.92, 20.04): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st, louder than normal)
    S.add(S.drone(dur - 22.0, 36), 22.0, 0.35)                                       # loop: shot 1 sound
