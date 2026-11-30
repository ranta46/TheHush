def score(S, dur):
    S.add(S.wind(dur, 0.5), 0, 0.22)                                                             # cold wind in the birches all film (same at start and end = loop)
    S.add(S.drone(dur, 36), 0, 0.42)                                                             # its low hum, always behind you
    S.train_rhythm(0.0, 14.0, 0.5, 0.09)                                                         # rolling slowly through the woods
    S.add(S.shh(1.6), 0.2, 0.4)
    S.add(S.heartbeat(), 3.2, 0.4); S.add(S.heartbeat(), 4.0, 0.4)
    for k in range(4): S.add(S.clack(), 6.6 + k * 1.1, 0.18, 0.3 - k * 0.2)                      # lamps die behind us
    S.add(S.shh(1.4), 9.6, 0.5)
    for k in range(6): S.add(S.heartbeat(), 10.0 + k * 0.42, 0.55)                               # its light on your back
    S.add(S.stinger(), 12.55, 1.0); S.add(S.thump(), 12.6, 0.9)                                  # THE sting: it leans in over you
    S.add(S.whistle(1.3), 14.1, 0.8)
    S.train_rhythm(14.0, 20.6, 0.26, 0.16); S.chase(14.2, 19.6, bpm=168, gain=0.15)
    S.steps(14.5, 18.5, 0.85, 0.6)
    S.train_rhythm(20.6, dur, 0.5, 0.09)
    S.silence_music(19.6, dur, 0.95)
    S.add(S.heartbeat(), 22.6, 0.45); S.add(S.heartbeat(), 23.2, 0.5)
    S.add(S.shh(1.4), dur - 1.4, 0.4)                                                            # the turn leads back into the first second
