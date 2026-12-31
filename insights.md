# Insights — @factsnowyouknow

## Current strategy (checked 2026-12-29)
- LENGTH: keep 12–15 s. Short videos (≤15 s, n=6) average ~15% full-watch vs ~7% for 20–38 s (n=18). Clear gap (≥2x). [evidence: TikTok 28 d]
- MONEY: aspirational / quiet-wealth angle beats compounding maths. "Succeed and disappear" 74 likes/1k + 3 follows; 38 s compounding videos 8–18 likes/1k. Only 1 aspirational video so far: keep testing (n<3).
- TOPICS: space/earth/nature fun facts sit at the median (~700–1000 views, 30–65 likes/1k). Landmark/curiosity (Statue of Liberty) got the top reach (2238). Not enough per-area data to drop anything yet.
- HOURS: views per hour sit in a narrow 700–900 band; no hour clearly wins (18h has the single best video). Keep 2 proven slots + 1 explore.
- Instagram: 4 reels, 129–157 views each; story format (janitor-secret) has the best watch time (11.9 s) and lowest skip (35% vs 39–46%). (2026-12-30)
- FORMAT: illustrated story sets (Oriol's minimum since 2026-12-29) hold viewers: janitor-secret 17% full-watch at 21 s. n=1, keep testing; likes are low, so end with a question that invites comments.

## Experiments

- 2026-12-29 EXPERIMENT: myth_bust hook on an animal topic ("Bulls can't even see red") in the untested 22:30 slot. Hypothesis: myth_bust + animals beats the ~770 median and gets more comments (people argue). Result (2026-12-30, ~11 h in): weak start, 525 views (median 729), 4 likes/1k, 11% full-watch; IG 129 views. Recheck on 12-31; 22:30 slot paused meanwhile.
- 2026-12-30 EXPERIMENT: comparison hook on a history topic (Cleopatra closer to the Moon landing than to the pyramids) in the 15:27 slot, illustrated story style, 16.6 s. Hypothesis: comparison + history gets above-median reach and comments. Result (12-31, ~1 day): 729 views (same as everything else), 3 shares + 1 follow, 19% full-watch = 2nd best share rate; 0 comments. Positive but n=1: keep comparison in the rotation.
- 2026-12-29 bulls myth_bust/22:30 final: 737 views, 4 likes/1k, 11% full-watch: weakest of the autopilot. myth_bust + night not repeated.
- 2027-01-01 EXPERIMENT (made 12-31): timely topic on the day it matters (fireworks colours on New Year's Day, chemistry, curiosity_gap) at 12:27, 3D night scene with bloom. Hypothesis: a timely topic beats the flat ~730 baseline (reach) and gets shares. Check 01-02/01-03.

- 3D/Blender loop style (from 12-31): first posts go out 12-31 (fox, octopus, pizza). Compare their views/full-watch/shares vs the 2D story videos on 01-01/01-02 before changing anything else.
- Chatterbox voice: CAPS punch words get mispronounced ("METAL" -> "meat owl", "ITSELF" -> "IT yourself", "KNOWS" -> "knew asks"). Keep CAPS only in the on-screen caption, write the voice line in lowercase. Check every line with faster-whisper (base.en) before rendering. (2026-12-31)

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
