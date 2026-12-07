import random
def score(S, dur):
    rr = random.Random(39)
    STEPS = [3.4 + 1.3 * k for k in range(8)]                                        # its footsteps round the square (same as the picture)
    STRIKES = [20.0, 21.0, 22.0, 23.0, 24.0, 25.0]                                   # midnight (it eats each strike: shorter, quieter)
    def motif(t0):                                                                   # ROOK'S MOTIF: tick, tick, cap tap on D-F-A
        S.add(S.clack(), t0, 0.35, 0.1); S.add(S.bell(74, 1.6), t0, 0.22, -0.2)
        S.add(S.clack(), t0 + 0.25, 0.35, 0.1); S.add(S.bell(77, 1.6), t0 + 0.25, 0.22, 0.0)
        S.add(S.bell(81, 2.2), t0 + 0.62, 0.26, 0.2)
    S.add(S.wind(dur, 0.25), 0, 0.1)                                                 # sleeping town, faint wind
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.4), 0.15, 0.35)                  # its hum FIRST (eyes open at 0.8 s)
    motif(1.25)                                                                      # his first moment, under the hook
    for k in range(int(2.6 / 1.0), 20):                                              # the tower clock ticks (soft) until midnight
        S.add(S.clack(), k * 1.0 + 0.5, 0.06, 0.4)
    for t in STEPS: S.add(S.thump(), t, 0.55)                                        # its steps round the square
    for t in (4.3, 6.1, 8.4, 11.6):
        for j in range(3): S.add(S.clack(), t + 0.05 * j, 0.05, -0.4)               # windows going out
    S.add(S.drone(10.0, 34), 3.0, 0.25)
    for k in range(4): S.add(S.heartbeat(), 13.2 + k * 0.6, 0.35)                    # it's looking right at us
    S.add(S.drone(3.0, 33), 13.0, 0.4)
    for k in range(4): S.add(S.clack(), 15.0 + 0.2 * k, 0.12, 0.3)                   # the lamps flicker out
    S.silence_music(16.0, 17.0, 1.0)                                                 # 16.0-17.0: black and silent (the test)
    for t in (17.0, 17.5, 18.0): S.add(S.clack(), t, 0.3, 0.0)                       # LOOK EXCHANGE: three clock ticks
    S.add(S.drone(3.0, 31), 17.0, 0.3)
    for i, t in enumerate(STRIKES):                                                  # BONG - midnight; the Hush eats the bell
        g = 0.9 if i == 0 else max(0.12, 0.55 - 0.09 * i)
        S.add(S.bell(50, 3.2 - 0.4 * i), t, g, 0.1); S.add(S.bell(62, 2.4 - 0.3 * i), t, g * 0.4, 0.1)
    S.add(S.stinger(), 20.0, 0.6)
    for t in STRIKES[:3]: S.add(S.clack(), t + 0.05, 0.12, -0.3)                     # wheels hidden under each strike
    S.train_rhythm(22.6, 26.4, 0.45, 0.12)                                           # steam back on, rolling away
    motif(25.6)                                                                      # the loop seam = the motif
    S.add(S.drone(dur - 26.6, 36), 26.6, 0.5); S.add(S.shh(0.6), 26.7, 0.35)       # loop: shot 1 sound
