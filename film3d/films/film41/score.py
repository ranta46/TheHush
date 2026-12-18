import random
def score(S, dur):
    rr = random.Random(46)
    LOOKS = [0.25, 2.70, 5.30]                                                       # each time the lamp comes back on: a new LOOK (count)
    BLINKS = [(0.15, 0.25), (2.45, 2.70), (5.05, 5.30)]
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # snow wind round the signal box
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.0), 0.0, 0.2)                    # its hum from frame 0
    for k in range(int(7.6 / 0.5)): S.add(S.clack(), 0.3 + k * 0.5, 0.03, 0.4)      # Rook's back key ticking (quiet)
    for a, b in BLINKS: S.add(S.clack(), a, 0.3, -0.2); S.add(S.clack(), b - 0.02, 0.2, -0.2)   # clockwork click: lamp off / on
    S.add(S.thump(), 0.25, 0.35)                                                     # look 1: eyes open (soft boom)
    for t in LOOKS[1:]:
        S.add(S.thump(), t - 0.1, 0.6)                                               # a step in the dark (boom)
        for k in range(5): S.add(S.clack(), t - 0.07 + k * 0.045, 0.12 * (1 - k / 6), rr.uniform(-0.5, 0.5))   # the windows rattle
    for t in LOOKS: S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.06, rr.uniform(-0.4, 0.4))
    S.add(S.drone(5.0, 34), 2.7, 0.22)
    S.add(S.thump(), 7.85, 0.3); S.add(S.clack(), 7.88, 0.35, 0.2)                 # the big lever thrown
    S.add(S.stinger(), 7.9, 0.45)                                                    # FIFTY RED EYES light up
    for i, t in enumerate((8.0, 8.08, 8.16)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.1)   # D-F-A
    S.train_rhythm(9.6, 17.5, period=0.21, gain=0.12)                                # the last train under the box
    S.add(S.heartbeat(), 10.4, 0.25); S.add(S.heartbeat(), 10.9, 0.3)
    S.add(S.clack(), 11.12, 0.4, -0.3)                                               # the lever snaps back
    S.silence_music(11.2, 12.2, 1.0)                                                 # black and silent
    S.add(S.thump(), 11.7, 0.75)                                                     # one step in the black
    S.add(S.stinger(), 12.2, 0.6); S.add(S.drone(1.8, 31), 12.2, 0.35)             # light: it leans over his window
    S.add(S.clack(), 13.95, 0.35, 0.2); S.add(S.thump(), 14.0, 0.3)                # foot kicks the lever back on
    S.add(S.whistle(1.2), 15.2, 0.25)                                                # the last car away
    S.add(S.clack(), 17.1, 0.12, 0.3)                                                # hmph foot kick
    S.add(S.drone(dur - 24.0, 36), 24.0, 0.5); S.add(S.shh(0.5), 24.0, 0.2)        # loop: shot 1 sound
