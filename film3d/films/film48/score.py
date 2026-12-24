import random
import numpy as np
def _pitch(sig, semis):                                                              # resample = pitch up (shorter, brighter tick)
    r = 2 ** (semis / 12.0); idx = np.arange(0, len(sig) - 1, r)
    return np.interp(idx, np.arange(len(sig)), sig)
def score(S, dur):
    rr = random.Random(53)
    BLINKS = [(2.25, 2.40), (4.15, 4.30), (5.75, 5.90)]
    LB = [(10.85, 11.0), (14.45, 14.6)]
    STEPS = [0.25, 2.40, 4.30, 5.90, 7.3, 11.0, 14.6]
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # wind over the frozen lake
    S.add(S.drone(2.5, 29), 0, 0.42)                                                 # its hum under frame 0 (same as Night 1's last second = seamless loop)
    for k in range(int(9.0 / 0.5)): S.add(S.clack(), 0.5 + k * 0.5, 0.03, 0.4)      # Rook's back key ticking (quiet)
    for a, b in BLINKS + LB: S.add(S.clack(), a, 0.3, -0.2); S.add(S.clack(), b - 0.02, 0.2, -0.2)   # click: lamp off / on
    for i, t in enumerate(STEPS):
        S.add(S.thump(), t - 0.03, 0.6 + 0.05 * i)                                   # a step (boom), louder each time
        for k in range(4): S.add(S.clack(), t + 0.03 + k * 0.05, 0.1 * (1 - k / 5), rr.uniform(-0.6, 0.6))   # snow crunch
        S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))   # the hanging lamp swings (tink)
    S.add(S.drone(4.5, 34), 2.4, 0.22)
    S.add(S.clack(), 5.0, 0.5, 0.2); S.add(S.pluck(88, 0.3), 5.02, 0.08, 0.2)        # the coupling pin pops out (clunk + ring)
    S.add(S.heartbeat(), 6.0, 0.25)
    S.silence_music(7.0, 7.6, 1.0)                                                   # black and silent (one step in it)
    S.add(S.stinger(), 7.6, 0.55); S.add(S.drone(1.6, 31), 7.6, 0.35)              # embers: it is right over him
    S.train_rhythm(9.6, 17.5, period=0.42, gain=0.06)                                # the dark train rolls away (no engine, wheels only)
    S.add(S.drone(5.0, 33), 10.9, 0.2)
    S.add(S.stinger(), 14.6, 0.7)                                                    # its face slams the empty door
    for k in range(6): S.add(S.pluck(100 - rr.randrange(6), 0.2), 14.65 + k * 0.06, 0.04, rr.uniform(-0.5, 0.5))   # glass rattles
    for i, t in enumerate((16.0, 16.15, 16.3)): S.add(S.bell((74, 77, 81)[i], 2.5), t, 0.1)   # D-F-A: away
    S.add(S.clack(), 19.0, 0.12, 0.3)                                                # hmph foot kick
    S.silence_music(19.5, 20.6, 0.7)                                                 # 0.3 s silence, then the honest key
    tk = _pitch(S.clack(), 2.0)
    for t in (19.8, 19.92, 20.04): S.add(tk, t, 1.1, 0.0)                           # THREE FAST TICKS (+2 st)
    S.silence_music(21.9, dur, 0.9)                                                  # the empty car goes dark: near silence (= frame 0)
    S.add(S.pluck(93, 0.4), 21.92, 0.04, 0.2)                                        # the lamp's last tink
    S.add(S.drone(dur - 21.9, 29), 21.9, 0.42)                                       # its hum (same as frame 0 -> loop)
