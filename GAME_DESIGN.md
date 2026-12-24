# Gloamrun: Rook and the Hush - character-first rebuild (owner decision 2026-12-22)
Owner: "Since we now add paid elements, rebuild Gloamrun too." Strategy: TremenVR/GAME_IP_STRATEGY.md.
TITLE (decided 2026-12-23): "Gloamrun: Rook and the Hush". "The Last Train" is used by many other horror games, so it is no longer the subtitle (it can stay as the name of Season 1 / the setting). Update the title screen, <title>, share text and og tags.
MONEY (2026-12-23, owner): implement TremenVR/UNIT_ECONOMICS.md - shared monetization events, the offer ladder (rewarded ads -> starter pack -> chapter pass -> cosmetics -> season pass -> supporter), honest "Coming soon" fake-door offers that record buy-intent with the price, and cohort retention keys. Every Sunday run, report the ad-spend checklist values (D1, D7, offer-tap rate, intent by price) in Japanese.
Characters: film_kit/CANON.md (Rook, the Hush). Claude may evolve looks/personality from data (max 1 change/week, logged, then consistent).
URL stays https://ranta46.github.io/TheHush/ . The old 3D ride (three.js) stays reachable as "Classic ride" until the new game beats it.

## Why rebuild (data + cases)
- Data: ride page opened ~30 times in total, almost nobody rode (play_data/summary.md). The shorts get ~1,400 views/day but no path into the game.
- The shorts already train viewers on Gloamrun rules: "count its steps", "don't hum", "hide the candle", "lights out". The game should BE those moments.
- FNAF: nights + simple tension mechanic + an ambiguous lore that fans theorise about -> merch-scale IP from a tiny team. Cookie Run: fair collection + episodic story.
  Talking Tom: a home with the character + rewarded ads. Angry Birds: no pay-to-win, one deep game.

