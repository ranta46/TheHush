# GLOAMRUN 3D FILMS — made on the owner's PC (Blender), posted daily on the Hush channel
Owner 森 approved the 3D look on 2026-10-31 (hush_lookdev.blend, look_05.png). ChatGPT makes the 2D Ep shorts/comics.
FROM 2026-11-27 (owner's order: "make every single video to go BIG viral, care about results"): Claude makes VERTICAL 3D
shorts (9:16, 22-35 s) built to go viral - see "VIRAL FORMAT" below. It overrides every older rule that conflicts
(horizontal 90-120 s, calm start, end card, 3 s cold open + film from 0).

## Canon
Read ../film_kit/CANON.md every time (Rook / the Hush: thoughts, personality, voice, never-does; the Hush never
speaks, never flies, can't be defeated, finger at its mouth, sinks in sunlight; Rook only speaks, short simple
English, never lies, passengers first). 3D models = the approved ones in hush_lookdev.blend. Never redesign them.

## PC / GPU safety (Intel UHD laptop) — never break
EEVEE only, 1280x720, 24 samples, no raytracing, NO volumetrics, light shadows off for small lights.
Previews 40 % / 8 samples / 0.5 s rest. Final render ONLY with TremenVR films/tuck/tools/blender_render_timer.py
(start(ep_dir, END)), never two heavy renders at once. Empty/instant frames = GPU broken -> stop and report.

## Files
PC: C:\Users\81803\TremenFilm\hush\  hush_lookdev.blend (base), filmNN\hush_filmNN.blend, filmNN\frames\, filmNN\raw.mp4
Repo: film3d/films/filmNN/ build_scene.py (run in Blender on top of hush_lookdev.blend), film.json (film_no, title,
synopsis, poster_t, note, lines), score.py; film3d/film_log.json (status rendering -> stock -> posted).
Fetch repo files inside Blender with the GitHub API (no cache):
  urllib Request("https://api.github.com/repos/ranta46/TheHush/contents/<path>", headers {Accept: application/vnd.github.raw})
Open the base file in one execute_blender_code call, run the build in the NEXT call (context is empty right after open).

## SPREAD ENGINE (from 2026-12-10, owner's order: "one scene / one word goes viral - build systems that make it spread, don't just wait")
Every short is built so ONE piece of it can travel without the rest. Do all 7, every time (no permission needed):
S1 SIGNATURE (fixed, consistent forever): Rook's whispered "...Don't move." + the Hush's finger at its mouth, in EVERY short,
   same voice settings, same 2-note hum after it. It is the line people quote. Hashtag #dontmove on every post.
S2 THE MOMENT: design ONE 3-6 s beat that makes sense with zero context (scale shock, the finger-to-mouth, a cute Rook joke,
   a twist). Write it in film.json "moment": {"t0":..,"t1":..,"word":"1-4 easy words"}. post3d.py then also makes
   out/<tag>_moment.mp4 (clean picture, same sound, the word big, watermark, loops). The reference gate checks it exists.
S3 POST THE MOMENT: 2 days after the main short, post the moment clip to X, Threads, Bluesky, Pinterest, FB/IG Stories
   (+ TikTok/YT/IG only if the +-2 h / max-4-shorts-a-day rule still holds). Text = the word + "Full short on our page." + #dontmove.
S4 ONE-TAP COMMENT: every caption ends with a ritual comment, not a vague question - "Type STILL if you didn't move."
   Put it as the first comment too where Metricool allows it (Instagram, Facebook).
S5 SOUND TO REUSE: once a week post a 6-10 s "sound" video: Rook's "...Don't move." + the hum, title "Use this sound when
   someone moves." so TikTok/IG make it a reusable original sound. (Owner can rename the sound in the app; Claude cannot.)
S6 TREND JACK: the daily reference research also lists this week's top short formats/sounds/meme templates. At least one short
   a week puts our characters into a live trend format within 48 h (the format only - never copy footage, music or lines).
S7 SPREAD SCORE (review): per post spread = (shares + saves) / views, and comments / views. Rank moments and words by it.
   The best word/moment of the week gets a follow-up (escalating series, same word). Log in ip_scorecard.md.

## LANTERNFOLD STUDIO (from 2026-12-07, owner approved) - every video of every IP
All our IPs (Gloamrun, Ranta, MIRO, future ones) are "Lanternfold Studio" originals. Channels stay separate (each IP keeps its
own audience); the studio is the endorsement layer, like Pixar under Disney.
1. post3d.py / vcut.py call film3d/lanternfold.py automatically: small lantern watermark (60 %) + a 1.0 s ident at the very end
   (logo + paper-fold rustle + 3-note chime). Never change its look, length or sound. Never put it at the START (kills retention).
2. Hidden easter egg: every build_scene.py adds ONE tiny folded-paper lantern with film3d/lantern_egg.py
   (exec it, add_lantern_egg(sc, loc, size~0.3)) in a NEW place each film, on screen >= 1.5 s, never the subject. Log it in
   film.json "egg": "on the station roof, 6-9 s". When a commenter finds it, reply (LOVE beat) - never say where it is first.
3. Descriptions / captions end with: "A Lanternfold Studio original." (+ #lanternfold). Keep the IP's own hook first.
4. Review: watch completion / loop rate vs the 2 weeks before 2026-12-07. If the 1 s ident clearly hurts shorts loop rate,
   shorten it (never remove the 3-note sound) and log it in "Current rules".

## REFERENCE ANALYSIS (from 2026-12-04) - THE MOST IMPORTANT STEP, do it before writing any film or cut
Owner's order: analyse excellent works and build them in; ideas have no copyright; put the most effort here.
1. Read film3d/references/library.md (USE NEXT list + entries + latest research log). It is refreshed every day by the research run.
2. Before writing film.json / cut.json, pick 2-3 techniques (at least one of USE NEXT 1-3) and write them in "refs"
   ({ref, technique, how_here}). Design the short around them - the technique comes first, the plot second.
3. Reference gate before render: first 3 s must have sound-before-sight OR a scale reference; one warm/funny beat (LOVE);
   nothing that copies protected expression (characters, designs, names, music, footage, lines, shot-for-shot scenes).
4. After posting, the review compares each short's numbers against the refs it used, so the library learns which techniques work for us.

## ROOK SPEAKS (from 2026-12-04, CANON) - every short
post3d.py voices every line in film.json "lines" with film3d/rook_voice.py (fixed voice; music ducks under it; whisper lines quieter).
vcut.py voices a cut when cut.json has "voice_lines" [[t0, t1, text]] (times inside the cut) - write them for every cut from the
burned-in subtitles you see. Lines must read naturally aloud (short, Rook's voice: fast, brave, a joke when scared, whisper at the peak).
Characters are improved by Claude from data (CANON "キャラは Claude がデータで育てる"): add / sharpen, never contradict; log every change in CANON.

## VIRAL FORMAT (from 2026-11-27) - read this first, it beats every rule below
Why: Nov 2026 data. Horizontal 108 s films: YouTube 10-160 views each, subs flat at 53 for 4 weeks. Vertical ~23 s Gloamrun
Shorts on the same channel: 1,000-1,400 YouTube views EVERY time, subs +4-6/day while they ran daily. TikTok/IG stuck at
100-450 = the feed's free test pool; nothing broke out because people swipe in 3-8 s. The goal now is a HIT on every post
(target: 10,000+ views on one network within 7 days), not "one more film".
1. Shape: 720x1280 render (same pixel count as 1280x720 = same GPU load; GPU safety unchanged), camera sensor_fit
   VERTICAL, 24 fps, 22-35 s (END 528-840 frames = about 1/3 of the old render time). No title card, no end card,
   no calm start. post3d.py sees the vertical raw and finishes it (hook top 3.2 s, then "ask", Rook's lines, score).
2. ONE premise you can say in one sentence, built on a proven viral pattern. Pick from this library, never the same
   pattern two films in a row; use the best-scoring pattern most (film3d/patterns.md keeps the score):
   P1 SCALE REVEAL - what looked like a hill / tower / tree / cloud is the Hush ("That is not a hill.").
   P2 SPOT IT - the Hush is hidden in the frame from frame 1; text "Can you find it?"; it moves at the end -> rewatch + comments.
   P3 POV - the camera is YOUR eyes (a passenger); Rook talks to you ("Don't look out the window.").
   P4 THE RULE - one rule ("If the lamps go out, don't move."), then the rule is tested / broken.
   P5 CLOSE CALL - the Hush's finger closes on the last lantern; 3..2..1 in Rook's voice.
   P6 WRONG SAFE PLACE - the hiding place / tunnel / station is the Hush itself.
   P7 PART 2 - answer last film's cliffhanger in the first 2 s, end on a new one (series hook).
3. Second 0 = the money shot: the Hush big (>= 1/3 of the frame height), face LIT and readable on a phone, high contrast
   (the old films were too dark navy - add a rim light / moon light on the Hush, brighter sky gradient). Hook text on
   top: 4-7 easy words, a fact that makes you need the answer ("That is not a hill."). Never start on Rook alone.
4. Something changes every 2-4 s (cut, camera push, reveal, sound). 3-6 lines of Rook, max 7 words / 36 chars each.
   "ask" (film.json) = the question shown on top after the hook ("Can you see its face?").
5. Ending: either a LOOP (the last 0.5 s cuts back to the first shot, same sound, so it replays without a seam) or a
   CLIFFHANGER that the next film answers (then the next film is P7). Never a quiet ending, never a card.
6. Sound: near silence, Rook's whisper, then ONE loud sting at the reveal (gloamrun_sound cues), Hush hum under it.
7. Gate before render (write it in film.json "gate"): premise sentence, pattern, why a stranger stops scrolling at frame 0,
   the moment people will comment about. Preview frames at 0 s, 1.5 s, 3 s, the reveal and the last frame (40 %, 8 samples)
   and LOOK: if frame 0 is not instantly readable on a phone (dark / small / unclear), fix it before rendering.
8. film.json keys: film_no, title, pattern, hook, ask, question (first comment, either/or), synopsis, poster_t, lines, gate.
   Canon is unchanged (CANON.md, approved models, the Hush never speaks / never flies / can't be defeated).

## Old horizontal films still in the pipeline (Film 28 The Fog Sea)
Finish them as before (post3d.py makes the 16:9 film). Then the posting run makes the vertical cut with vcut.py.

## (old, horizontal) Making a new film

0. SUPERSEDED by VIRAL FORMAT for every new film. Kept for reference.
1. Story (90-120 s, 9-12 shots): calm start -> the Hush appears -> chase (distance changes) -> Rook's clever move
   (NEW each film; see film_log + ../film_kit/films/film_log.json) -> fear in the dark -> surprise -> escape -> closing line.
   Newcomers must understand it. Lines: Rook only, max 9 words / 44 chars, simple English, 10-15 lines.
2. Copy films/film01/build_scene.py, change the set pieces (new places: bridge, station, river, snowfield, city,
   cliff, Long Back...), animation keys, cameras (one per shot, markers). Keep the helper code and the rules.
3. Build, then preview 10-14 frames (40 %, 8 samples), LOOK at them: Rook and the Hush readable, faces toward camera,
   not too dark, cameras not inside objects. Fix (max 3 rounds). Save, then start the timer render (END = frames).
4. film.json + score.py (gloamrun_sound cues). Push. film_log: status "rendering".
5. Cold open (from 2026-11-07): set film.json "cold_open": [t0, t1] (about 3 s) on the scariest shot where the Hush is
   big and close to Rook/the train (check the preview of that shot). post3d.py puts that clip (with its line and sound)
   in front of the film, then the film starts from 0. If missing, post3d.py uses the first "Don't move" line.
6. Follow every rule in "Current rules (auto-updated)" at the end of this file. They change after each post.

## Finishing (when all frames exist)
blender_encode.py (TremenVR films/tuck/tools) encode(dir) -> raw.mp4 (wait until size stops changing; never call twice)
-> device_stage_files -> cloud: python3 film3d/post3d.py film3d/films/filmNN <raw.mp4> -> look at 4 frames
-> push mp4 + poster to ranta-videos gloamrun/films/ (raw URL 200) -> film_log status "stock".

## Posting (cloud, 20:13 JST): see ../film_kit/FILM_RUNBOOK.md "Posting" (brand Rook 7473995; YouTube type video,
title "Gloamrun Film N: <title> | Rook and the Hush", thumbnail = poster; Facebook POST). Mark "posted".

## If device_stage_files is refused (folder not connected)
Pull raw.mp4 through Blender instead: execute_blender_code printing base64 of 1.5 MB slices ('CHUNKn' + data), ONE call
at a time (parallel calls time out); the big output is saved to a tool-results file -> decode, join, check md5/ffprobe.
Previews the same way (PNG base64). Pick poster_t on a frame where the Hush's face is lit (not a dark tunnel frame).

## Review after EVERY post (the 20:13 posting run does this, no permission needed)
Stats: Metricool brand 7473995, YouTube "videos published in range" (YTVP17 title, YTVP06 views, YTVP08 avg view
duration s, YTVP09 likes, YTVP11 comments, YTVP12 shares) for every "Gloamrun Film" + channel subscribers (YTEV01).
Save film3d/stats/YYYY-MM-DD.json. Compare each film's views and avg view duration / length (retention %) with
the others. Write 1-3 findings + the change made at the top of film3d/insights.md (keep all past entries).
Then APPLY the change right away by editing "Current rules (auto-updated)" below (the PC run reads it every film):
allowed = cold open choice, story pace (when the Hush appears), shot length, line count/wording, title style
(posting title "Gloamrun Film N: <title> | Rook and the Hush" may get a short hook before it), thumbnail/poster
choice, description text. Never change: canon, the approved 3D models, GPU safety, one film per day, posting time.
One change at a time, keep it if numbers improve over the next 3 films, otherwise roll it back.

## IP SCORECARD (from 2026-12-01, owner's order) - the core of every evaluation
Read film3d/ip_scorecard.md. Every review judges the IP on 3 pillars: 1 REACH (followers/subscribers, views), 2 MONTHLY
REVENUE (yen, all sources), 3 LOVE (how much people like Rook and the Hush: engagement per view, follow conversion,
shares+saves, going further to the ride, rewatch). Pattern scores below serve these 3, not the other way round: when a
pattern wins views but loses Love (low follows / shares), prefer the pattern that grows Love. PC run: write film.json
"love_beat" = the moment meant to make people like the characters (Rook protecting the passengers, talking to the viewer,
a small funny or warm beat, the Hush's finger at its mouth) - every short needs one, inside the fear.

## Review (from 2026-11-27, replaces the old hashtag-by-hashtag tests)
Every posting run: Metricool views / avg watch / likes / comments / shares of every Gloamrun short on YouTube (YTVP), TikTok
(TKPO) and Instagram reels, at 48 h and 7 d. Write film3d/patterns.md: per pattern the median 48 h views and best result,
and the list of HITS (>= 5,000 views on any network). Then ONE big lever per review, not hashtags: which pattern next,
hook wording style, first-frame look, length, loop vs cliffhanger. Double down on hits: a hit's pattern goes again within
2 days, and its footage gets a "Part 2" or a new cut. A pattern with 3 misses in a row (< 1,000 views everywhere) is dropped
for 2 weeks. Write the change under "Current rules" with the date.

## Current rules (auto-updated)
- 2026-12-14 (posting run, lever = 2ND-PERSON HOOK in cuts, judge only): no vertical stock (Film 45 rendering, PC task paused since 12-14 10:37), so 19:03 = ALT CUT Film 38 and 12-15 10:43 = ALT CUT Film 39, both with a 2nd-person present-tense hook ('It's right beside you. It hears every leaf.' / 'It's looking right at you. The bell hasn't rung.'), the lit mask at frame 0 and the first count beat <= 1.0 s. Judge vs alt cut 36 (IG 175 / 34.1 %, TT 233) and alt cut 35: IG skip, reach @24-48 h, likes. Fallback when there is no stock: make the alt cut with film3d/altcut.py <9x16.mp4> films/<folder>/altcut.json out.mp4 [--b] (opaque 400 px band, new hook 3.2 s then ask, Lanternfold ident). Real vote is live in first comments ('Bridge or tunnel tomorrow night?'): the PC run reads the replies on the 12-14 19:03 / 12-15 10:43 posts and Film 46 uses the winner (say so in its caption).
- 2026-12-14 ref: @317amstoriess animated 2nd-person horror stories (TikTok, 7M / 5.5M / 2.5M in one month, top of #animation by view velocity, Viewlify 12-14: "There's a man in your bed. Night nine. And tonight, you're awake.") -> YOU ARE IN IT, NIGHT N (USE NEXT 5), MUST be used in the next new PC film (Film 46; Film 45 Five Steps is already rendering), on top of the formula that holds 4 of 4 (statement hook + LIVE COUNT whose first step lands before 1.0 s + CANON blink rule + eye macro). How (Film 46): the camera IS the viewer's seat (P3 POV, low, by a frosted window in a warm lit car); frame 0 = the Hush's lit mask already in that window at your shoulder (>= 1/3 of the frame, rim-lit - do NOT hold the face back to 2.5 s again: Film 44 did and got half Film 43's reach, IG 355 vs 724 @15h), Rook in the aisle beside you looking straight into the lens. Hook text (2nd person, present tense, no command): "It's at your window. Night 46." / ask (live count): "Count its steps." First blink + footstep boom + glass rattle at ~0.7 s = step 1. Rook's first voiced line is to YOU ("Stay with me. Count."). Peak: lamp dark, eye macro 0.35 with the mask reflected + "...Don't move." Escape on the last blink; the love beat is Rook turning back to you after the escape and checking on you (wing on the seat rail, "...You still here? Good."). Loop to the 0.7 s blink. Count readable with the sound OFF (rattle + lamps swing on each step). Write film.json "refs" ({ref: "@317amstoriess 2nd-person horror stories (2026)", technique: "YOU ARE IN IT, NIGHT N", how_here}) and "night": 46. Posting runs: title/caption start "Night 46." (night number = film number from now on), caption last line = ONE real vote for tomorrow ("Bridge or tunnel tomorrow night? Most replies wins.") instead of the hypothetical "Would you X, or Y?" (USE NEXT 8); the next PC film uses the winner. Judge Film 46 vs Film 43 (IG 915 / 27.7 % / 10 likes) and Film 44 (355 @15h / 26.9 % / 3 likes): IG reach @15h + 48 h, 3 s skip (< 29 % = pass), likes + comments per 1,000.
- 2026-12-13 Sunday (posting run, lever = morning-slot source, judge only): first YT row of a morning ALT CUT = Film 30 alt cut 228 (vs 388-1,047 for the morning new-footage vcuts 12-07..10, ~1,000 for 19:03 PC films); IG 140 / TT 259 = same as other cuts. Alt cut 36 (12-13) and alt cut 35 (12-14, opens on the dash out with the first blink at 0.3 s, 1.3x zoom on the Hush at frame 0) are the last two tests: if BOTH stay < 500 YT and < 200 IG at 48 h, the 10:43 slot goes back to cuts of NEW PC footage only (alt cut of Film 43 / 44 opening on a different count beat, from 12-19 when they are 7 days old) and old-footage alt cuts stop. Facebook: every post fails since 12-12 19:03 ('Error getting Page Access Token') - keep sending FB, the owner must reconnect the page in Metricool. Stock after tonight: 0 vertical (Film 45 Five Steps rendering) - PC run must finish Film 45 for 12-14 19:03.
- 2026-12-13 ref: The Invisible Horse (Disney/Blinkink, 2.52M YT to 12-04, +1.49M in a week; the horse is never shown, only its effects) -> SEEN ONLY BY ITS EFFECTS FIRST (USE NEXT 5), MUST be used in the next new PC film (Film 44), on top of the Film 43 formula that just WORKED (IG 724 @15h / 13.7 s / skip 26.7 % / 9 likes: statement hook + LIVE COUNT whose first step lands at ~0.8 s + IT MOVES WHEN THE LAMP BLINKS + breach + hmph + eye macro). How (Film 44): new safe room (not the passenger car again - e.g. the guard's van or a station lamp room). 0.0-2.5 s the Hush's face is NOT shown: frame 0 = warm lit room + Rook in frame + frosted window/snow outside; 0.6 s one huge footprint sinks into the snow outside with the footstep boom (= count 1; hook e.g. "Something stepped. It's not a man. Count its steps."); 1.4 s the hanging lamps swing toward the window and the steam bends round something tall; Rook freezes, eye 1.6. 2.5 s first lamp blink -> the lit mask is there, one step closer (count 2). From then the CANON blink rule (12-13: the Hush NEVER moves while lit; one step per blink). Keep Rook's 'Hmph. Too slow.' + honest whisper after the escape (2nd test, for the 12-20 character slot). Loop to the first footprint. Posting run (USE NEXT 8, new): first comment / caption last line = one either/or for the next night ('Tunnel or bridge tomorrow? Most replies wins.'), never on screen.
- 2026-12-13 CANON (character, weekly slot): the Hush never moves while lit and watched; it closes in only when Rook's signal lamp blinks dark (one blink = one footstep = one step). Every film from now: never animate the Hush moving in light (except the loop's last blink). Rook's dilemma = lamp on (it stops but sees him) / lamp off (he hides but it comes). See film_kit/CANON.md.
- 2026-12-12 (posting run): alt cuts START on a beat where the count is already running (a tick/step/'Three...' inside the first 1 s), not just a new hook over the old first shot - Film 37 (26.4 %) and Film 36 (30.6 %) are our only IG skips < 31 % and both open mid-count; the Film 30 alt cut (new hook over a re-ordered start) got 36.5 %. First test: ALT CUT Film 36 12-13 10:43 (opens on 'Count with me. Three... two...'). Judge vs alt cut 30 (IG 139 / 36.5 %) at 48 h. Also: TikTok day 1 understates PC films (Film 41 40 -> 287 at 48 h) - judge TikTok only at 48 h+. Stock is 0 after Film 43: PC run must make Film 44 on 12-13 (if it is down, 12-13 19:03 = alt cut of Film 35 opening mid-count).
- 2026-12-12 ref: Elf on the Shelf "proof" trend (73.9M views / 71 videos, top 21.4M, fresh) -> IT MOVES WHEN THE LAMP BLINKS (USE NEXT 4), MUST be used in the next new PC film (Film 43, on top of the 12-11 breach + hmph plan; it replaces how the steps are shown). Why (own data): Film 42's live count "Count the lights it leaves." still got IG skip 36.8 % (133 @15h) because its first countable item came late; Film 37 / Film 30 (26-28 %) had the first item before 1 s. How (Film 43): the Hush NEVER moves while Rook's red signal lamp is lit. 0.8 s: the lamp stutters dark for 0.15 s (eye 1.0 -> 0 -> 1.0, clockwork click) and when it is lit again the mask is one window closer + one footstep boom + glass rattle = step 1 (count starts before 1 s; hook "The window shakes. It's not the wind." / ask "Count its steps." unchanged). Steps 2-3 = the 2-beat creepy move done in jumps (blink -> head already tipped down; blink -> finger already at its mouth). Steps 4-6: blinks get faster as Rook puts the car lamps out; peak = the lamp stays dark (silence) then eye macro 0.35 with the mask reflected right at the glass + "...Don't move." Escape: one last blink and the window is empty (the steps fade). Then "Hmph. Too slow." Loop seam = the 0.8 s blink. Keep the count small (6-7) and pay it off in the end line. Model unchanged (eye value + cuts only; the Hush jumps between cuts, no new animation rig). Add to film.json refs {ref: "Elf on the Shelf proof videos (2026)", technique: "IT MOVES WHEN THE LAMP BLINKS", how_here}. Posting runs: alt cuts must keep the first countable item visible in the first 1 s (start the cut on the first lit lights / first tick, put the 400 px band where it does not cover them).
- 2026-12-11 ref: Levi's "Let's Get Fuzzy" claymation yeti (6.19M YT in a month, +3.5M in one week) -> MONSTER-MOVIE BREACH OPENING (USE NEXT 4) + Tsundere Natsuki dance (41.4M / 285 videos, fresh) -> ROOK'S "HMPH" (USE NEXT 8), MUST be used in the next new PC film (Film 43; Film 42 Not Ours is tonight's stock). Also from data: Film 41's past-tense ask "Spot the first warning." got the worst 3 s skip ever (IG 87 / 49.3 %) with Film 37's hook shape -> the ask must be a LIVE COUNT the viewer can start at 0 s (USE NEXT 1). How (Film 43): place = INSIDE the warm lit passenger car (seats, hanging lamps, frost on the glass) = the safe room. 0-0.4 s: its low hum (sound before sight). Frame 0 / 0.4-2 s: the Hush's lit bone mask fills one window from OUTSIDE (>= 1/2 of the frame, rim-lit, green eyes catch the lamp light), Rook small in the aisle in front of it; each of its FOOTSTEPS (canon: its only sound, low boom) rattles the glass and swings the lamps, on clock ticks. Hook (statement, no "Don't"): "The window shakes. It's not the wind." / ask (live count): "Count its steps." Keep the 2-beat reveal (head-down tick, finger tick) as the first two steps. Rook puts the car's lamps out one by one to hide the passengers (step 3-6); dark peak = silence + eye macro 1.0 -> 0.35 + "...Don't move." (S1). Escape: the steps fade. Love beat = ROOK'S HMPH right after the escape: both wings crossed over his chest, beak up, head turned away from the window, one small foot kick, voiced "Hmph. Too slow." then the honest whisper "...Was it too slow?" and to camera. Loop: the last step rattles the glass again = frame 0; pay off the count in the end line ("Seven steps. Did you get seven?"). The Hush NEVER breaks in, touches the train or turns friendly; no new model parts, poses from the 12 (wings-crossed = spread/down variant via bones only if it already exists, else "down" + head turn). Write in film.json "refs" ({ref: "Levi's Let's Get Fuzzy (2026)", technique: "MONSTER-MOVIE BREACH OPENING", how_here}, {ref: "Tsundere Natsuki dance", technique: "ROOK'S HMPH", how_here}). Posting runs: (1) from 12-12 one 10:43 alt cut a week is a 14-16 s cut (USE NEXT 7: hook -> peak -> payoff -> loop, count shrunk to 3), log it as 'altcut15'; (2) asks in cuts = a live count, never "spot the first ...". Judge Film 43 vs Film 37 (IG 671 / 16.3 s / skip 26.4 % / 9 likes) and Film 42: IG 3 s skip (< 30 % = pass), avg watch, likes+shares per 1,000.
- 2026-12-10 ref: Circle Bug Dance animation meme (24M / 326 videos, fresh) -> THE HUSH'S ONE CREEPY MOVE ON THE BEAT (USE NEXT 6) + The Cat and the Hatchet (1.6M in 4 days, released the week a family film opened) / "everyone gets a sweater... but not me" (38M / 240 videos) -> THE LIT NIGHT EVERYONE ELSE GETS (USE NEXT 7), MUST be used in the next new PC film (Film 42; Film 41 Not One Flame is tonight's stock). How (Film 42): place = a Gloamrun town on its winter light night - strings of small warm lamps over the square, every window lit (our own design: no Christmas trees with stars, no Santa, no carols, no brands). Hook text (statement, Rook's problem, never "Don't"): "Every town is lit tonight. But not ours." / ask (task): "Count the lights it leaves." 0-1 s: the Hush's low hum under the festival lights (sound before sight). 1-2.5 s: the Hush's REVEAL as a fixed 2-beat move on two clock ticks 0.6 s apart - tick 1 its head tips DOWN ~15 degrees to look straight at the train/camera (face >= 1/2 frame, low angle), tick 2 the long finger lifts to its mouth (shh), hold 0.4 s - then the light strings go out one by one ON the ticks toward the camera. Rook's first voiced line with a small joke ("Every town got lights. We got a guest."). Warm beat (UN4, Rook's body): he keeps ONE small lamp alive for the passengers (tucked under a wing / behind his coat), eye 1.0 -> 0.35 macro at the peak. Pay off the count at the loop: the one lamp is the answer ("One. Ours."). Use the SAME 2-beat reveal timing in every PC film from now on (log it in film.json "hush_reveal": "head-down tick, finger tick"). The twist (surprise move) must differ from Film 41 (story_log). Write in film.json "refs" ({ref: "Circle Bug Dance meme", technique: "HUSH'S ONE CREEPY MOVE", how_here}, {ref: "The Cat and the Hatchet + sweater trend", technique: "LIT NIGHT EVERYONE ELSE GETS", how_here}). Cuts (posting run, December): when the footage has a lit town, hook in the "Every ... But not ours." shape + task. Judge Film 42 vs Film 37 (IG 671 / 16.3 s / skip 26.4 % / 9 likes) and Film 41: IG 48 h views, avg watch, 3 s skip, likes+shares per 1,000.
- 2026-12-09 ref: Le Mal-Aime 2 (2025 film 5.5M YT + ~4M TT; sequel 12-05) -> THE SMALL THING HE PROTECTS (USE NEXT 4) + "They're Gonna Kill Everyone Warning Us" trend (53.9M / 224 videos) -> THE WARNING YOU MISSED (USE NEXT 5), MUST be used in the next new PC film (Film 41; Film 40 is tonight's stock). Also from data: the "Don't X" command hook missed 3x (vcut 25 IG 127, Film 38 141 @48h, vcut 04 122; Film 39 132 @15h) -> from now on hooks in PC films AND cuts are the rule as a statement/question + a count/find task on something small of Rook's (Film 37 "Lights out? Not one sound. Count the ticks." = 671; Film 30 "Green means go. Count the lights." = 1,668), never "Don't ...". How (Film 41): hook text "Lights out? Not one flame." / ask "Spot the first warning."; 0-1 s: the Hush's low hum (sound before sight) while ONE far lamp in the background blinks out - nobody reacts (the warning); Rook carries a tiny lit match/lamp wick (a prop in the scene, NOT a new part of his model) for the passengers; at the dark peak he cups the flame under both wings (shh pose, eye 1.0 -> 0.35 macro, the Hush's face reflected in the lamp glass) while everything else goes dark and silent for ~1 s, then whispers "...That was the warning." After the escape he opens his wings: the flame is still alive (warm beat = Rook protects something smaller with his body); loop cut back to the far lamp blinking out so the rewatch finds the warning. Write in film.json "refs" ({ref: "Le Mal-Aime 2", technique: "THE SMALL THING HE PROTECTS", how_here}, {ref: "They're Gonna Kill Everyone Warning Us trend", technique: "THE WARNING YOU MISSED", how_here}). Motif is optional now (bench). Judge vs Film 37: IG avg watch, 3 s skip, likes+shares per 1,000. Cuts (posting run): hook = statement/question + task, no "Don't".
- 2026-12-08 review (lever = morning-cut SOURCE, one change): YT rows now confirm the IG read - cuts of OLD footage (films 2-22) get ~200 YT views (vcut 20 224, vcut 22 207) vs ~1,000 for PC voice films (Film 35 1,003, Film 36 1,029) and newer-footage cuts (vcut 27 1,182, vcut 26 1,222). From the 12-09 posting run: the 10:43 slot prefers an ALT CUT of a PC vertical film that is >= 7 days old and did best (first: Film 30 Two Green Lights IG 1,668, then Film 37 Not One Tick IG 671): ffmpeg trim of the 9x16 (start at its peak or a different first shot, 20-28 s), cover the old top text with an opaque band (drawbox 0x07080f, top 300 px) and burn a NEW hook (hook_b style) + ask on it; keep Rook's voice; log it as 'altcut'. Old films 2-22 only when no PC film qualifies. Today's 12-09 10:43 (vcut 9, old footage) is the last control. Judge: YT/TT/IG 48 h of the first 3 alt cuts vs vcut 20/22/25 and vs the PC films. Also: captions now end with 'A Lanternfold Studio original.' + #lanternfold (RUNBOOK LANTERNFOLD 3, was missing since 12-07).
- 2026-12-08 ref: My Moon My Meow cat trend (top clip 6M, peaking) -> ROOK'S BRAVE HUM (USE NEXT 8), MUST be used in the next new PC film (Film 40; Film 39 is already in stock), built on the Film 37 formula that just worked (IG 671 / 16.3 s / skip 26.4 % / 9 likes: RULE hook as a command + the Hush HEARD before seen + eye macro + Rook's voice). How: in the quiet build right before the dark (around 8-12 s), Rook hums his bell notes very softly to keep brave: make three short "Hm." takes with rook_voice.py (whisper) and pitch them to D4, F4, A4 (sox pitch), 0.35 s each, under the train sound. The Hush's low hum comes in on the 2nd note and the 3rd note (A) is cut off mid-sound - picture and sound go dark/silent for ~1 s (the Hush eats sound = the rule). Rook then whispers the test line ("...Not one note."). At the loop seam the missing A finally sounds (the motif's bell A), so the loop "finishes his song". This is the warm beat; Rook does it with his body (beak shut tight, wings over his key), never a caption. Write it in film.json "refs" ({ref: "My Moon My Meow cat trend", technique: "ROOK'S BRAVE HUM", how_here}). Do NOT use the trend's song or any meowing. Cuts: not required (old footage has no hum). Judge vs Film 37: IG likes per 1,000, avg watch, 3 s skip. Also from today's data: cuts of OLD footage with a scale or rule-command opener were weak (vcut 22 IG 126 / skip 40 %, vcut 25 IG 127 / skip 43.8 %) - posting runs should prefer cutting the newest voiced PC films over old films 2-28 when choosing the next cut.
- 2026-12-07 review (no new lever): Instagram TRIAL_REEL is rejected for this account (follower requirement) - posting runs skip the trial reel until IG followers grow (still write hook_b). Voice + rule = best IG watch (Film 37 15.6 s avg, skip 29.2 %); scale-first cut opener weaker (vcut 22 skip 40.4 %) -> keep the RULE hook first in PC films and cuts. YT subs +8 on 12-06 (weekly compilation day) - keep the Saturday compilation. Old films 2-10 are cuttable (first: Echo Canyon); their subtitles are wide - check every subtitle fits the 720 px square, drop shots where it doesn't.
- 2026-12-07 ref: Drill 'Em Down animation meme (9.1M views / 234 videos since 11-20) -> LOOK EXCHANGE (USE NEXT 7), MUST be used in the next new PC film after Film 38 (Film 39) and in the next cut whose footage has Rook and the Hush face shots. How: at the silent dark peak (right after the ~1 s silence of the rule test), a fixed 3-beat cut on three clock ticks, 0.5 s each: (1) close-up of Rook looking UP at the Hush (signal eye in frame, eye 0.35), (2) the Hush's lit face tilts ~10 degrees, finger at its mouth (no other move), (3) Rook copies it - shh pose, wing to beak - and whispers nothing (or "...Shh. Yes. Got it."). Then the escape. It counts as the warm beat (LOVE). Model unchanged, poses only from the 12; the Hush never touches Rook; no motive shown. Write it in film.json "refs" ({ref: "Drill 'Em Down meme", technique: "LOOK EXCHANGE", how_here}). Cuts: order a Rook close-up, a Hush face shot and a Rook shh shot back-to-back (0.5 s each) at the peak. Judge vs Film 37/38: IG likes + shares per 1,000, follows/1,000, IG avg watch.
- 2026-12-06 Sunday review (lever = Instagram TRIAL REEL hook A/B on every short, both slots): rule hooks keep the lowest IG 3 s skips (vcut 27 30.6 %, Film 36 28.2 %), so PC films keep a RULE hook; voice = neutral so far (judge 12-08..11 when YT rows arrive). Weekly compilation is live (youtube.com/watch?v=4_IolZz-GpE) and linked in every short. Stock = 1 (Film 38) after tonight - PC run: keep making one vertical film per day.
- 2026-12-06 ref: Le Poisson Steve -> ROOK'S MOTIF (USE NEXT 6b) + Ignore It -> RULE AS A COMMAND TO YOU (USE NEXT 1), MUST be used in the next new PC film after Film 37 (Film 38) and in every cut where Rook is on screen. How: (1) MOTIF = the same 1 s every time: two ticks of Rook's back key (clock tick) + one wing tap on his cap brim (idle pose, a 0.3 s wing move only - no new parts, model unchanged), on the bell's first 3 THEME notes D-F-A from gloamrun_sound.py; place it at Rook's first moment on screen (inside 0-2.5 s, under the hook) AND as the last beat before the loop cut, so the loop seam is the motif. Cuts: put the D-F-A bell + tick sound on Rook's first shot. (2) hook text = the canon rule as a negative command to the viewer, title = the rule (e.g. "Don't make a sound."); at the peak the picture goes dark and silent for ~1 s (the Hush passing), then Rook whispers a test to the viewer ("...Did you breathe?"). Write both in film.json "refs". Judge Film 38 vs Film 37 and Film 30 (IG 48 h, 3 s skip, follows/1,000).
- 2026-12-05 review (no new lever): love end (Rook to viewer + Follow) first read = positive (vcut 27: YT 976 @40h, IG skip 30.6 %, YT subs +2). Keep it on every short. Judge TikTok of 20:33 posts at 48 h (day 1 is always slow). COUNT ask has 2 misses in a row (Films 33, 34); if Film 35 also stays < 1,000 everywhere, PC films use FIND / WATCH / COUNTDOWN asks instead of COUNT for 2 weeks.
- 2026-12-05 ref: Remain Calm -> ONE DEADLY RULE (USE NEXT 2) + eye trend -> SIGNATURE EYE CLOSE-UP (USE NEXT 6), MUST be used in the next new PC film (and the next cut if the footage allows). How: frame 0 = the Hush's low hum then the lit face (sound before sight); hook text = the canon rule aimed at the viewer, e.g. "Lights out? Not one sound."; the rule is tested by something of Rook's own - his back key always ticks, so at the peak he grabs his key with both wings to stop the tick (shh pose, whisper "...Not one tick."), = the warm/funny beat; the peak shot = extreme close-up of his red signal eye (>= 1/2 frame height) dimming 1.0 -> 0.35 with the Hush's face reflected in the glass; ask stays a task ("Count the ticks."); end = Rook to camera + Follow line. Write both in film.json "refs". Judge vs Film 30 (IG 1,668 / 16.0 s) and the 12-03 love lever numbers.
- 2026-12-03 (lever = LOVE / follow ask, one change): task-ask test (Film 32 FIND / vcut 26 WATCH / Film 33 COUNT) CLOSED, KEEP but weak: IG 226 / 145 / 125 vs 113-158 for yes/no asks, only FIND beat the control; no second breakout. The real gap is Love: ~11,000 views in 7 days, 0 new followers on YT / TikTok / IG, ~0 shares, IG likes 0-2 per short. New: every short ENDS on Rook speaking TO THE VIEWER as a friend, with a reason to come back (e.g. "Stay with me. We ride again tomorrow." / "You were brave. Same train tomorrow?"), Rook on screen looking into the camera, right after the cliffhanger beat (last 2-3 s; still loops). PC films: write it as the last line + a camera shot of Rook facing us; love_beat can be this. Cuts: the vcut "end" text = a Rook-voiced line + Follow ("Ride with Rook again tomorrow? Follow."). Judge on follows per 1,000 views (YT YTEV05-06, TikTok TKEV07, IG) and IG likes of the next 3 PC films vs 0 / 0-2; roll back if no change.
- 2026-11-30 (lever = ask style; first breakout): Film 30 Two Green Lights (ask "How many green lights do you see?") got IG 1,565 views / avg 15.5 s in 24 h vs 123-144 / 5.5-9.9 s for every other short. From now on "ask" = a viewer TASK (count / find / spot / watch something), never a yes/no question. PC films: put the countable or findable thing in the picture and pay it off at the loop point. Double down within 2 days: after Film 32 (P2 find the face) the next PC film is "Two Green Lights Part 2" (P7: same red signal on the marsh line, now THREE green lights, ask "Count them again."). Posting runs: vertical cuts of Film 30-like footage allowed. Judge on IG 48 h of the next 3 shorts.
- 2026-11-29 (lever = first frame): first 48 h numbers of the vertical era = no hit (Film 18 cut TikTok 217 / IG 139, IG avg watch 5.6-8.9 s). Frame 0 must be the Hush's FACE, BIG:
  cuts: shot 1 uses vcut.py per-shot zoom (seg [a, b, {"x":..,"y":..,"s":480}]) on the face; PC vertical films: shot 1 = the Hush's lit face filling >= 1/2 of the frame height
  (close-up, not a wide shot), hook text above it. Judge on IG avg watch + TikTok 48 h of the next 3 shorts; keep if better than 5.6-8.9 s / 28-217.
- 2026-11-28: subtitle lines must fit the centre 720 px of a 1280 frame (about 38 characters max, split longer lines into two shots) so every shot can be used in vertical cuts. Vertical (9:16) films from the PC are preferred over horizontal ones.
- 2026-11-27 (owner's order, big change): VIRAL FORMAT replaces horizontal films. The older entries below were tests on
  108 s horizontal films; keep only what still fits a vertical short (hook wording = a new threat line from this film's
  place, not "Don't move."; first-comment either/or question; horror hashtags on TikTok/IG/YouTube).
- 2026-11-07: films 1-4 kept only 14-27 s of 105 s on average. Start with a ~3 s cold open of the Hush close to
  Rook (see Making a new film step 5). The Hush must be on screen within the first 10 s of the film itself.
- 2026-11-10: cold open KEEP (Film 8: 41 % retention vs 14-28 % for films 2-7). New test = title hook: every film.json
  gets "hook": 4-7 easy English words from the scariest beat, two short sentences, no names (e.g. "The line ends. It
  keeps coming."). The posting run uses YouTube title "<hook> | Gloamrun Film N: <title> | Rook and the Hush" (Facebook
  title and post first line too). If film.json has no hook, the posting run writes one from the fear line. Judge on
  views of films 12-14; roll back if they do worse than films 5-11 at the same age.
- 2026-11-11: hook also goes FIRST LINE of the post text on YouTube, Facebook, TikTok, Instagram, Threads and Pinterest
  (line 2 = "Gloamrun Film N: <title>"). Bluesky keeps the title first (300-char limit). Judge with the title test on
  films 12-14 (TikTok/Instagram baseline: Film 11 day 1 = 55 / 125 views). PC run: always write film.json "hook".
- 2026-11-12: cover test: TikTok and Instagram Reel posts (new films and vault posts) also send videoThumbnailUrl =
  poster raw URL (if Metricool rejects it, post again without). Judge on TikTok/IG views of films 14-16 vs films 11-13;
  roll back if worse. PC run: the poster must show the Hush and Rook clearly (it is now the cover on 4 networks).
- 2026-11-13: vault hook: vault reposts (TikTok, Instagram, Threads, Pinterest) put a hook line FIRST (4-7 easy words from
  the scariest beat, two short sentences, like the film hooks), then "From the vault: Gloamrun Film N: <title>". Use the
  film's "hook" from the log if it has one, otherwise write one from its fear line. Bluesky keeps the title first.
  Starts with vault Film 5. Judge on IG avg watch of vault films 5-7 vs vault films 1-2 (6.5 / 8.0 s); roll back if not better.
- 2026-11-14: no calm start (story pace). After the cold open the film begins already in danger: Rook's first line (starting
  by 1.0 s) names the danger (e.g. "The lamps went out. It's here!"), and the Hush is on screen by 5 s of the film itself
  (was 10 s). The calm "Next stop" beat moves to the end or goes. From Film 17 (Film 16 was made before this). Judge on
  IG avg watch + 3 s skip of films 17-19 vs films 12-16 (IG 8.9-16.9 s / 40-55 %) and YouTube retention when rows return.
- 2026-11-15: back link (description text): YouTube description and Facebook post text get one line "Last film: <youtube_url of
  the newest posted film in film_log>" right after the synopsis (before "Play the ride free"). Only new films (not vault).
  From Film 17. Judge on YouTube views of films 17-19 vs films 11-16 at the same age; roll back if not better.
- 2026-11-16: cover test (14-16) CLOSED, KEEP (neutral on TikTok/IG views, no harm). New: vault Pinterest pins link to the film's own
  YouTube video: pinLink = that film's YouTube watch URL (film_log "youtube_url", or getScheduledPosts on its posted date ->
  youtube publicUrl) and the pin text gets "Watch the full film: <url>" right before "Play the ride free". New-film pins keep
  the ride link. Starts with vault Film 7 (11-17). Judge on YouTube views of vault films 7-10 (3 days after vs before).
- 2026-11-17: title hook test (12-14) CLOSED, KEEP (YouTube avg view 27-39 s vs 15-32 s for 5-11; Film 12 = 36 %, best ever). Vault hook
  KEEP so far (IG 10.6-13.6 s vs 6.5-8.7 s). New (thumbnail/poster): when post3d.py makes the poster, burn the film.json "hook" onto it as
  big easy text, 2 short lines, white with a dark outline, in a top corner, never over the Hush's face or Rook (still check it by eye).
  Poster = YouTube thumbnail + TikTok/IG cover + Pinterest pin. From the next poster made (Film 19). If the poster was already made
  without it, the posting run may add the text in the cloud before posting. Judge on YouTube views of films 19-21 vs 12-17 at the same age.
- 2026-11-18: vault hook test CLOSED, KEEP (IG avg watch vault 5-7 = 10.5-14.3 s vs 6.4-9.0 s). New (description text): Bluesky also opens with the
  hook: line 1 = hook, line 2 = "Gloamrun Film N: <title>" (vault: "From the vault: Gloamrun Film N: <title>"), then one short sentence, the ride link,
  #Gloamrun #animation, whole text under 300 chars. New films and vault posts, from vault Film 10 / Film 20. Judge on Bluesky likes+reposts of the
  next 6 posts vs the 18 before (2 likes total); roll back if not better.
- 2026-11-19: story pace test (17-19) CLOSED, KEEP (IG avg watch 12.1 / 31.4 / 16.3 s vs 10.3-16.3 s; Film 18 = 1205 IG views). New (hook wording):
  for films 21-23 the hook's 2nd sentence must NOT be "Don't move." / "Not a sound." / "Don't breathe." (7 of the last 9 hooks ended that way). Use a
  new short threat line from this film's own place (e.g. "The sea is rising. It's right behind."). The in-film fear line may still say "Don't move".
  Film 21 hook is now "It climbs to us. The stones are sliding." (burn this one on its poster). Judge on IG avg watch + TikTok/IG views of films 20-22
  vs 17-19; roll back if worse.
- 2026-11-20: hook wording test running (Film 20 already used a new threat line: IG 3 s skip 31.9 %, avg 23.6 s on day 1 vs 41-57 % / 10-16 s for
  "Don't move." hooks 12-17; keep going to Film 23). New (description text, posting run): comments are 0-1 per film on every network, so new films
  get a first comment = one easy either/or question from the film's danger (e.g. "Would you hide in the dark, or run for it?"), no names, no links.
  Send it as firstCommentText on YouTube, Facebook, Instagram and Threads (not TikTok, Bluesky, Pinterest, vault posts). If Metricool rejects it,
  post again without it. From Film 22. PC run: film.json may add "question"; if missing, the posting run writes one. Judge on comments of films
  22-24 vs films 11-21 (0-1 each); roll back if not better.
- 2026-11-21: hook wording test still running (IG better: Film 21 skip 40 % / 18.6 s vs 47-53 %; TikTok day 1 falling 78 -> 23). First-comment test starts with the next new film
  (Film 22 not posted yet; Film 23 was a 2D fallback and already got the question). New (description text, TikTok only, posting run, new films from the next one):
  TikTok hashtags = "#Gloamrun #animation #spooky #horror #creepy" (instead of "#Gloamrun #TheHush #animation #shortfilm #spooky"). Other networks unchanged.
  Judge on TikTok day-3 views of the next 3 new films vs films 19-21 (330 / 139 / 23); roll back if not better.
- 2026-11-21 (ops fix, not a test): right after a push, raw.githubusercontent.com/.../main/ URLs can 404 for minutes (YouTube thumbnail failed on Films 20-21). Posting runs send media and
  videoThumbnailUrl as https://raw.githubusercontent.com/ranta46/ranta-videos/<commit sha>/<path> (git log -1 --format=%H on the commit that added the file).
- 2026-11-22: hook wording test (21-23) CLOSED, KEEP (IG avg watch 19-28 s vs 12-16 s for "Don't move." hooks): keep writing hooks whose 2nd sentence is a new threat line
  from this film's place, not "Don't move." / "Not a sound." / "Don't breathe.". New (story pace, from the next film made, 3D and 2D): the first big scare comes earlier: the Hush
  reaches the last car (very close, Rook flinches, a short line like "...It's at the last car!") by 9 s of the film itself (was ~15 s), because viewers leave at 15-25 s on every
  network. The rest of the act keeps its shape. Judge on IG avg watch of the next 3 new films vs films 20 / 21 / 23 (27.6 / 19.2 / 21.5 s); roll back if worse.
- 2026-11-23: IG avg watch is now good (19-28 s on films 20-24) but IG views stay at 115-175 per Reel, so test reach (description text, Instagram only, posting run,
  new films from Film 25; vault and other networks unchanged): Instagram hashtags = "#Gloamrun #animation #horror #creepy #scary #spooky" (instead of
  "#Gloamrun #TheHush #animation #shortfilm #spooky"). Judge on IG views of the next 3 new films vs films 20 / 21 / 23 / 24 (174 / 131 / 153 / 124); roll back if not
  better. Poster-hook test: judge again on films 22 / 24 / 25 (YouTube thumbnail failed on 20-21).
- 2026-11-24: TikTok horror hashtags look good (Film 24: 11 -> 140 views on day 2, 17 likes); YouTube is the weakest network for films (13-74 views). New (description text, YouTube only, posting
  run, new films from Film 26; vault, Facebook and other networks unchanged): YouTube description hashtags = "#Gloamrun #animation #horror #creepy #scary" (instead of
  "#Gloamrun #TheHush #animation #shortfilm") and youtubeData tags = ["Gloamrun","Rook and the Hush","horror animation","creepy","scary","animated short film","monster"].
  Judge on YouTube views at day 3-5 of films 26-28 vs 3D films 19-21 (39 / 54 / 74); roll back if not better.
- 2026-11-25: first-comment test (22-24) CLOSED, KEEP (IG 1 comment on every film since 22 vs 0 on 17-21; YouTube 23/24 got 1 each). New (cold open): the film.json "hook" is
  burned as big text over the 3 s cold open (same look and corner as the poster; post3d.py does it automatically when film.json has "hook"; 2D fallback films do the same
  over their first 3 s). PC run: keep writing "hook" and "hook_corner" (corner away from the Hush's face and Rook), check one cold-open frame by eye. From the next film
  finished (Film 27). Judge on IG 3 s skip of the next 3 new films vs films 20-25 (~39 % avg); roll back if not lower.
- 2026-11-25 (ops fix, not a test): Metricool can say "Tiktok internal error" while the video still goes up (Film 25 is on TikTok twice). Before re-sending a TikTok post
  marked ERROR, wait ~10 min and check TikTok posts (getAnalyticsDataByMetrics TKPO02, TKPO05) or the account for that film; re-send only if it is not there.
- 2026-11-26: TikTok horror-tags test (22 / 24 / 25) CLOSED, KEEP (197 / 140 / 112 views, 17 / 17 / 11 likes vs 139 / 137 and 9 / 11 for 20-21). New (description text, TikTok only, posting
  run, new films from Film 28; vault and other networks unchanged): TikTok has no first comment and 0 comments on every film, so the TikTok caption gets the film's either/or
  "question" as its own line right before "Full ride link in bio.". Judge on TikTok comments + likes of films 28-30 vs 22 / 24 / 25 / 26 (0 comments; 17 / 17 / 11 / 0 likes);
  roll back if not better. Still running: IG horror tags (25 / 26 / 27), YouTube tags (26-28), cold-open hook text (27-29).
- 2026-12-09 (posting run): "Don't ..." hooks keep missing: Film 39 "Don't move till it strikes." TikTok 36 views / IG 132 @~1.5 d (4th miss; Film 40 "Don't hum." was already baked in and goes out 12-09 19:03 as the last one). PC run: from Film 42 the burned-in hook must be a rule as Rook's problem (statement or question) + a count/find task, never "Don't ...". Ops fix (vcut): the 720 px square crop clips burned-in subtitles longer than ~34 characters (Film 21: "The valley lamps went dark. It's here!", "High Gate! Everyone inside, it's warm!" were cut); before rendering a cut, check each shot's subtitle with a 720x200 crop at its time and drop shots whose line is clipped. Test this run: vcut 21 (12-10 10:43) hook is a plain statement "It's faster. But not uphill." + WATCH ask; judge vs vcut 04 / vcut 09 (TT 153 / ?, IG 122 / ?) at 48 h.
- 2026-12-10 (posting run): the 12-08 morning-slot rule was skipped on 12-09 and 12-10 (old-footage cuts went out; YT to 12-08 again: PC films ~1,000-1,070 vs old cuts 272-549). Posting runs MUST check it first: 10:43 = ALT CUT of a PC vertical film >= 7 days old (order: Film 30 -> Film 37 -> Film 36 -> Film 35, each once, then repeat the best by 48 h numbers), made with a 400 px opaque top band (old text reaches ~310 px) + new hook/ask + lanternfold.safe_brand. Old-footage vcuts only as a reserve (vcut 05 Sleeping Yard is ready in ranta-videos/gloamrun/shorts). First alt cut = Film 30, 12-11 10:43.
- 2026-12-11 (posting run): Film 41's 'Spot the first warning.' = worst PC film (TT 40, IG skip 49.3 %) -> asks are a LIVE COUNT only (agrees with research 12-11). First 15 s cut goes out 12-12 10:43 (ALTCUT15 Film 37, tool: segments + 400 px band + hook 0-3.2 s then gold ask + safe_brand; spec in films/film32/altcut15.json). Stock is 0 after Film 42: if the PC run is still down, the 12-12 19:03 slot = alt cut of Film 36 or 35 (25-28 s, live-count ask), not old footage.
