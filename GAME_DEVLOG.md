# Gloamrun game devlog (newest first)

## 2026-12-23 - M2 playable (nights 1-7) + new title + honest offers
- Built: title is now "Gloamrun: Rook and the Hush" (<title>, og, title screen). Nights 4-7, each adds one NEW thing (strategy #8): N4 HUSH beat (tap to walk the passenger to Rook; when the Hush listens - third eye warns, green sound rings, Rook whispers "...Don't move." - any tap fails; ends "STILL. Good."), N5 SIGNAL beat (tracks split, pick the tunnel with no eyes; eyes blink, less visible each night), N6 the Hush comes from the other side in LIGHTS OUT, N7 four beats + cliffhanger "...Tomorrow. It knows our door."
  4 new passengers + clue cards (Gus, Nan Ivy, Bo, Finn; clues only ask questions, never explain the Hush's motive - CANON). Carriage holds 7 seats.
  Story cadence: nights 1-4 open at once, from night 5 one new night per local day (Lock screen: wait free / "Watch an ad" fake door / Night Pass). Away loop: once a day a saved passenger leaves a "While you were away" note.
  Share button on the win screen (navigator.share or copy link, ?src=share). Rook's Shop (UNIT_ECONOMICS fake doors): Starter pack (after night 3, 48 h), Night Pass, Supporter pack; one price tier per device (PRICING.md: starter 0.99/1.99, pass 2.99/3.99/4.99, support 4.99); tap -> "Not ready yet. No money was taken."
  New events: day, core-done, ch1-done, ret-m1, away-seen, lock-seen, ad-want-unlock, share, share-nN, offer-view/tap-<id>, buy-intent-<id>-<cents>, src-share (added to TremenVR/tools/vr_collect.py).
- Tested (Playwright, chromium): 390x844 scripted play of all 7 nights (wins; bot retries on its own hide-air slips), lock screen + ad fake door + shop + thank-you, carriage with 7 passengers + away note + clue card, nights list, HUSH fail screen, reload keeps save; 1280x720 title + instructions; no console errors in the game (classic.html only misses Google Fonts in the cloud, as before). Night 7 HIDE gaps widened after testing.
- Research: Bendy and the Ink Machine (free Ch1 -> paid chapters, fan creators, criticism = short/padded chapters, long gaps) -> GAME_IP_STRATEGY.md #12.
- Next: read works.gl as soon as the nightly job collects it and fix the biggest leak (open -> first-tap -> night-1-done -> ret-d1). Then M3: nights 8-14, cosmetics with soft currency (lantern flames, carriage themes - never new parts on Rook), fan wall.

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
