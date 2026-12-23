import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch up (shorter, brighter tick)
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    rr = random.Random(52)
    BLINKS = [(0.12, 0.27), (0.85, 1.00), (3.45, 3.60), (5.00, 5.15), (6.30, 6.45)]
    STEPS = [b for a, b in BLINKS] + [7.3, 10.5]
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # wind at the cliff
    S.add(S.drone(2.5, 36), 0, 0.35)                                                 # its low hum under frame 0
    S.train_rhythm(1.5, 9.6, period=0.55, gain=0.07)                                  # the train creeping into the tunnel
    for k in range(int(9.0 / 0.5)): S.add(S.clack(), 0.3 + k * 0.5, 0.03, 0.4)      # Rook's back key ticking (quiet)
    for a, b in BLINKS: S.add(S.clack(), a, 0.3, -0.2); S.add(S.clack(), b - 0.02, 0.2, -0.2)   # clockwork click: eye off / on
    for i, t in enumerate(STEPS):
        S.add(S.thump(), t - 0.03, 0.6 + 0.05 * i)                                   # a step (boom), louder each time
        for k in range(4): S.add(S.clack(), t + 0.03 + k * 0.05, 0.1 * (1 - k / 5), rr.uniform(-0.6, 0.6))   # snow crunch
        if t < 7.0: S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))   # platform lamp swings (tink)
    S.add(S.drone(4.5, 34), 1.0, 0.22)
    S.add(S.heartbeat(), 6.0, 0.25)
    S.silence_music(7.0, 7.6, 1.0)                                                   # black and silent (one step in it)
    S.add(S.stinger(), 7.6, 0.55); S.add(S.drone(1.6, 31), 7.6, 0.35)              # embers: it is right over him
    S.add(S.stinger(), 10.5, 0.7)                                                    # its face slams the arch - too big
    for k in range(8): S.add(S.pluck(100 - rr.randrange(6), 0.2), 10.55 + k * 0.06, 0.04, rr.uniform(-0.5, 0.5))   # icicles shiver
    S.train_rhythm(10.6, 17.0, period=0.2, gain=0.13)                                # racing through the tunnel
    S.add(S.whistle(1.0), 12.9, 0.3)                                                 # out the far end
    for i, t in enumerate((13.2, 13.35, 13.5)): S.add(S.bell((74, 77, 81)[i], 2.5), t, 0.1)   # D-F-A: out
    S.train_rhythm(17.0, 21.0, period=0.32, gain=0.09)                               # slowing
    S.add(S.clack(), 19.0, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(19.5, 20.6, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (19.8, 19.92, 20.04): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st, louder than normal)
    S.silence_music(21.9, dur, 0.9)                                                  # NIGHT 1 sting: the lamp settles, near silence
    S.add(S.pluck(93, 0.4), 21.92, 0.04, 0.2)                                        # the lamp's last tink
    S.add(S.thump(), 22.47, 1.0); S.add(S.drone(dur - 22.45, 29), 22.45, 0.45)      # the eye opens: one low boom + its hum
