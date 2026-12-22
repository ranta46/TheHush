# Gloamrun game devlog (newest first)

## 2026-12-22 - M1 playable (nights 1-3)
- Built: new index.html = 2D canvas character game, portrait 360x640 logical (full-bleed on any screen), no external CDNs/fonts, ~35 KB.
  Title -> Night 1-3 (3 beats each: COUNT its steps (Hush moves only when Rook's lamp blinks dark, CANON 12-13), HIDE (hold Rook's wings over the candle while the Hush's eyes are open; candle air meter), LIGHTS OUT (tap windows dark before the Hush passes; passengers relight lamps on nights 2-3))
  -> Win screen with Rook's honest key ("Hmph. Too slow." -> 3 ticks -> "...Not a word.", CANON 12-20) + passenger clue card -> Rook's Carriage (tap Rook = voice line, saved passengers Pip / Old Tam / Wren sit in seats, tap = clue card), Nights list, Shop (soon), Fail screen (Try again / Keep going from here = retry-want).
  Save: localStorage gl.v1.save. Tracking: abacus tremenvr-play gl.v1.<event> (open, first-tap, night-N-start/done, fail-<beat>, ret-d1, ret-w1, home-open, retry-want, clue-want, pass-want, shop-open, src-<net> from ?src= or referrer); off under webdriver / ?notrack.
  Old 3D ride moved unchanged to classic.html (keeps ride.v1.* keys); "Classic ride" button on the title.
  TremenVR/tools/vr_collect.py: added "gl" (51 keys).
- Tested (Playwright, chromium): 390x844 scripted play of nights 1-3 (all won, save [1,2,3]), carriage, clue card, nights list, fail screen, reload keeps save; 1280x720 title + intro; no console errors in the new game. classic.html loads with three.js served locally (cloud blocks the CDN; same file as before).
- Research: Poppy Playtime (free first chapter -> paid chapters; criticism = repetitive beats, merch-first characters) -> added to GAME_IP_STRATEGY.md #8: every night must add one NEW beat.
- Next: M2 - nights 4-7 with HUSH (don't tap while it listens) and SIGNAL (choose the safe track) beats, daily unlock (away loop: passengers chat while closed), share card. Then read works.gl and fix the biggest funnel leak (open -> first-tap -> night-1-done -> ret-d1).
