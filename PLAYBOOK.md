# @factsnowyouknow — daily autopilot playbook

Goal: every day, 3 new short videos (12–15 s, English) published on TikTok, YouTube Shorts and Instagram Reels,
each at a good time for the audience. Owner: Oriol (speaks Spanish/Catalan; reports to him in Spanish).

## 0. Setup (every run starts in a fresh session)
```
git clone https://github.com/factsnowyouknow/factsnowyouknow-videos /home/claude/factsnowyouknow-videos
bash /home/claude/factsnowyouknow-videos/setup.sh
```
This rebuilds the engine at /home/claude/facts (fx.py, neo.py, kit.py, m25/mt.py templates, f25/icons.py,
short/brain.py + short/vanish.py examples), the voice model at /home/claude/tts and Apple emojis at /home/claude/emoji.

## 1. Pick today's 3 posting times (analysis)
1. Windsor (`get_connectors`) gives account ids: tiktok_organic "now you know", youtube, instagram (if connected).
2. Read the last 14–28 days with `get_fields` then `get_data`/`show_data_report` per connector:
   views/plays, likes, shares, comments, followers, and each post's publish time. Also audience country if available.
3. Score each hour (Europe/Madrid time) by median views per post; prefer hours that worked, keep exploring:
   at most 2 of the 3 slots may repeat proven hours, 1 slot tries a different window.
4. With little data (<15 posts), use research defaults in the AUDIENCE's local time. The content is English, so assume a
   mostly US/UK audience unless the data shows otherwise: TikTok best 6–11 pm daily (weekend mornings too), Shorts 4–7 pm,
   Reels 6–9 pm (Buffer/Sprout 2026). Default Madrid slots if no data: 13:30, 19:30, 01:30.
5. Slots are 3 of the publisher's run times (12:27, 15:27, 18:27, 22:27 Madrid). Write the reasoning to `schedule-log.md`.

## 0. STYLE (Oriol 2026-12-30): every video is now 3D (Blender), looping, with the curious voice
- Read 3d/README.md first and build each video like 3d/fox/ (copy it as a template: scene.py, comp2.py).
- Order of work: write + verify all 3 scripts and voices, check stills of every scene of every video, THEN start renders
  in the background one video at a time; compose each as soon as its frames exist; queue it. If a video can't be
  rendered in time for its slot, queue it for the next free slot instead of rushing it.
- Slots: daytime only (12:27, 15:27, 18:27). Oriol says nights don't work and the data agrees (22h was the weakest);
  only test 22:27 again if the data later shows night posts doing well.

## 0b. GROWTH SYSTEM (Oriol 2027-01-01: "apply the faceless-account plan to the automated videos")
Source: the plan doc https://claude.ai/artifact/VP92zuncThhfFJYqo5Gygy (made for a Spanish law account; only the METHODS
apply here — @factsnowyouknow stays English curiosities).

Pillars (start weights; the learning loop 2c moves them with data, re-weigh every Sunday):
| Pillar | Weight | Examples |
| Money you didn't know (aspirational, surprising numbers) | 30% | bitcoin pizza, penny cost, compound interest stories |
| Body & space mind-blowers | 25% | brain energy, octopus hearts, moon footprints |
| Animal superpowers | 20% | fox magnetic hunting, ... |
| History told as a story | 15% | one person, one twist |
| "Is it true?" myth-busting | 10% | goldfish memory, lightning twice |

Every video (15–25 s):
1. 0–1 s HOOK: the surprising claim with its number, on screen AND in the voice.
2. 1–5 s SITUATION the viewer recognises (3D scene).
3. 5–15 s THE REVEAL: the fact, with one big number/word overlay.
4. 15–20 s TWIST or "why": the part people comment on.
5. LOOP: an unfinished line that the hook completes (PLAYBOOK 3b). No end card.
Hook formulas: "You've been doing X wrong your whole life" · "This costs more than it's worth" · "X has THREE…" ·
"In <year>, a man…" · "Scientists still can't explain…" · "Is it true that…? Not quite." · numbers > adjectives.
Never a claim the verified source doesn't support ("90% of people…" only with a source).

