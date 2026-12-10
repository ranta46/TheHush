import random
def score(S, dur):
    rr = random.Random(42)
    TICKS = [1.2, 1.8]                                                               # its 2-beat move: head down, finger up
    LGRP = [3.6, 4.2, 4.8, 5.4, 6.0]                                                 # light strings out ON the ticks
    WGRP = [6.6, 7.2, 7.8, 8.4, 9.0]                                                 # windows out ON the ticks
    STEPS = [3.4 + 1.3 * k for k in range(5)] + [18.9 + 1.3 * k for k in range(6)]
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # snowy night square
    S.add(S.bell(86, 1.6), 0.05, 0.05, -0.4); S.add(S.bell(81, 1.6), 0.35, 0.04, 0.4)   # far festival chimes (faint)
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.4), 0.15, 0.35)                  # its hum FIRST (eyes open at 0.8 s)
    for t in TICKS: S.add(S.clack(), t, 0.35, 0.0)                                   # TICK - TICK (the reveal)
    for t in LGRP + WGRP: S.add(S.clack(), t, 0.22, rr.uniform(-0.3, 0.3))            # the clock keeps ticking: one light per tick
    for i, t in enumerate(LGRP): S.add(S.pluck(84 - 3 * i, 0.25), t + 0.02, 0.1 + 0.03 * i, rr.uniform(-0.4, 0.4))
    for k in range(int(9.3 / 0.9)): S.add(S.clack(), 0.6 + k * 0.9, 0.04, 0.3)      # wheels creeping
    for i, t in enumerate(STEPS):
        S.add(S.thump(), t, 0.5 if i < 5 else max(0.15, 0.5 - 0.06 * (i - 5)))
    S.add(S.drone(6.5, 34), 3.0, 0.22)
    S.add(S.pluck(62, 0.3), 9.15, 0.2); S.add(S.clack(), 9.35, 0.15)                # the head lamp dies
    S.add(S.clack(), 9.95, 0.3, 0.3)                                                 # the coal-box lid shuts
    S.add(S.drone(0.6, 33), 9.4, 0.5)
    S.silence_music(9.95, 11.0, 1.0)                                                 # black and silent
    S.add(S.stinger(), 11.0, 0.6)                                                    # light: its face right above
    S.add(S.drone(4.0, 31), 11.0, 0.35)
    for k in range(4): S.add(S.heartbeat(), 12.9 + k * 0.6, 0.35)                    # it searches the dark square
    for t in (13.6, 14.6): S.add(S.thump(), t, 0.35)
    S.add(S.drone(3.6, 33), 15.0, 0.3)
    for k in range(3): S.add(S.clack(), 17.2 + 0.33 * k, 0.08, -0.2)                 # signal eye clicks down
    S.add(S.clack(), 21.8, 0.2, 0.3)                                                 # lid opens
    S.add(S.bell(74, 2.0), 21.9, 0.18); S.add(S.bell(77, 2.0), 22.2, 0.16)           # one light left (D-F)
    S.add(S.bell(81, 2.4), 22.7, 0.2)                                                # head lamp relit (A)
    S.train_rhythm(22.9, 26.4, 0.45, 0.12)
    S.add(S.drone(dur - 26.6, 36), 26.6, 0.5); S.add(S.shh(0.6), 26.7, 0.35)       # loop: shot 1 sound
    for t in TICKS: S.add(S.clack(), 26.6 + t, 0.35, 0.0)
