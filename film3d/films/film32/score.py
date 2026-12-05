def score(S, dur):
    TICKS = [round(0.4 + 0.75 * k, 2) for k in range(40)]
    TICKS = [t for t in TICKS if t < 27.9 and not (15.8 <= t < 22.4)]              # Rook's back key (same times as the picture)
    S.add(S.wind(dur, 0.35), 0, 0.15)                                              # still lake, faint wind
    S.add(S.drone(3.0, 36), 0, 0.5)                                                # its hum FIRST (eyes open at 0.8 s)
    S.add(S.shh(1.4), 0.15, 0.35)
    S.train_rhythm(0.0, 5.6, 0.6, 0.06)                                            # gliding, almost silent
    for k in range(15): S.add(S.clack(), 3.2 + 0.2 * k, 0.12, 0.3)                 # lamps dying one by one (small clicks)
    S.add(S.thump(), 6.6, 0.4); S.add(S.thump(), 8.0, 0.45)                        # its steps in the water
    S.add(S.drone(6.0, 34), 6.4, 0.35)
    for t in TICKS:                                                                # the ticks: quiet, LOUD while it listens, quiet again
        g = 0.55 if 9.6 <= t < 15.8 else 0.18
        S.add(S.clack(), t, g, 0.0)
    for k in range(4): S.add(S.heartbeat(), 12.8 + k * 0.7, 0.35)
    S.add(S.drone(5.6, 33), 14.8, 0.4)
    S.add(S.thump(), 15.8, 0.35)                                                   # the grab: silence
    for t in (19.25, 19.95, 20.65): S.add(S.heartbeat(), t, 0.55)                  # the eye steps down on his heartbeat
    S.add(S.stinger(), 18.45, 0.9)                                                 # THE sting: cut to the eye, its face right above
    S.add(S.drone(3.2, 31), 18.4, 0.5)
    S.add(S.thump(), 22.4, 0.5); S.add(S.thump(), 23.6, 0.4)                       # it wades away
    for k in range(15): S.add(S.clack(), 22.7 + 0.12 * k, 0.1, -0.3)              # lamps back on
    S.train_rhythm(23.2, 27.2, 0.45, 0.12)                                         # steam back on
    S.add(S.drone(dur - 27.2, 36), 27.2, 0.5); S.add(S.shh(0.6), 27.3, 0.35)     # loop seam = shot 1 sound
