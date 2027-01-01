import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch shift (shorter, brighter tick / longer, lower tick)
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    rr = random.Random(55)
    STEPS = [0.25, 2.0, 6.6, 8.2, 9.8, 17.1]
    BLINK = [0.25, 2.0, 6.6, 8.2, 17.1]
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # snow wind (open car)
    S.train_rhythm(0.0, 1.5, period=0.3, gain=0.14)                                  # rolling at frame 0 (= loop tail)
    S.add(S.drone(1.6, 36), 0, 0.3)                                                  # its hum under frame 0
    for t in BLINK: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)   # clockwork click: eye off / on
    for i, t in enumerate(STEPS):
        g = 0.3 if t == 17.1 else (0.6 + 0.04 * i)
        S.add(S.thump(), t - 0.02, g)                                                # FOOTSTEP boom
        if t < 9.0:
            for k in range(4): S.add(S.clack(), t + 0.03 + k * 0.05, 0.1 * (1 - k / 5), rr.uniform(-0.5, 0.5))   # the car rattles
    S.add(S.clack(), 0.36, 0.35, 0.0); S.add(S.wind(1.2, 1.2), 0.36, 0.1)           # brakes bite (squeal-ish hiss)
    S.add(S.thump(), 1.15, 0.3)                                                      # the jolt - the mitten flies
    S.add(S.pluck(84, 0.3), 1.2, 0.08, -0.4)                                         # soft 'pff' of the mitten
    S.add(S.drone(6.0, 34), 2.0, 0.22)
    S.add(S.pluck(72, 0.4), 3.6, 0.1)                                                # insert: the mitten in the snow (warm note)
    S.add(S.pluck(79, 0.3), 4.95, 0.08)                                              # MEET AGAIN (a): the nod
    S.add(S.heartbeat(), 7.4, 0.22)
    S.add(S.thump(), 7.95, 0.18)                                                     # he drops into the print
    S.silence_music(9.6, 10.0, 1.0)                                                  # the moon goes out: black + silence (step 5 in it)
    S.add(S.stinger(), 10.0, 0.5); S.add(S.drone(1.2, 31), 10.0, 0.35)             # right above him
    S.add(S.clack(), 12.62, 0.2, -0.3)                                               # he grabs it
    for k in range(6): S.add(S.clack(), 12.95 + k * 0.2, 0.06, rr.uniform(-0.3, 0.3))   # running feet on snow
    S.add(S.whistle(1.4), 14.4, 0.35)                                                # whistle
    S.add(S.thump(), 14.5, 0.25)                                                     # couplings jolt
    S.train_rhythm(14.7, 25.9, period=0.42, gain=0.14)                               # rolling away past its legs
    for i, t in enumerate((14.6, 14.68, 14.76)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.12)
    S.add(_pitch(S.clack(), -2.0), 18.3, 0.35, 0.0)                                  # the RETURN: one soft tick
    S.add(S.pluck(76, 0.5), 18.32, 0.1)
    S.add(S.clack(), 21.1, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(21.8, 22.9, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (22.1, 22.22, 22.34): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st)
    S.silence_music(25.3, 25.9, 0.8)                                                 # the WISH: no answer
    S.add(_pitch(S.clack(), -2.0), 25.9, 0.5, 0.0)                                   # one slow sad tick (-2 st)
    S.train_rhythm(26.0, dur, period=0.3, gain=0.14)                                 # tail = frame 0's rolling (loop)
    S.add(S.drone(dur - 26.0, 36), 26.0, 0.3)
