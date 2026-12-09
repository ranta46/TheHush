import random
def score(S, dur):
    rr = random.Random(41)
    STEPS = [3.4 + 1.3 * k for k in range(5)] + [18.9 + 1.3 * k for k in range(6)]   # its footsteps (same as the picture)
    LGRP = [4.4, 5.6, 6.8, 8.0, 9.0]                                                 # orchard lanterns die row by row
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # night orchard, wind in bare branches
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.4), 0.15, 0.35)                  # its hum FIRST (eyes open at 0.8 s)
    S.add(S.pluck(86, 0.12), 0.45, 0.06, -0.5)                                       # the warning: the far lantern goes out (almost nothing)
    for k in range(int(9.3 / 0.9)):                                                  # wheels creeping, steam off (very soft)
        S.add(S.clack(), 0.4 + k * 0.9, 0.05, 0.3)
    for i, t in enumerate(STEPS):                                                    # its steps: coming, then going away
        S.add(S.thump(), t, 0.5 if i < 5 else max(0.15, 0.5 - 0.06 * (i - 5)))
    S.add(S.drone(6.5, 34), 3.0, 0.22)
    for i, t in enumerate(LGRP):                                                     # each row of lanterns: a soft pluck dying away
        S.add(S.pluck(84 - 3 * i, 0.25), t, 0.12 + 0.03 * i, rr.uniform(-0.4, 0.4))
    S.add(S.pluck(62, 0.3), 9.15, 0.2); S.add(S.clack(), 9.35, 0.15)                # the head lamp flickers and dies
    S.add(S.drone(0.6, 33), 9.4, 0.5)                                                # it is close
    S.silence_music(9.95, 11.0, 1.0)                                                 # it passes over: black and silent
    S.add(S.stinger(), 11.0, 0.6)                                                    # light: its face right above
    S.add(S.drone(4.0, 31), 11.0, 0.35)
    for k in range(4): S.add(S.heartbeat(), 12.9 + k * 0.6, 0.35)                    # it searches the trees for light
    for t in (13.6, 14.6): S.add(S.thump(), t, 0.35)
    S.add(S.drone(3.6, 33), 15.0, 0.3)
    for k in range(3): S.add(S.clack(), 17.2 + 0.33 * k, 0.08, -0.2)                 # the signal eye clicks down to 0.35
    S.add(S.bell(74, 2.0), 21.8, 0.18); S.add(S.bell(77, 2.0), 22.1, 0.16)           # wings open: still lit (D-F)
    S.add(S.bell(81, 2.4), 22.7, 0.2)                                                # lamps relit (A)
    for k in range(3): S.add(S.clack(), 22.7 + 0.1 * k, 0.12, 0.3)
    S.train_rhythm(22.9, 26.4, 0.45, 0.12)                                           # away, rolling
    S.add(S.drone(dur - 26.6, 36), 26.6, 0.5); S.add(S.shh(0.6), 26.7, 0.35)       # loop: shot 1 sound
    S.add(S.pluck(86, 0.12), 27.05, 0.06, -0.5)                                      # the warning again on the rewatch
