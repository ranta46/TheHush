import random
def score(S, dur):
    rr = random.Random(38)
    STEPS1 = [3.4 + 1.4 * k for k in range(7)]; STEPS2 = [21.0, 22.4, 23.8]          # its footsteps (same times as the picture)
    MOVE_ON = [t for t in STEPS1 if t > 7.0] + [21.0, 22.4]                          # the train creeps only on these
    def motif(t0):                                                                   # ROOK'S MOTIF: tick, tick, cap tap on D-F-A
        S.add(S.clack(), t0, 0.35, 0.1); S.add(S.bell(74, 1.6), t0, 0.22, -0.2)
        S.add(S.clack(), t0 + 0.25, 0.35, 0.1); S.add(S.bell(77, 1.6), t0 + 0.25, 0.22, 0.0)
        S.add(S.bell(81, 2.2), t0 + 0.62, 0.26, 0.2)
    def crackle(t0, t1, n, g):                                                       # dry leaves under the wheels
        for k in range(n): S.add(S.clack(), rr.uniform(t0, t1), g * rr.uniform(0.5, 1.0), rr.uniform(-0.5, 0.5))
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # still forest, faint wind
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.4), 0.15, 0.35)                  # its hum FIRST (eyes open at 0.8 s)
    motif(1.25)                                                                      # his first moment, under the hook
    S.train_rhythm(0.0, 6.0, 0.6, 0.05)
    crackle(2.6, 6.2, 34, 0.16)                                                      # every wheel crackles
    for t in STEPS1: S.add(S.thump(), t, 0.55)                                       # its only sound: its step
    S.add(S.drone(10.0, 34), 3.0, 0.25)
    for t in MOVE_ON: crackle(t + 0.03, t + 0.55, 7, 0.14)                           # the crackle hides inside each thump
    for k in range(4): S.add(S.heartbeat(), 13.2 + k * 0.6, 0.35)                    # it stopped stepping
    S.add(S.drone(3.0, 33), 13.0, 0.4)
    for k in range(4): S.add(S.clack(), 15.0 + 0.2 * k, 0.12, 0.3)                   # the lamps flicker out
    S.silence_music(16.0, 17.2, 1.0)                                                 # 16.0-17.2: black and silent (it passes over)
    S.add(S.stinger(), 17.2, 0.9); S.add(S.drone(3.2, 31), 17.2, 0.5)               # THE sting: its face right behind Rook
    for t in (18.0, 18.7, 19.4): S.add(S.heartbeat(), t, 0.45)
    for t in STEPS2: S.add(S.thump(), t, 0.5)                                        # it walks away
    for k in range(10): S.add(S.clack(), 22.8 + 0.1 * k, 0.08, -0.3)                # lamps back on
    S.train_rhythm(23.4, 26.4, 0.45, 0.12)                                           # steam back on
    motif(25.6)                                                                      # the loop seam = the motif
    S.add(S.drone(dur - 26.6, 36), 26.6, 0.5); S.add(S.shh(0.6), 26.7, 0.35)       # loop: shot 1 sound
