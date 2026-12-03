BL = (20.2, 21.6, 23.0, 24.3)                                                      # its four blinks (the count)
def score(S, dur):
    S.add(S.wind(dur, 0.5), 0, 0.2)                                                # moor wind / cave air all film
    S.add(S.drone(3.2, 36), 0, 0.45)                                               # its hum: shot 1
    S.add(S.shh(1.6), 0.1, 0.4)
    S.add(S.clack(), 2.8, 0.22, 0.0)                                               # blink 0 (people argue 4 or 5)
    S.train_rhythm(3.0, 8.4, 0.3, 0.16)                                            # running for the dark
    for k, t in enumerate((3.5, 3.9, 4.3, 4.7, 5.1, 5.5)): S.add(S.clack(), t, 0.3, -0.3)   # line lamps go out, nearest the cave first
    S.train_rhythm(8.4, 11.6, 0.55, 0.08)                                          # rolling in, slowing
    S.add(S.thump(), 11.6, 0.35)                                                   # stop at the buffer
    S.add(S.shh(1.8), 9.0, 0.35)                                                   # lights off
    S.add(S.drone(3.7, 33), 12.6, 0.3)                                             # eyes open in the dark
    for k in range(5): S.add(S.heartbeat(), 12.8 + k * 0.65, 0.5)
    S.add(S.stinger(), 16.3, 1.0); S.add(S.thump(), 16.35, 0.9)                    # THE sting: the back of the cave is its face
    S.add(S.drone(dur - 16.3, 34), 16.3, 0.42)
    for k in range(4): S.add(S.heartbeat(), 17.6 + k * 0.6, 0.45)
    for b in BL:
        S.add(S.clack(), b, 0.4, 0.0)                                              # each blink = one click (count them)
        S.train_rhythm(b + 0.02, b + 0.5, 0.11, 0.22)                              # dash back while its eyes are shut
    S.add(S.shh(1.2), 24.6, 0.35)
    S.add(S.drone(dur - 25.5, 36), 25.5, 0.45); S.add(S.shh(0.5), 25.5, 0.4)      # loop seam = shot 1 sound