## Core loop: one NIGHT on the last train (2-4 min, mobile portrait, 2D canvas, fast)
- Rook guards the last tiny candle in the train. The Hush roams outside and eats every light it sees.
- Each night = a sequence of short tension beats taken from the shorts:
  COUNT (listen/watch the Hush's steps, tap the right number), HIDE (hold to close Rook's wings over the candle at the right time),
  LIGHTS OUT (tap windows dark before the Hush passes), HUSH (don't tap while it listens), SIGNAL (choose the safe track).
- Fail = the Hush finds the light (cute-scary jump, never gory). Win = the train reaches dawn station; a passenger is saved.
- Passengers you save become a collection (each with a tiny story card + one lore clue about the Hush).

## Home: Rook's Carriage
- Rook idles (tap = reaction / voice line); saved passengers sit in the carriage; dress Rook's lantern and the carriage.
- Away loop: between nights, passengers chat and leave clues; tomorrow's night unlocks at a fixed time (daily return).

## Story and mystery
- Season 1 "Nights on the Last Train": 14 nights; every night ends with one clue: What is the Hush? Why does it eat light? Who drives the train?
- The daily short = tonight's night (same beat, same passenger) and ends with "Play tonight's night".

## Monetization hooks (off until the owner sets up accounts; track demand now)
- Night pass (early access to next nights), cosmetics (lantern colours, Rook scarves, carriage themes), rewarded ad: "one more try" / "reveal a clue".
- Passenger shards (fair, deterministic). Supporter pack with a thank-you scene from Rook. No pay-to-win.
- Demand events: retry-want, clue-want, pass-want, shop-open.

## Tracking (abacus namespace tremenvr-play, keys gl.v1.<event>)
open, first-tap, night-N-start, night-N-done, fail-<beat>, ret-d1, ret-w1, home-open, retry-want, clue-want, pass-want, shop-open, src-<source>; funnel-fix events (2026-12-24): title-tap, count-help, retry, n1-b2, n1-b3; M3 (2026-12-24): fail-find, fail-hum, fail-call, ch2-done (night 10), share-n8..10; Rook card (2026-12-24): card-open, card-save, card-share, card-m0..2, src-card, offer-view/tap-plush, buy-intent-plush-<cents>; M3 part 3 (2026-12-24): fail-return, fail-lure, share-n11..12; season 1 end (2026-12-24): fail-shuffle, fail-dawn, fail-dawn-still, season1-done, s2-want; Carriage Style (2026-12-24): style-open, style-buy-<id>, style-use-<id>, stars-short, ad-want-stars; Fan wall (2026-12-24): wall-open, draw-open, draw-save, draw-n1..4, draw-share, draw-card-save, src-fan; shorts bridge (2026-12-24): deep-n1..14, deep-lock, watch-story. Season 2 (2026-12-24): night-15-start/done, fail-door, s2-n1-done, deep-n15, share-n15. Funnel fix 2 (2026-12-24): notap-5s, left-notap-3/10/30/long (bounce before first tap), soft-<beat> (first fail in nights 1-2 = "CLOSE! Again." replay, easier). Night 16 (2026-12-24): night-16-start/done, fail-hang, s2-n2-done, deep-n16, share-n16. Night 17 + Season 1 pack (2026-12-25): night-17-start/done, fail-ticket, s2-n3-done, deep-n17, share-n17, offer-view/tap-s1pack, buy-intent-s1pack-499/699. Night 18 (2026-12-25): night-18-start/done, fail-snow, s2-n4-done, deep-n18, share-n18. Night 19 (2026-12-25): night-19-start/done, fail-bells, s2-n5-done, deep-n19, share-n19.; night 20 (2026-12-25): fail-beam, s2-n6-done, night-20-start/done, deep-n20, share-n20; per-passenger clue taps (strategy #47): clue-<passenger id>

## Milestones
Status: M1 done 2026-12-22, M2 done 2026-12-23 (nights 1-7, HUSH + SIGNAL, daily unlock from night 5, away notes, share, fake-door shop), M3 part 1 done 2026-12-24 (nights 8-10: FIND, HUM, CALL beats; passengers Kit, Sola, Mr. Hobb; 10 seats), M3 part 2 done 2026-12-24 (Rook card: 3 moods, save/share PNG; "Rook plush" fake-door offer), M3 part 3 done 2026-12-24 (nights 11-12: RETURN + LURE beats; passengers Moss, Juno; 12 seats), M3 part 4 done 2026-12-24 (nights 13-14: SHUFFLE + MORNING beats, Season 1 complete, passengers Dot, Mira, 14 seats, 'Season 2: I want it!' demand button), M3 part 5 done 2026-12-24 (stars soft currency + Carriage Style: flames/walls/seats, never on Rook), M3 part 6 done 2026-12-24 (Fan wall: draw a passenger, 4 frames, share/save PNG card with the link), shorts bridge done 2026-12-24 (deep link ?n=N, Watch story button), Season 2 night 15 done 2026-12-24 (DOOR beat: steps land in the dark beside one of 3 doors, bolt the door of the LAST step before its eyes look in; passenger Bram; 15 seats; Night 16 demand button), Season 2 night 16 done 2026-12-24 (HANG beat: hang 5 lamps for lost trains, never under the Hush's shadow; it will not walk into light, so lit lamps fence it in; passenger Nell; 16 seats; Night 17 demand button), Season 2 night 17 done 2026-12-25 (TICKET beat: punch gold tickets in the box, never the Hush's black ticket; passenger Lumi; 17 seats; 'Season 1 pack' fake-door offer, strategy #42), Season 2 night 18 done 2026-12-25 (SNOW beat: rub out Rook's prints in the snow before the Hush follows them to the door; a rubbed-out print makes it stop and sniff; when its eyes open, do not move; passenger Puff; 18 seats), Season 2 night 19 done 2026-12-25 (BELLS beat: Rook rings Kesmoor's bell song on 3 bells (3/4/5 notes), repeat it; in songs 2-3 its third eye warns mid-song, then it listens - no taps; passenger Hazel; 19 seats, front row 7) (index.html; old ride = classic.html). Log: GAME_DEVLOG.md. Season 2 night 20 done 2026-12-25 (BEAM beat: hold to shine Rook's lamp in a dark field, find Fern by the green rustle, never shine on the Hush's face; it drifts toward the light; passenger Fern; 20 seats).
M1: title -> night 1-3 playable with COUNT/HIDE/LIGHTS OUT beats, Rook's Carriage home, 3 passengers + clues, save, tracking, "Classic ride" link.
M2: nights 4-7, HUSH + SIGNAL beats, away loop + daily unlock, share card. M3: nights 8-14 (done), cosmetics (soft currency), Rook card to share/remix (strategy #18, done), fan wall (done). M4: real monetization when the owner says.
