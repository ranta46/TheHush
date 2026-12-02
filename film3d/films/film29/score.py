def score(S, dur):
    S.add(S.wind(dur, 0.7), 0, 0.25)                                                             # gorge wind all film
    S.add(S.drone(3.4, 36), 0, 0.45)                                                             # its hum at the bridge edge
    S.add(S.shh(1.6), 0.1, 0.4)
    S.train_rhythm(3.0, 15.8, 0.6, 0.09)                                                         # slow over the high bridge
    for k, t in enumerate((6.9, 7.7, 8.5)): S.add(S.clack(), t, 0.35, 0.3)                       # lamps 1-2-3 go out
    S.add(S.drone(6.0, 34), 9.4, 0.35)
    for k in range(4): S.add(S.heartbeat(), 10.4 + k * 0.6, 0.5)
    for t in (12.9, 13.6): S.add(S.clack(), t, 0.35, 0.3)                                        # lamps 4-5
    S.add(S.whistle(1.2), 15.0, 0.7)                                                             # Go!
    S.add(S.stinger(), 16.3, 1.0); S.add(S.thump(), 16.35, 0.9)                                  # THE sting: it rises beside the bridge
    S.add(S.clack(), 16.35, 0.4); S.add(S.clack(), 16.7, 0.4)                                    # lamps 6-7
    S.train_rhythm(15.8, 24.0, 0.24, 0.17); S.chase(16.4, 23.8, bpm=172, gain=0.15)
    S.steps(18.5, 24.0, 0.85, 0.7)
    S.silence_music(23.8, dur, 0.95)
    S.train_rhythm(24.0, dur, 0.3, 0.1)
    S.add(S.shh(1.8), 24.2, 0.45)
    S.add(S.drone(dur - 24.0, 33), 24.0, 0.5)
