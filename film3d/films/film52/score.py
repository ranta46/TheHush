import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch shift
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    # Film 57 "Under the Roof" - NEW SCORE BED (DATA RULE 4): a sustained low two-drone bed from frame 0 (no dip in 0-3 s),
    # a slow birch-wood creak pulse instead of the rolling-train bed of Films 55/56, and a halt-lamp hum.
    rr = random.Random(57)
    STEPS = [1.0, 2.2, 5.7, 9.8, 13.6]
    BLINK = [1.0, 2.2, 5.7, 13.6]
    NOSTEP = [8.1, 13.0]                                                             # blinks under the roof: click only, NO boom
    import gloamrun_sound as GS
    def steady(d, base):                                                             # a drone already at full level at its first sample (no 1.2 s fade-in)
        return S.drone(d + 1.2, base)[int(1.2 * GS.SR):]
    S.add(steady(3.4, 31), 0, 0.5)                                                   # its hum: loud and steady under the face at frame 0
    S.add(steady(3.4, 43), 0, 0.2)                                                   # + a fifth above it (bed never drops in 0-3 s)
    S.add(S.wind(dur, 0.45), 0, 0.1)                                                 # birch wind
    for k in range(int(dur / 1.9)):                                                  # birch trunks creak, slow pulse
        t = 0.4 + k * 1.9 + rr.uniform(-0.1, 0.1)
        if not (9.6 <= t < 10.0): S.add(S.pluck(33 + rr.choice((0, 2, 3)), 0.9), t, 0.05, rr.uniform(-0.7, 0.7))
    S.train_rhythm(0.0, 2.2, period=0.36, gain=0.11)                                 # the car rolling into the halt (slowing)
    for t in BLINK + NOSTEP: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)   # his lamp-eye click off / on
    for i, t in enumerate(STEPS):
        g = 0.62 + 0.05 * i
        S.add(S.thump(), t - 0.02, g)                                                # FOOTSTEP boom
        for k in range(4): S.add(S.clack(), t + 0.03 + k * 0.05, 0.09 * (1 - k / 5), rr.uniform(-0.5, 0.5))   # the halt rattles
    S.add(S.clack(), 0.95, 0.3, 0.0); S.add(S.wind(1.2, 1.2), 0.95, 0.09)           # brakes bite
    S.add(S.thump(), 1.6, 0.28)                                                      # the jolt - the toy flies out of her lap
    for k in range(5): S.add(S.clack(), 2.1 + k * 0.28, 0.06 * (1 - k / 6), -0.5)   # it skitters down the icy platform
    S.add(S.drone(6.5, 34), 3.2, 0.22)
    S.add(S.pluck(72, 0.4), 3.6, 0.1)                                                # insert: the toy horse (warm note)
    S.add(S.pluck(79, 0.3), 4.95, 0.08)                                              # MEET AGAIN (a): the nod
    for k in range(7): S.add(S.clack(), 5.5 + k * 0.2, 0.05, rr.uniform(-0.3, 0.3))   # running feet on the platform
    S.add(S.heartbeat(), 8.3, 0.2)
    S.silence_music(9.6, 10.0, 1.0)                                                  # the halt lamp dies: black + silence (step 4 in it)
    S.add(S.stinger(), 10.0, 0.5); S.add(S.drone(1.2, 31), 10.0, 0.35)             # right above him
    for k in range(6): S.add(S.wind(0.3, 0.6), 9.85 + k * 0.12, 0.05)               # roof snow sliding down
    S.add(S.clack(), 12.0, 0.2, -0.3)                                                # he grabs it
    for k in range(6): S.add(S.clack(), 12.2 + k * 0.19, 0.06, rr.uniform(-0.3, 0.3))   # running back
    S.add(S.whistle(1.4), 14.2, 0.35)                                                # whistle
    S.add(S.thump(), 14.5, 0.25)                                                     # couplings jolt
    S.train_rhythm(14.7, 25.9, period=0.42, gain=0.13)                               # rolling away past it
    for i, t in enumerate((14.6, 14.68, 14.76)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.12)
    S.add(S.pluck(76, 0.5), 18.32, 0.1)                                              # the horse back in her hands
    S.add(S.wind(0.5, 0.4), 18.5, 0.06)                                              # she turns over in her sleep (blanket rustle)
    S.add(_pitch(S.clack(), -2.0), 19.3, 0.35, 0.0)                                  # NOBODY SAW: one soft tick (with the cap shrug)
    S.add(S.clack(), 21.1, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(21.8, 22.9, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (22.1, 22.22, 22.34): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st)
    S.silence_music(25.3, 25.9, 0.8)                                                 # the WISH: no answer
    S.add(_pitch(S.clack(), -2.0), 25.9, 0.5, 0.0)                                   # one slow sad tick (-2 st)
    S.add(steady(dur - 26.0 + 2.0, 31), 26.0, 0.5)                                  # tail = frame 0's hum at the same level (seamless loop)
    S.add(steady(dur - 26.0 + 2.0, 43), 26.0, 0.2)
    S.add(S.peep(), 10.0, 0.18)                                                      # DEW (b) starts to peep -> cut off by Rook's wing
    S.add(S.peep(), 23.65, 0.3)                                                      # DEW (c) after "...Not a word."
    S.add(S.peep(), 25.6, 0.35)                                                      # DEW (d) WISH: the only answer from the dark
