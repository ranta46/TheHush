def score(S, dur):
    S.add(S.wind(dur, 0.5), 0, 0.22)                                                             # marsh wind all film
    S.add(S.drone(16.2, 36), 0, 0.42)                                                            # its low hum while it hides
    S.add(S.shh(1.6), 0.1, 0.4)
    S.train_rhythm(0.0, 3.0, 0.55, 0.08)                                                         # creeping up to the red signal
    for k in range(3): S.add(S.clack(), 4.0 + k * 0.8, 0.2, 0.2 + k * 0.2)                       # the lamps near it die
    S.add(S.clack(), 6.55, 0.35)                                                                 # the signal clicks to green
    S.add(S.heartbeat(), 9.4, 0.5); S.add(S.shh(1.4), 9.7, 0.45)                                 # two more green lights open
    for k in range(6): S.add(S.heartbeat(), 10.6 + k * 0.45, 0.5)
    for k in range(4): S.add(S.heartbeat(), 13.2 + k * 0.6, 0.55)                                # watching for the blink
    S.add(S.stinger(), 16.25, 1.0); S.add(S.thump(), 16.3, 0.9)                                  # THE sting: it blinked, it bends down
    S.add(S.whistle(1.3), 16.9, 0.8)
    S.steps(17.6, 22.0, 0.8, 0.7)
    S.train_rhythm(16.9, 21.8, 0.26, 0.16); S.chase(17.0, 21.8, bpm=170, gain=0.15)
    S.silence_music(21.8, dur, 0.95)
    S.train_rhythm(21.8, dur, 0.3, 0.1)
    S.add(S.shh(2.0), 22.0, 0.5)
    for k in range(4): S.add(S.heartbeat(), 22.3 + k * 0.6, 0.6)
    S.add(S.drone(dur - 24.4, 33), 24.4, 0.55)                                                    # the third eye: low swell
    S.add(S.thump(), 24.7, 0.7)
