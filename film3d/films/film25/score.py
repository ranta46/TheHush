def score(S, dur):
    S.add(S.wind(dur, 0.5), 0, 0.22)                                                             # marsh wind all film (same at start and end = loop)
    S.add(S.drone(13.2, 36), 0, 0.4)                                                             # its low hum
    S.train_rhythm(0.0, 3.0, 0.55, 0.08)                                                         # creeping up to the red signal
    S.add(S.shh(1.6), 0.2, 0.35)
    for k in range(3): S.add(S.clack(), 4.0 + k * 0.8, 0.2, 0.2 + k * 0.2)                       # the lamps near it die
    S.add(S.heartbeat(), 9.4, 0.5); S.add(S.shh(1.4), 9.7, 0.45)                                 # two green lights
    for k in range(6): S.add(S.heartbeat(), 10.6 + k * 0.45, 0.55)
    S.add(S.stinger(), 13.3, 1.0); S.add(S.thump(), 13.35, 0.9)                                  # THE sting: it bends down
    S.add(S.whistle(1.3), 14.0, 0.8)
    S.steps(15.0, 19.0, 0.8, 0.7)
    S.train_rhythm(14.0, 18.8, 0.26, 0.16); S.chase(14.2, 18.8, bpm=170, gain=0.15)
    S.silence_music(18.8, 22.4, 0.95)
    S.train_rhythm(18.8, 22.4, 0.3, 0.1)
    S.add(S.shh(2.4), 19.0, 0.55)
    for k in range(5): S.add(S.heartbeat(), 19.4 + k * 0.6, 0.6)
    S.train_rhythm(22.4, dur, 0.55, 0.08)                                                        # easing to the next red signal
    S.add(S.drone(dur - 22.6, 36), 22.6, 0.4)
    S.add(S.shh(1.4), dur - 1.2, 0.35)                                                           # leads back into the first second
