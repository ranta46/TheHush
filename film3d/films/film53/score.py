import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch shift
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    # Film 58 "The Lever" - score bed differs from Film 57: rolling train from frame 0 (moving opener) over a low single drone,
    # a signal-box telegraph bell motif, the points CLANG on step 4, and wind in the pines.
    rr = random.Random(58)
    import gloamrun_sound as GS
    def steady(d, base):
        return S.drone(d + 1.2, base)[int(1.2 * GS.SR):]
    STEPS = [0.25, 2.0, 5.7, 9.8, 13.6]
    BLINK = [0.25, 2.0, 5.7, 13.6]
    S.train_rhythm(0.0, 1.7, period=0.3, gain=0.15)                                  # rolling at frame 0 (= loop tail)
    S.add(steady(2.6, 36), 0, 0.34)                                                  # its hum under frame 0 (steady, no fade-in)
    S.add(S.wind(dur, 0.6), 0, 0.11)                                                 # wind in the pines
    for t in BLINK: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)
    for i, t in enumerate(STEPS):
        S.add(S.thump(), t - 0.02, 0.62 + 0.05 * i)                                  # FOOTSTEP boom
        for k in range(4): S.add(S.clack(), t + 0.03 + k * 0.05, 0.09 * (1 - k / 5), rr.uniform(-0.5, 0.5))
    S.add(S.clack(), 0.32, 0.35, 0.0); S.add(S.wind(1.2, 1.2), 0.32, 0.1)           # brakes bite
    S.add(S.thump(), 1.0, 0.28)                                                      # the jolt - the glasses fly
    S.add(S.pluck(91, 0.15), 1.55, 0.08, -0.4)                                       # they land in the snow (tiny glassy tink)
    for k in range(2): S.add(S.bell(86, 0.6), 2.6 + k * 0.22, 0.05, 0.6)            # the signal box's telegraph bell
    S.add(steady(6.0, 33), 2.0, 0.2)
    S.add(S.pluck(74, 0.4), 3.6, 0.1)                                                # insert: the glasses
    S.add(S.pluck(79, 0.3), 4.95, 0.08)                                              # MEET AGAIN (a): the nod
    for k in range(6): S.add(S.clack(), 5.5 + k * 0.21, 0.05, rr.uniform(-0.3, 0.3))   # running on the snow
    for k in range(5): S.add(S.clack(), 8.65 + k * 0.11, 0.08, -0.2)                # straining at the lever: it only rattles
    S.add(S.heartbeat(), 8.6, 0.2)
    S.silence_music(9.6, 10.0, 1.0)                                                  # his long blink: black + silence
    S.add(S.bass(31, 1.2), 9.82, 0.35); S.add(S.bell(55, 1.6), 9.84, 0.22)          # the points CLANG over under its foot
    S.add(S.stinger(), 10.0, 0.5); S.add(S.drone(1.2, 31), 10.0, 0.35)
    S.add(S.bell(81, 1.2), 11.2, 0.1, 0.5)                                           # the signal turns green (a bright ding)
    for k in range(6): S.add(S.clack(), 12.4 + k * 0.18, 0.06, rr.uniform(-0.3, 0.3))   # running back
    S.add(S.whistle(1.4), 14.2, 0.35)
    S.add(S.thump(), 14.5, 0.25)
    S.train_rhythm(14.7, 25.9, period=0.42, gain=0.13)
    for k in range(3): S.add(S.clack(), 15.9 + k * 0.09, 0.2, 0.3)                  # over the points onto the branch
    for i, t in enumerate((14.6, 14.68, 14.76)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.12)
    S.add(S.pluck(76, 0.5), 18.32, 0.1)                                              # the glasses back on his nose
    S.add(S.wind(0.4, 0.5), 18.6, 0.05)                                              # grandpa's sleepy breath
    S.add(_pitch(S.clack(), -2.0), 19.3, 0.35, 0.0)                                  # NOBODY SAW: one soft tick
    S.add(S.clack(), 21.1, 0.12, 0.3)
    S.silence_music(21.8, 22.9, 0.7)
    tk = _pitch(S.clack(), 2.0)
    for t in (22.1, 22.22, 22.34): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st)
    S.silence_music(25.3, 25.9, 0.8)
    S.add(_pitch(S.clack(), -2.0), 25.9, 0.5, 0.0)
    S.train_rhythm(26.0, dur, period=0.3, gain=0.15)                                 # tail = frame 0's rolling (loop)
    S.add(steady(dur - 26.0 + 2.0, 36), 26.0, 0.34)
    S.add(S.peep(), 10.0, 0.18)                                                      # DEW (b) starts to peep -> cut off by Rook's wing
    S.add(S.peep(), 23.65, 0.3)                                                      # DEW (c) after "...Not a word."
    S.add(S.peep(), 25.6, 0.35)                                                      # DEW (d) WISH: the only answer from the dark
