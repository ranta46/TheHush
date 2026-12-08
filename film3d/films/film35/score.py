import random
def score(S, dur):
    rr = random.Random(40)
    HUM = [8.9, 9.35, 9.8]                                                           # Rook's hum notes are in the voice track (film.json "hums")
    STEPS = [3.4 + 1.3 * k for k in range(5)] + [18.9 + 1.3 * k for k in range(6)]   # its footsteps (same as the picture)
    def motif(t0):                                                                   # ROOK'S MOTIF: tick, tick, cap tap on D-F-A
        S.add(S.clack(), t0, 0.35, 0.1); S.add(S.bell(74, 1.6), t0, 0.22, -0.2)
        S.add(S.clack(), t0 + 0.25, 0.35, 0.1); S.add(S.bell(77, 1.6), t0 + 0.25, 0.22, 0.0)
        S.add(S.bell(81, 2.2), t0 + 0.62, 0.26, 0.2)
    S.add(S.wind(dur, 0.3), 0, 0.12)                                                 # night field, soft wind in the flowers
    S.add(S.drone(3.0, 36), 0, 0.5); S.add(S.shh(1.4), 0.15, 0.35)                  # its hum FIRST (eyes open at 0.8 s)
    motif(1.25)                                                                      # his first moment, under the hook
    for k in range(int(9.8 / 0.9)):                                                  # wheels creeping, steam off (very soft)
        S.add(S.clack(), 0.4 + k * 0.9, 0.05, 0.3)
    for i, t in enumerate(STEPS):                                                    # its steps: coming, then going away
        S.add(S.thump(), t, 0.5 if i < 5 else max(0.15, 0.5 - 0.06 * (i - 5)))
    S.add(S.drone(6.0, 34), 3.0, 0.22)
    S.add(S.drone(0.65, 33), HUM[1], 0.55)                                           # the Hush's low hum joins on his 2nd note
    S.silence_music(9.95, 11.0, 1.0)                                                 # it swallows the A: black and silent
    S.add(S.stinger(), 11.0, 0.6)                                                    # lights back: its face right above
    S.add(S.drone(4.0, 31), 11.0, 0.35)
    for k in range(4): S.add(S.heartbeat(), 12.9 + k * 0.6, 0.35)                    # it searches the flowers
    for t in (13.6, 14.6): S.add(S.thump(), t, 0.35)
    S.add(S.drone(3.6, 33), 15.0, 0.3)
    for k in range(3): S.add(S.clack(), 17.2 + 0.33 * k, 0.08, -0.2)                 # the signal eye clicks down to 0.35
    for k in range(3): S.add(S.clack(), 22.0 + 0.1 * k, 0.12, 0.3)                   # lamps back on
    S.train_rhythm(22.0, 26.4, 0.45, 0.12)                                           # out of the field, rolling
    motif(25.6)                                                                      # the loop seam = the motif (+ his missing A in the voice track)
    S.add(S.drone(dur - 26.6, 36), 26.6, 0.5); S.add(S.shh(0.6), 26.7, 0.35)       # loop: shot 1 sound
