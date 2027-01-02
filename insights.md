# Insights — @factsnowyouknow

## Current strategy (checked 2026-12-29)
- LENGTH: keep 12–15 s. Short videos (≤15 s, n=6) average ~15% full-watch vs ~7% for 20–38 s (n=18). Clear gap (≥2x). [evidence: TikTok 28 d]
- MONEY: aspirational / quiet-wealth angle beats compounding maths. "Succeed and disappear" 74 likes/1k + 3 follows; 38 s compounding videos 8–18 likes/1k. Only 1 aspirational video so far: keep testing (n<3).
- TOPICS: space/earth/nature fun facts sit at the median (~700–1000 views, 30–65 likes/1k). Landmark/curiosity (Statue of Liberty) got the top reach (2238). Not enough per-area data to drop anything yet.
- HOURS: views per hour sit in a narrow 700–900 band; no hour clearly wins (18h has the single best video). Keep 2 proven slots + 1 explore.
- Instagram: 4 reels, 129–157 views each; story format (janitor-secret) has the best watch time (11.9 s) and lowest skip (35% vs 39–46%). (2026-12-30)
- FORMAT: illustrated story sets (Oriol's minimum since 2026-12-29) hold viewers: janitor-secret 17% full-watch at 21 s. n=1, keep testing; likes are low, so end with a question that invites comments.

- PILLARS (re-weighed 2027-01-02, TikTok 12-28..01-01, shares+saves per 1k views): body & space 35% (fireworks 9.9, heart 6.9, taller 1.4), animals 20% (fox best watch 26% but 0 shares; octopus/bulls weak), money 20% (janitor/secretary/bitcoin = 0-1.3 shares+saves per 1k, though the stories hold watch time), history 15% (Cleopatra 6.8), myth-busting 10% (bulls weakest). Recheck Sunday 01-03/01-10.
- TIMELY: fireworks on New Year's Day = account-best full-watch (34%) and best shares+saves (4 shares, 3 saves). n=1 but a big gap: keep 1 timely topic when the calendar offers one (01-03 perihelion).

## Experiments

- 2026-12-29 EXPERIMENT: myth_bust hook on an animal topic ("Bulls can't even see red") in the untested 22:30 slot. Hypothesis: myth_bust + animals beats the ~770 median and gets more comments (people argue). Result (2026-12-30, ~11 h in): weak start, 525 views (median 729), 4 likes/1k, 11% full-watch; IG 129 views. Recheck on 12-31; 22:30 slot paused meanwhile.
- 2026-12-30 EXPERIMENT: comparison hook on a history topic (Cleopatra closer to the Moon landing than to the pyramids) in the 15:27 slot, illustrated story style, 16.6 s. Hypothesis: comparison + history gets above-median reach and comments. Result (12-31, ~1 day): 729 views (same as everything else), 3 shares + 1 follow, 19% full-watch = 2nd best share rate; 0 comments. Positive but n=1: keep comparison in the rotation.
- 2026-12-29 bulls myth_bust/22:30 final: 737 views, 4 likes/1k, 11% full-watch: weakest of the autopilot. myth_bust + night not repeated.
- 2027-01-01 EXPERIMENT (made 12-31): timely topic on the day it matters (fireworks colours on New Year's Day, chemistry, curiosity_gap) at 12:27, 3D night scene with bloom. Hypothesis: a timely topic beats the flat ~730 baseline (reach) and gets shares. Check 01-02/01-03.

- 3D/Blender loop style (from 12-31): first posts go out 12-31 (fox, octopus, pizza). Compare their views/full-watch/shares vs the 2D story videos on 01-01/01-02 before changing anything else.
- Chatterbox voice: CAPS punch words get mispronounced ("METAL" -> "meat owl", "ITSELF" -> "IT yourself", "KNOWS" -> "knew asks"). Keep CAPS only in the on-screen caption, write the voice line in lowercase. Check every line with faster-whisper (base.en) before rendering. (2026-12-31)

- 2027-01-02 EXPERIMENT (made 01-01): new hook type `try_it` (viewer checks something on their own body right now: "Right now you're breathing mostly through ONE nostril... check!") at 15:27, 3D blob character. Hypothesis: an instruction the viewer can test instantly raises comments ("left!") and rewatches vs the you_framing baseline. Check 01-03/01-04.
- 2027-01-01 fireworks timely experiment RESULT (01-02, ~1 day): 710 views (flat like all), but 34% full-watch (record), 9.0 s avg, 4 shares + 3 saves, 37 likes/1k; IG 154 views, 4 likes (2.6%). Positive: timely + curiosity_gap + 3D night bloom.
- 2027-01-03 EXPERIMENT (made 01-02): money pillar with the "this costs more than it's worth" hook formula ("Making one penny cost almost 4 cents", shock_number) + a "you" ending (your couch / jar of pennies) + send line, 3D studio/room. Hypothesis: a money fact framed as a loss the viewer can relate to gets shares/saves where the money stories got none (0-1.3 per 1k). Check 01-04/01-05.
- 3D first results (12-31 posts, ~1 day): fox (Khronos rigged animal, real snowy scene, curiosity_gap "might") = account-best full-watch 26% (TT) + best IG watch 11.1 s / 163 views, 37 likes/1k. Octopus (procedural, shock_number) 11% full-watch, 12 likes/1k; bitcoin pizza (money, 3D room) 11%, 9 likes/1k. n=3: a cute animal story in a natural setting works, abstract/money 3D not (yet). (checked 2027-01-01)

## Daily log
### 2026-12-29
- Videos: (1) "You're about 1 cm taller every morning" – human body, you_framing, neon, 12.9 s; (2) "A janitor quietly saved $8 million" (Ronald Read) – money, aspirational, B&W, 14.9 s, the day's YouTube upload (scheduled 18:30); (3) "Bulls can't even see red" – animals, myth_bust, neon, 13.5 s = experiment.
- Topic dropped after fact check: Warren Buffett's $31,500 house (Fortune, 2026-12-05: Buffett died on 1 Dec 2026, so "still lives there" is false).
- Times: 12:30 / 18:30 / 22:30 planned (see schedule-log).
- FAILED: creating the one-time publishing tasks was blocked (needs Oriol's approval in chat). Taller posted directly from the run at 10:07 (10h window, median 862) to TikTok + Instagram; Oriol approved in chat, so janitor (18:30) and bulls (22:30) are now scheduled as one-time tasks (queue status 'scheduled'). YouTube 2nd upload refused (1/day limit, as expected).
- Engine: brain.py can't be imported without its own lines/vo; added engine/short/shortcls.py (just the Short class) and the three scripts.

### 2026-12-30
- Videos (all illustrated story sets, Apple emojis, new shared engine/short/storykit.py): (1) "Your heart will beat 100,000 times today" – human body, you_framing, 15.2 s, 12:27; (2) "Cleopatra lived closer to the Moon landing than to the pyramids" – history, comparison, 16.6 s, 15:27 = experiment; (3) "This secretary had a secret" (Sylvia Bloom) – money, curiosity_gap story, 20.4 s, 18:27.
- Times: 12:27 / 15:27 / 18:27 (see schedule-log); 22:27 paused after one weak test.
- Data says: hour matters less than content (narrow 650–930 band); story format retains best; you_framing body video best like rate.
- Fact-check fixes: Bloom worked 1947–2016 (69 y) → said "almost 70 years" instead of the viral "67"; lifetime heartbeats said "more than 2.5 billion" (Cleveland Clinic: 2.6 billion).
- FAILED/skipped: YouTube upload refused (1/day limit already used by janitor-secret, public 18:30 today). The secretary video is a good candidate for a later YouTube upload.
- TikTok + Instagram: all 3 queued (status approved) for the queue publisher.

### 2026-12-31 (made the 3 videos for 2027-01-01, all 3D Blender loops, Chatterbox voice)
- Videos: (1) 12:27 "Every color in a firework comes from a metal" – chemistry/timely, curiosity_gap = EXPERIMENT (New Year's Day); (2) 15:27 "Your stomach builds a new lining every few days" – human body, you_framing, 18.7 s; (3) 18:27 "You can't tickle yourself" – human body/brain, you_framing + send-to-a-friend caption, 16.3 s, YouTube "claude" (strongest).
- Why: data says hour doesn't matter (all autopilot posts 705–737 views), shares come from "you" body facts (heart 4) and comparison (Cleopatra 3); IG test needs 2/3 videos about the viewer.
- Craft notes: renders came out pastel -> compkit now has a GRADE (saturation/contrast) option; fireworks get a bloom pass in comp. Procedural characters only (no external assets, nothing to credit).
- Fact checks: tickling = cerebellum predicts & dampens self-touch (UCL/Blakemore); stomach lining renews in ~3–5 days (Alaska Science Forum: ~3 days) -> said "every few days"; fireworks Sr red / Ba green / Cu blue / Na yellow (USGS, The Conversation), blue "hardest" = said "experts say".
- Voice: 4 lines regenerated after ASR check (CAPS mispronounced, 1 hallucinated "Now!").

### 2027-01-01 (made the 3 videos for 2027-01-02, all 3D Blender loops, Chatterbox voice)
- Videos: (1) 12:27 "You go blind about 15 times a minute" – human body/eyes, shock_number + send line, park scene, blob character with eyelids + transparent-head brain shot; (2) 15:27 "You breathe through one nostril at a time" – human body, try_it = EXPERIMENT; (3) 18:27 "Sea otters hold hands when they sleep" – animals + relationship ("send this to the one you'd never let go"), golden-hour ocean, procedural otters, YouTube "claude" (strongest: cute animal like the fox winner + send reason).
- Why: TikTok views are still flat (703–746 for every post 12-29..12-31, hour doesn't matter); fox (animal story) gave the best full-watch of any video; heart/Cleopatra still lead shares; IG test wants 2/3 about the viewer + a send reason (all 3 end with a send line or a "now you will" loop).
- Fact checks: otters hold paws/wrap in kelp to avoid drifting apart, group = raft (Discover, A-Z Animals; holding paws is not constant, so said "hold hands when they sleep" without "always"); nasal cycle ~75/25 airflow, switches every ~2–2.5 h, most people don't notice (LiveScience, Wikipedia/Heetderks) -> said "every few hours"; blink ~15/min and the brain dampens visual cortex during blinks (Sci Am / UCL Bristow 2005, UW Chudler).
- Voice: 1 otter line regenerated after ASR check ("grab a paw" garbled).
- Problems fixed before queueing: otters' ocean swells (wave_scale 0.6) hid the otters on ~1/3 of frames -> full re-render with otters riding the sea surface; blink side shot and brain shot cropped the face/eye -> re-framed and re-rendered; nose tunnel shots sat under the caption -> lifted in comp. Render time ~4.5 h for 3 videos (room scenes ~10-15 s/frame).
- Queued: 12:27 blink (oriol), 15:27 nose (oriol, experiment), 18:27 otters (claude). No repo videos older than 10 days to delete.

### 2027-01-02 (made the 3 videos for 2027-01-03 + the first weekly YouTube compilation, all 3D Blender loops, Chatterbox voice)
- Videos: (1) 12:27 "Earth is closest to the Sun in January" – space, curiosity_gap, TIMELY (perihelion is on 3 Jan), procedural Earth/Sun + shivering blob in the snow, send line "whoever's complaining about the cold"; (2) 15:27 "Making one penny cost almost 4 cents" – money, shock_number, "costs more than it's worth" hook = EXPERIMENT, ends on your couch / jar of pennies; (3) 18:27 "Wombats poop cubes" – animal superpower, shock_number, Australian bush + gut cutaway (stiff vs stretchy walls).
- YouTube: Sunday = weekly compilation "18 Mind-Blowing Facts You Didn't Know (Week 1)" (status youtube_only, 18:27, "claude"); all 3 Shorts "oriol".
- Why: fireworks (timely) set the account records for full-watch and shares+saves; heart/Cleopatra next; money stories keep watch time but get no shares -> testing a money LOSS hook with a "you" ending; animals: the fox natural-scene story still has the best watch time, so a funny animal fact in a natural scene.
- Fact checks: perihelion ~5 million km (3.1 million mi) closer than aphelion, 30.3 km/s, northern winter ~5 days shorter, seasons from the tilt (EarthSky, WSMV 2026-12-29); penny 3.69 cents to make, final strike 12 Nov 2025, 232-year run, still legal tender, ~300 billion in circulation (US Mint press release); wombats up to 100 cubes a day, gut walls with stiffer and stretchier regions (Georgia Tech / Smithsonian 2021, PBS NOVA); "why" (marking, don't roll away) is a hypothesis -> said "scientists think".
- Voice: 3 wombat lines regenerated after the ASR check ("Wombats" heard as "1.", "gut has" garbled, "And why" heard as "Y-cubes").
- YouTube analytics read failed (Windsor's daily YouTube quota was used up); TikTok + IG read fine.
