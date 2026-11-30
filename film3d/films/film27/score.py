def score(S, dur):
    S.add(S.wind(dur, 0.5), 0, 0.24)                                                             # cold wind over the stone field all film (same at start and end = loop)
    S.add(S.drone(dur, 36), 0, 0.38)                                                             # its low hum under everything
    S.train_rhythm(0.0, 15.6, 0.62, 0.08)                                                        # creeping past the stones, quiet
    S.add(S.shh(1.6), 0.2, 0.4)
    S.add(S.heartbeat(), 3.0, 0.35); S.add(S.heartbeat(), 3.8, 0.35)
    for k in range(4): S.add(S.heartbeat(), 13.6 + k * 0.5, 0.5)                                 # Rook sees the finger
    S.add(S.stinger(), 15.8, 1.0); S.add(S.thump(), 15.85, 0.9)                                  # THE sting: its eyes open, it stands up
    S.add(S.whistle(1.3), 16.2, 0.8)
    S.train_rhythm(15.6, 22.0, 0.26, 0.16); S.chase(16.4, 21.4, bpm=168, gain=0.15)
    S.steps(17.4, 21.6, 0.85, 0.6)
    S.train_rhythm(22.0, dur, 0.5, 0.09)
    S.silence_music(21.4, dur, 0.95)
    S.add(S.heartbeat(), 23.4, 0.45)
    S.add(S.shh(1.4), dur - 1.4, 0.4)                                                            # leads back into the first second
