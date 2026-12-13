import random
def score(S, dur):
    rr = random.Random(45)
    STEPS = [0.6, 2.5, 3.5, 4.4, 11.2]                                               # one boom per step (5 = the count)
    BLINK = [2.5, 3.5, 4.4, 8.0, 8.6]                                                # his eye stutters dark just before (last 2 = no step: you watch it)
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # snow wind outside
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.0), 0.0, 0.25)                   # its hum FIRST (no face yet)
    for k in range(int(10.4 / 0.5)): S.add(S.clack(), 0.25 + k * 0.5, 0.03, 0.4)    # Rook's back key ticking (quiet)
    for t in BLINK: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)   # clockwork click: eye off / on
    for i, t in enumerate(STEPS):
        g = 0.6 if i < 4 else 0.75
        S.add(S.thump(), t, g)                                                       # FOOTSTEP boom
        for k in range(5): S.add(S.clack(), t + 0.03 + k * 0.045, 0.13 * (1 - k / 6), rr.uniform(-0.5, 0.5))   # the window rattles
        S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))
    S.add(S.drone(6.5, 34), 2.6, 0.22)
    for t in (8.0, 8.6): S.add(S.pluck(67, 0.4), t + 0.05, 0.1)                     # blink... and nothing (warm pluck = it held)
    S.add(S.heartbeat(), 9.6, 0.25); S.add(S.heartbeat(), 10.1, 0.3)
    S.silence_music(10.6, 11.7, 1.0)                                                 # the lamp gutters: black and silent
    S.add(S.stinger(), 11.7, 0.6)                                                    # light: right at the glass
    S.add(S.drone(2.0, 31), 11.7, 0.35)
    S.add(S.whistle(1.4), 13.8, 0.35)                                                # the train's whistle
    S.add(S.thump(), 13.9, 0.25)                                                     # the jolt (couplings)
    S.train_rhythm(14.2, 23.8, period=0.42, gain=0.14)                               # pulling away
    for i, t in enumerate((14.0, 14.08, 14.16)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.12)   # D-F-A: we're going
    S.add(S.clack(), 17.1, 0.12, 0.3)                                                # hmph foot kick
    S.add(S.drone(dur - 24.0, 36), 24.0, 0.5); S.add(S.shh(0.5), 24.0, 0.25)       # loop: shot 1 sound