Search + captions: first caption line = the question as people search it ("why do foxes jump into snow"), the key words
also on screen, 3–5 specific hashtags (+ #nowyouknow), end with a question to drive comments.

Series: when a video beats the median by 1.5x, make a "Part 2" (same topic, next fact) within 3 days; when a comment
asks a good question, the next video on that topic answers it (say so in the caption: "You asked…").

Weekly YouTube long video (needed: from 2027-02-01 YPP entry = 1,000 subs + 8,000 watch hours or 20M Shorts views/90 d):
every SATURDAY run also build SUNDAY's compilation "N Mind-Blowing Facts You Didn't Know (Week X)": the week's Shorts
back to back, 1920x1080 (each vertical video centred over a blurred, darkened copy of itself), a 3-s title card and
chapter titles; upload only to YouTube. Queue entry: status "youtube_only" (the TikTok/IG publisher ignores it),
slot_date Sunday, slot "18:27", "youtube": "claude", "kind": "compilation"; that Sunday all 3 Shorts get "youtube": "oriol"
(Windsor allows 1 YouTube upload a day). Deliver it to Oriol with the others. Aim 6–10 min: if the week's Shorts
are shorter, add the previous week's best.

Weekly metrics (Sundays, in insights.md): average watch time + full-watch rate, saves + shares per 1,000 views,
profile visits and follows per 1,000 views, by pillar and hook type. Shares/saves beat likes when ranking.

Monetisation notes: TikTok Creator Rewards is not open to creators living in Spain, so don't plan on it. Priorities:
YouTube Partner Program (long videos), then a link-in-bio offer once the accounts pass 1,000 followers (ask Oriol first).

## 1b. Queue (no approval needed)
- Oriol (2026-12-28): publish ALL videos yourself, never ask him for approval first.
- `queue/queue.json` holds videos made in advance. Use every entry whose status is "approved" or "pending_review"
  FIRST, as one of today's 3 videos (oldest first), publish it like the others and set status "posted".

## 2b. Hooks that win the feed (do this every day, before choosing topics)
- Pull per-video stats for the last 28 days from Windsor (tiktok_organic, instagram, youtube; get_fields first):
  views, average watch time / retention or completion rate if available, likes, shares, comments, follows/profile visits.
- Rank posted videos (posted.json has `hook_type` and `topic_area`) by shares+follows per 1,000 views and by retention.
  Write the top 3 and bottom 3 with one line on why in `hooks-log.md` (date first). With < 5 posted videos or < 500 views
  total, say the data is too thin and rotate hook types evenly instead.
- Hook types (tag every new video with one in posted.json as `hook_type`):
  `shock_number` ("Your brain burns 20% of your energy"), `you_framing` ("You've never seen your own face"),
  `myth_bust` ("Goldfish don't have 3-second memories"), `curiosity_gap` ("This is why planes are white"),
  `comparison` ("A million seconds is 11 days. A billion is…"), `aspirational` (money: "Succeed quietly").
- Daily rule: 2 videos use the hook types/topic areas that performed best, 1 tests a different hook type.
- Hook craft: the payoff fact on screen AND in the voice in the first second; ≤ 8 words on the first frame, huge type,
  centred in the safe zone; no intro, no logo first; a visual that moves in frame 1; loop the ending into the start
  where possible (rewatches). Write 3 candidate hooks per video and pick the punchiest.

## 2c. Learning loop (Oriol: "keep adjusting, keep testing what works")
- `insights.md` is the account's running memory of what works. Read it before planning; update it after the analysis.
  Keep it short: current winners and losers by topic area, style (neon / money B&W), hook type, length (12 vs 15 s),
  emoji use and posting hour, each with the evidence (views, retention, shares, follows) and the date it was last checked.
- Decide from data, not hunches: a pattern needs at least 3 videos and a clear gap (e.g. ≥ 1.5× the median) before it
  changes the mix. Weak data = say so and keep testing.
- Every day: 2 videos exploit what currently works best (topic area + hook type + style), 1 is a deliberate experiment
  (new topic area, hook, style, length or hour). Write the experiment and its result in insights.md.
- Every Sunday run a weekly review over the last 7 and 28 days, rewrite insights.md's "Current strategy" section, and
  include a 3-line summary of what changed in that day's report to Oriol.
- Drop what keeps underperforming (3+ videos well below median); double down on what keeps winning.
- Deletion candidates: NEVER delete anything yourself. If a posted video has a factual error, a visible quality/framing
  problem, a misleading claim, or is drawing negative comments, list it in the report to Oriol under
  "🗑️ Propuesta para borrar" (platform, title, link, the reason in one line). Low views alone is NOT a reason: on TikTok
  and Reels old videos can still take off, and deleting them doesn't help the account. Oriol decides; he deletes it or
  tells Claude to in chat.

## 2d. Instagram likes/sends test (Oriol asked 2026-12-30: Instagram gets no likes, change the videos). Run 12-31 to 01-03
Baseline, first 6 reels: 754 views, 7 likes (0.9%), 0 comments, 0 sends, 0 saves; skip 35-55%. Same videos on TikTok: 2.2% likes.
Best evidence: "you" body fact (taller) = most likes on both apps; story format (janitor-secret) = best watch time, lowest skip.
- At least 2 of the 3 daily videos must be about the VIEWER or someone they know (body, sleep, habits, siblings, friends,
  partner, money habits), told as a mini story in the full-frame illustrated style. Max 1 "encyclopedia" fact a day.
- Every video needs a reason to SEND it: finish this sentence before making it: "I'd send this to my ___ because ___".
  If you can't, choose another topic. Last scene says it on screen and in the voice (e.g. "Send this to the friend who's
  always late"), instead of a FOLLOW button. One request only.
- First 1.5 s: a face or character reacting + max 5 words. No date/number scenes first (Cleopatra: 55% skip).
- Don't repeat a story template back to back: no more "had a secret / opened the will / millions" videos before 01-06.
- Instagram caption is its own text: line 1 = hook, line 2 = "Send this to...", 3-5 specific hashtags, no #fyp.
  Put it in the queue entry as "caption_instagram"; "caption" stays for TikTok.
- Track sends, saves and likes per reach for each reel in insights.md. Verdict on 01-04: keep it if likes per view
  at least double (>= 1.8%) or sends appear; otherwise change the visual style next, not only the topic.

## 2. Topics (no repeats)
- Read `posted.json` (all topics ever posted) and `engine/m25/scripts.py`, `engine/f25/scripts.py` (older topics). Never repeat.
- Daily mix: 1 money video (black/white spotlight style: big number OR aspirational "succeed quietly" angle),
  1 human body or space fact (neon style), 1 free choice (history, animals, geography, money) in whichever style fits.
- The surprising fact must be on screen and in the voice in the FIRST SECOND. 12–15 s total. Hook line ≤ 12 words.
- Verify every fact with WebSearch (two reliable sources: NASA, NIH, encyclopedias, official stats). Drop any claim that is
  disputed or has no traceable source (e.g. the "blood vessels = 100,000 km" myth). Money maths: compute in Python.
- Always include Apple emojis in the video (preference of the owner): `from emojiwrap import E, fetch` and wrap scenes,
  e.g. `E(scene, ("1f9e0", 540, 900, 260))`; code points from emoji-data (img-apple-160).

## 3. Make each video
- MINIMUM LEVEL (Oriol, 2026-12-29, after calling the first janitor video "horrible"): use `engine/short/secret.py` as the
  reference. A video is NOT publishable if it is a black screen with one or two still emojis and labels.
  - Every shot is a full-frame illustrated set (background, middle, foreground), never empty black; something always moves.
  - Tell a story: hook that opens a question, build-up, reveal in the last third, ending that invites a comment. For story
    videos do NOT give away the payoff number in the first second (this overrides the general "payoff first" rule there).
  - New shot or strong visual change every 1.5-3 s. Show the idea with a visual metaphor (e.g. money vault growing under
    the street), don't list words. Characters with emoji faces and drawn bodies. 12-21 s.
  - Look at a contact sheet of the finished video; if any shot looks empty or static, redo it before publishing.
- Folder: /home/claude/facts/short/<slug>/ with `lines.txt` (one sentence per line, last line "Follow for more.").
- Voice: `python3 /home/claude/facts/voice.py /home/claude/facts/short/<slug> 1.15`
- Script: copy `short/brain.py` (neon style) or `short/vanish.py` (money style) to `short/<slug>.py`, change scenes,
  keys, title. Money templates (TC counter, TA years, TB bars, TS slam, TT tiles, TX intro) are in m25/mt.py, examples in
  m25/specs.py; neon icons in kit.py + f25/icons.py, examples in f25/specs.py. Watermark "@factsnowyouknow" is automatic.
- Quality & framing (Oriol insists): the engine draws every scene inside the platform safe zone (fx.SAFE_NEO / SAFE_MONEY)
  and encodes at CRF 16. Keep all text, numbers and key visuals between y≈150 and y≈1480 and x≈60–960 of the 1080×1920
  canvas AFTER the safe-zone scaling (TikTok/Reels buttons cover the right edge, captions cover the bottom ~420 px).
  Nothing may be cut off, overlap, or sit tiny in a corner; main subject large and centred.
- Check: `python3 short/<slug>.py still 0.2` and `still 0.8`, look at stills.jpg (no overlaps, text readable,
  first frame not black), then `python3 short/<slug>.py all`. Output: /home/claude/facts/out/<title>.mp4, 11–16 s, has audio.

## 3b. Seamless loop + voice (Oriol 2026-12-30)
- Every video must LOOP without the viewer noticing: no "Follow for more" end card. The last voice line is the start of a
  sentence that the first line completes (e.g. last: "And scientists think that's because..." -> first: "foxes might hunt
  using Earth's magnetic field."). The last frame must match the first frame (end on the opening shot/layout, e.g. play
  the opening scene's camera move backwards, or return all elements to their starting positions). Music must wrap: render
  it longer and crossfade the overflow onto the start. No fade-in/out of music or picture at either end.
  Check: first and last frame nearly identical (mean abs diff < 5), audio level at start ~= end.
- Voice (Oriol 2026-12-30: "put intonation in it, questions must sound like questions, not flat, more human, closer to
  the viewer"): use engine/cbvoice.py (Chatterbox TTS, expressive; male timbre from engine/voice_ref.wav;
  exaggeration 0.8, cfg 0.4). Install once per run: `pip install --break-system-packages torch torchaudio --index-url
  https://download.pytorch.org/whl/cpu && pip install --break-system-packages chatterbox-tts` (~3 GB, a few minutes;
  ~30–45 s per line on CPU). Write lines for intonation: questions with "?", "..." for suspense, "!" for surprise,
  CAPS on the one punch word ("and JUMPS!"), talk to the viewer ("you", "actually", "imagine"), numbers in words.
  Listen-check proxy: every line must exist, no line longer than ~2x its expected length (Chatterbox can hallucinate):
  if so, regenerate it with another seed. engine/voice.py (Kokoro) is only the fallback if Chatterbox fails.
- 3D style (Blender, `pip install bpy`, Cycles CPU, no GPU): see /3d in this repo when present. ~3–8 s per frame at 42%
  resolution, so keep 3D shots short and reuse renders.

## 3c. YouTube split (Oriol 2026-12-30)
- Every queue entry gets "youtube": "claude" (exactly ONE per slot_date: the strongest) or "oriol" (he uploads it himself).
- The daily task "@factsnowyouknow subida a YouTube" (09:23 Madrid, after Windsor's daily quota resets at 09:00) uploads
  today's "claude" entry as private with publish_at = its slot and writes the id back as "youtube_id". Don't upload
  YouTube from the autopilot before 09:00 (the quota hasn't reset yet).

## 4. Publish
1. Copy to `videos/YYYY-MM-DD-<slug>.mp4` in the repo, commit, `git push origin main`.
   Public URL: `https://raw.githubusercontent.com/factsnowyouknow/factsnowyouknow-videos/main/videos/<file>`
2. YouTube LIMIT: Windsor free plan allows only 1 YouTube upload per day (resets midnight Pacific). Upload ONLY the
   day's strongest video to YouTube; the other 2 go to TikTok + Instagram only. If Oriol upgrades Windsor, upload all 3.
   YouTube now: `youtube_upload_video` privacy_status "private" + `publish_at` = slot time (ISO with +01:00 / +02:00),
   title ≤100 chars ending "#shorts", description with hashtags, tags, category_id "27", made_for_kids false.
3. TikTok + Instagram can't schedule, and a scheduled run can't create one-time tasks (blocked without approval).
   So (Oriol, 2026-12-29: always publish, never wait for approval) put each video in `queue/queue.json` with status
   "approved", "slot_date" (YYYY-MM-DD), "slot" (one of 12:27 / 15:27 / 18:27 / 22:27 Madrid), "file", "slug", "title", "caption".
   The recurring task "@factsnowyouknow publicador de la cola" runs at those times, publishes one due entry per run to
   TikTok "now you know" + Instagram "factsnowuknow" (is_ai_generated false, share_to_feed true; Oriol does NOT want the AI label),
   sets it "posted" and records the result in posted.json.
4. Append each video to `posted.json`: {date, slot, slug, title, topic, style, file, youtube_id, tiktok, instagram}.

## 5. Housekeeping
- Delete repo videos older than 10 days (they're already on the platforms) to keep the repo small.
- Report to Oriol in Spanish, short: the 3 topics, times and why, links, anything that failed.
- If a step fails twice, stop that video, keep the others, and report.
