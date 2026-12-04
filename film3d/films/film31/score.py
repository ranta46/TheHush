def score(S, dur):
    S.add(S.wind(dur, 0.5), 0, 0.2)                                                # moor wind all film
    S.add(S.drone(3.2, 36), 0, 0.45)                                               # its hum: shot 1 (it bends to look in)
    S.add(S.shh(1.6), 0.1, 0.4)
    S.train_rhythm(3.0, 12.0, 0.4, 0.16)                                           # running under the arcade
    S.add(S.thump(), 7.4, 0.5); S.add(S.drone(2.4, 34), 7.4, 0.35)                # gap 1: it bends in
    for k in range(3): S.add(S.heartbeat(), 7.6 + k * 0.6, 0.4)
    S.train_rhythm(12.0, 19.2, 0.28, 0.24)                                         # full steam across the long gap
    S.add(S.drone(4.0, 33), 14.6, 0.35)
    for t in (15.6, 16.9): S.add(S.clack(), t, 0.45, 0.0); S.add(S.heartbeat(), t, 0.5)   # three... two...
    S.add(S.clack(), 18.6, 0.5, 0.0)                                               # ...one
    S.add(S.stinger(), 19.0, 1.0); S.add(S.thump(), 19.05, 0.9)                    # THE sting: its face at the tunnel lip, right over Rook
    S.add(S.drone(dur - 19.0, 34), 19.0, 0.42)
    S.train_rhythm(19.2, 23.4, 0.5, 0.12)                                          # rolling on in the tunnel, slowing
    S.add(S.shh(1.2), 23.2, 0.3)
    S.add(S.drone(dur - 25.6, 36), 25.6, 0.45); S.add(S.shh(0.4), 25.6, 0.4)      # loop seam = shot 1 sound
