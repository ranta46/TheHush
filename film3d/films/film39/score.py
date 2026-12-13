import random
def score(S, dur):
    rr = random.Random(44)
    STEPS = [0.6, 2.5, 3.5, 4.4, 6.3, 10.4]                                          # one boom per step (6 = the count)
    BLINK = [2.5, 3.5, 4.4, 6.3, 14.1, 14.7]                                         # his eye stutters dark just before (last 2 = no step)
    LANT = [6.8, 8.2, 9.2]                                                           # sill lanterns lit
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # snow wind outside
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.0), 0.0, 0.25)                   # its hum FIRST (no face yet)
    for k in range(int(9.6 / 0.5)): S.add(S.clack(), 0.25 + k * 0.5, 0.03, 0.4)     # Rook's back key ticking (quiet)
    for t in BLINK: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)   # clockwork click: eye off / on
    for i, t in enumerate(STEPS):
        g = 0.6 if i < 5 else 0.75
        S.add(S.thump(), t, g)                                                       # FOOTSTEP boom
        for k in range(5): S.add(S.clack(), t + 0.03 + k * 0.045, 0.13 * (1 - k / 6), rr.uniform(-0.5, 0.5))   # the window rattles
        S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))
    S.add(S.drone(6.5, 34), 2.6, 0.22)
    for t in LANT: S.add(S.clack(), t - 0.05, 0.2, 0.2); S.add(S.pluck(67, 0.4), t, 0.12)   # lantern lit (click + warm pluck)
    S.add(S.heartbeat(), 8.7, 0.25); S.add(S.heartbeat(), 9.3, 0.3)
    S.silence_music(9.7, 10.9, 1.0)                                                  # every light gutters: black and silent
    S.add(S.stinger(), 10.9, 0.6)                                                    # light: right at the glass
    S.add(S.drone(2.6, 31), 10.9, 0.35)
    for i, t in enumerate((13.6, 13.68, 13.76)): S.add(S.bell((74, 77, 81)[i], 2.0), t, 0.15)   # lanterns up full: D-F-A
    S.add(S.drone(2.0, 33), 14.0, 0.15)                                              # it strains... and can't move (no boom)
    S.add(S.clack(), 16.0, 0.12, 0.3)                                                # hmph foot kick
    S.add(S.drone(dur - 24.0, 36), 24.0, 0.5); S.add(S.shh(0.5), 24.0, 0.25)       # loop: shot 1 sound
