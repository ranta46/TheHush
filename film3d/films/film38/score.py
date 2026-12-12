import random
def score(S, dur):
    rr = random.Random(43)
    STEPS = [0.8, 2.0, 3.0, 6.6, 8.0, 9.2, 10.6]                                      # one boom per step (7 = the count)
    BLINK = [0.8, 2.0, 3.0, 6.6, 8.0, 9.2, 14.2]                                      # his lamp stutters dark just before
    LOFF = [5.0, 7.2, 8.6]                                                           # car lamps out
    S.add(S.wind(dur, 0.25), 0, 0.1)                                                 # frost wind outside
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.0), 0.0, 0.3)                    # its hum FIRST (eyes light at 0.4 s)
    for k in range(int(9.8 / 0.5)): S.add(S.clack(), 0.25 + k * 0.5, 0.03, 0.4)     # Rook's back key ticking (quiet)
    for t in BLINK: S.add(S.clack(), t - 0.15, 0.3, -0.2); S.add(S.clack(), t - 0.02, 0.18, -0.2)   # clockwork click: lamp off / on
    for i, t in enumerate(STEPS):
        g = 0.55 if i < 6 else 0.75
        S.add(S.thump(), t, g)                                                       # FOOTSTEP boom
        for k in range(5): S.add(S.clack(), t + 0.03 + k * 0.045, 0.14 * (1 - k / 6), rr.uniform(-0.5, 0.5))   # the glass rattles
        S.add(S.pluck(96 - rr.randrange(3), 0.25), t + 0.02, 0.05, rr.uniform(-0.4, 0.4))
    S.add(S.drone(6.5, 34), 3.2, 0.22)
    for t in LOFF: S.add(S.clack(), t - 0.05, 0.25, 0.2); S.add(S.pluck(60, 0.3), t, 0.12)   # pull-cord click, lamp dies
    S.add(S.heartbeat(), 8.6, 0.25); S.add(S.heartbeat(), 9.3, 0.3)
    S.silence_music(9.9, 11.0, 1.0)                                                  # his lamp stays dark: black and silent
    S.add(S.stinger(), 11.0, 0.6)                                                    # light: right at the glass
    S.add(S.drone(3.0, 31), 11.0, 0.35)
    S.add(S.clack(), 14.05, 0.3, -0.2); S.add(S.clack(), 14.18, 0.18, -0.2)          # one last blink -> empty
    S.add(S.drone(1.4, 38), 14.2, 0.12)                                              # its hum, far away, fading
    S.add(S.clack(), 15.65, 0.12, 0.3)                                               # hmph foot kick
    for i, t in enumerate((20.0, 20.2, 20.4)): S.add(S.bell((74, 77, 81)[i], 2.2), t, 0.16)   # lamps back on: D-F-A
    S.add(S.drone(dur - 26.6, 36), 26.6, 0.5); S.add(S.shh(0.6), 26.6, 0.3)        # loop: shot 1 sound
    S.add(S.clack(), 27.25, 0.3, -0.2)
