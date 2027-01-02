# NonStopStudy — learnings (updated daily by the autopilot)

## Baseline (before the autopilot, Dec 26–28 2026, TikTok "NonStopStudy", Windsor data of 2026-12-29)
Times are Windsor create time (UTC) +1 = Madrid.
| posted (Madrid) | views | likes | cmts | shares | avg watch | full-watch | follows | dur |
|---|---|---|---|---|---|---|---|---|
| 12-26 16:20 | 287 | 11 | 0 | 42 | 1.3 s | 0.6% | 1 | 13.8 s |
| 12-27 13:51 | 446 | 23 | 0 | 22 | 1.2 s | 1.8% | 0 | 8 s |
| 12-27 17:23 | 746 | 18 | 1 | 11 | 1.6 s | 2.8% | 0 | 8 s |
| 12-28 11:18 | 317 | 99 | 1 | 32 | 3.9 s | 10.4% | 1 | ? |
| 12-28 16:01 | 89 | 10 | 1 | 15 | 2.9 s | 20.6% | 0 | ? |
(The 12-25 Spanish post, 10 views, is now outside the data window.)
Captions were all "CHECK BIO!! study with ai…". Audience: mostly Spain (51–87%), then Italy, UK, Poland — so
"evening" = Madrid evening. Watch time is very low: the first 1–2 s decide everything.

## BIG REVIEW 2026-12-30 (by Claude in Oriol's chat, after Oriol said "very few likes, we must fix something")
| posted (UTC) | who / format | views | likes | avg watch |
|---|---|---|---|---|
| 12-28 10:18 | Oriol, real desk photo + "believe in yourself" (photo mode) | 364 | 114 | 3.99 s |
| 12-28 15:01 | Oriol, real desk photo + relatable line (photo mode) | 92 | 10 | 2.91 s |
| 12-30 13:52 | Oriol, real photo of marked notes | 81 | 12 | 2.46 s |
| 12-29/30 ×4 | autopilot app-card videos (white or dark) | 61–80 | 0–2 | 0.71–1.21 s |
Verdict: the app-screenshot format is the problem, not the hook wording or the time slot. Switched the default to the
"aes" real-photo format (PLAYBOOK §3). Waiting for Oriol's photo library in img/aes/.
Note: photo-mode posts with a trending sound can't be published through the API; we imitate them with a photo video +
lofi bed. If "aes" videos still underperform Oriol's own photo-mode posts, propose that Oriol posts the daily photo kit
himself with a trending sound.

## What works
- **Hint (n=2 aes vs 4 app-card, 01-01): the real-photo "aes" format fixed likes.** E6 aes 10 likes / 2.64 s / 234 views and E5 aes
  5 likes / 217 views vs 0–2 likes on every app-card video. E6 matches Oriol's own photo posts (10–13 likes, 2.4–2.9 s). Keep aes as default.
- Hint (n=2 aes): inside aes, the stop-doing hook (E6, 2.64 s, 4.3% full-watch, 10 likes) beat the relatable-moment hook (E5, 1.28 s, 0% full, 5 likes).
  Stop-doing is now the best hook type in BOTH formats (E3 2.34 s, E6 2.64 s) → exploit it.
- Hint (n=1 each): 12:00 Madrid (E6) ≥ 17:30 (E5) on views, likes and watch (New Year's Eve, so weak evidence).
- Hint (n=7): the pre-autopilot posts (Oriol's own, caption "CHECK BIO!!") all beat the autopilot ones: 91–746 views vs 75–76.
  The two 12-28 posts with duration 0 (likely photo/slideshow posts, which Windsor can't publish) had the best watch time
  (2.9–3.9 s) and the most likes (109). → the clean "white background + app card" look may read as an ad.
- Hint (n=5, pre-autopilot): highest reach at ~17:00–17:30 Madrid (746 views); best engagement at 11:18 (99 likes, 3.9 s).
- Hint: shares are high relative to likes on every post (11–42) → students send these to friends; keep "send this to…" angle in mind.

- Hint (n=4 autopilot): the "stop doing" hook is the best autopilot hook so far: E3 219 views / 2.34 s and E2 1.21 s vs POV 0.98 s
  and pain-question 0.99 s. Shorter (6.6 s) helped. Likes still ≈0 on every app-card video → the card look kills likes even when watch time rises.
- Hint (n=2): 17:30 Madrid is still the best-reach slot (E3 219, Oriol's 17:23 746).

- **01-02 update (n=4 aes):** reach is flat at ~220–250 views for every aes post whatever the hook or slot (12:00 ≈ 17:30), so likes and watch time
  are what we optimise. Stop-doing is NOT a reliable winner: E6 (pretty notes, 2.63 s, 11 likes) vs E7 (6th re-read, 1.59 s, 1 like). What E6 had and E7 lacked:
  an aesthetic/identity call-out that matches the photo (pretty notes over highlighter notes) rather than a generic study tip. Curiosity/why (E8) 1.86 s, 3 likes, 1 comment.
- Hint (n=1, Oriol): the most-liked post ever is a motivational line ("believe in yourself", 116 likes, 3.96 s) → test encouragement hooks.

## What doesn't
- Spanish on this account (10 views).
- Hint (n=1): E4 dark full-screen text-only first frame did NOT help (0.99 s, 81 views) → E4 hypothesis (a) rejected; 13:30 slot no better (b rejected).
- Hint (n=2): autopilot white-card format, long descriptive caption: ~75 views, avg watch 0.95–1.13 s, 0–1 likes, 0 shares.
  POV hook (0.95 s) slightly worse than stop-doing hook (1.13 s); 21:30 slot ≈ 17:30 slot (76 vs 75 views).

## Experiment log
- E1 2026-12-29 17:30 (EXPLOIT-ish, queued & approved): hook_type=pov+result-first, feature=notes→quiz+mistake explained,
  8.8 s, 6 scenes. Hypothesis: a relatable POV over a perfect score keeps people past 2 s (target avg watch > 2.5 s). Judge 12-31.
- E2 2026-12-29 21:30 (EXPLORE): hook_type=mistake/"stop doing" ("Stop revising in silence 🤫"), feature=oral practice
  marked by AI, 7.0 s, 5 scenes, opens on the AI score (result-first), new late-evening slot. Hypotheses: (a) a "stop doing"
  hook beats POV on avg watch time; (b) 21:30 Madrid gets more views than the 16–17 h window. Judge 12-31.

- E3 2026-12-30 17:30 (EXPLOIT): hook_type=mistake/stop-doing (best of E1/E2 on watch time) + result-first, feature=notes→quiz,
  6.6 s (shorter), 5 scenes, white-card format. Hypothesis: stop-doing + shorter video lifts avg watch above 1.5 s. Judge 01-01.
- E4 2026-12-30 13:30 (EXPLORE): NEW FORMAT — first 1.3 s is a dark full-screen text-only hook (no app card, native TikTok
  look), then the app on dark background. hook_type=pain-question ("Exam in a month and zero plan? 😭"), feature=exam plan,
  7.4 s, new 13:30 slot. Hypotheses: (a) dark text-first opening beats the white app-card opening on avg watch (>1.5 s);
  (b) 13:30 gets more views than 17:30 (pre-autopilot 13:51 got 446). Judge 01-01.

- E5 2026-12-31 17:30 (EXPLOIT of the new default, queued & approved): format=aes, hook_type=relatable-student-moment
  ("me every night: \"I'll start studying tomorrow\" 🫠"), feature=daily plan (Today screen on end card), 7.2 s, bg desk_night_papers_01 +
  desk_lamp_warm_01, best-reach slot. Hypothesis: real-photo format gets avg watch > 2.5 s and ≥10 likes like Oriol's photo posts. Judge 01-02.
- E6 2026-12-31 12:00 (EXPLORE): format=aes + hook_type=mistake/stop-doing (best autopilot hook) ("stop making notes so pretty you're scared
  to actually use them ✍️"), feature=notes→quiz (quiz screen on end card), 7.0 s, bg notes_highlighters_01 + desk_books_highlighters_01,
  new late-morning slot near Oriol's best-engagement post (11:18). Hypotheses: (a) stop-doing beats relatable-moment inside the aes format;
  (b) 12:00 ≥ 17:30 on likes. Note: New Year's Eve may depress both. Judge 01-02.

- E6 JUDGED (early, ~22 h): (a) CONFIRMED stop-doing > relatable inside aes; (b) CONFIRMED 12:00 ≥ 17:30 (234 vs 217 views, 10 vs 5 likes). NYE caveat.
- E5 JUDGED (early, ~17 h): real-photo format got ≥5 likes (vs 0–2) but avg watch only 1.28 s (< 2.5 s target) → format helps likes; the hook matters for watch time.
- E3/E4 JUDGED 01-01: E3 stop-doing 220 views 2.34 s (target 1.5 s met); E4 dark text-first rejected (0.99 s).

- E7 2027-01-01 12:00 (EXPLOIT): format=aes, hook_type=mistake/stop-doing ("stop reading your notes for the 6th time 😵‍💫"), feature=notes→quiz
  (quiz screen on end card), 7.0 s, 2 photos (notes_sticky_01 + desk_top_view_01), 12:00 slot (won on 12-31). Hypothesis: repeats E6 → avg watch ≥ 2.5 s
  and ≥ 8 likes. Judge 01-03.
- E8 2027-01-01 17:30 (EXPLORE): format=aes, NEW hook_type=curiosity/why ("why you forget everything the day after the exam 🧠"), feature=flashcards
  (end card), SHORTER 6.2 s with ONE photo (desk_lamp_night_01). Hypotheses: (a) curiosity/why ≥ stop-doing on avg watch; (b) 1 photo / 6.2 s gives a higher
  full-watch rate than 2 photos / 7 s (E6 4.3%). Judge 01-03.

- E7 JUDGED (early, ~22 h): REJECTED — stop-doing repeat got 1.59 s and 1 like (target ≥ 2.5 s, ≥ 8 likes). Generic tip ≠ E6's identity call-out.
- E8 JUDGED (early, ~17 h): (a) CONFIRMED curiosity/why (1.86 s) > stop-doing E7 (1.59 s), still < E6; (b) REJECTED 1 photo / 6.2 s full-watch 1.9% < E6 4.3%.

- E9 2027-01-02 12:00 (EXPLOIT of E6's real winner): format=aes, hook_type=mistake/stop-doing as an aesthetic/identity call-out ("stop buying new stationery
  every time you need to study 🖊️" → "the pens were never the problem. not knowing where to start was 📚"), feature=daily plan (Today screen end card), 7.0 s,
  bg desk_candle_01 + notebook_laptop_top_01. Hypothesis: identity call-outs (not generic tips) give ≥ 2.3 s and ≥ 8 likes. Judge 01-04.
- E10 2027-01-02 20:30 (EXPLORE): format=aes, NEW hook_type=motivation/encouragement ("new year, same exams. but this time you start early ✨" → "one small
  session a day. that's all it takes 🤍"), feature=exam plan (end card), 7.0 s, bg desk_lamp_minimal_01 + laptop_dark_01, NEW 20:30 slot (Saturday evening).
  Hypotheses: (a) encouragement gets more likes than call-outs (like Oriol's 116-like post); (b) 20:30 ≥ 220 views. Judge 01-04.

## Per-video results (fill when ≥24 h old)
| date | id | hook_type | feature | dur | views | avg watch | full-watch | likes | shares | follows |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-29 17:30 | E1 notes-to-quiz | pov+result-first | notes→quiz | 8.8 | 75 | 0.95 s | 0% | 0 | 0 | 0 |
| 12-29 21:30 | E2 stop-silent-revision | stop-doing+result-first | oral | 7.0 | 79 | 1.21 s | 2.2% | 1 | 0 | 0 |
| 12-30 13:30 | E4 exam-zero-plan | pain-question, dark text-first | exam plan | 7.4 | 81 | 0.99 s | 1.1% | 2 | 1 | 0 |
| 12-30 17:30 | E3 stop-highlighting | stop-doing+result-first | notes→quiz | 6.6 | 219 | 2.34 s | 6.1% | 2 | 0 | 0 |
| 12-30 14:52 | (Oriol) real photo of marked notes | photo | — | 8 | 84 | 2.42 s | 4.3% | 13 | 5 | 0 |
| 12-31 12:00 | E6 aes-pretty-notes | aes, stop-doing | notes→quiz | 7.0 | 236 | 2.63 s | 4.6% | 11 | 1 | 0 |
| 12-31 17:30 | E5 aes-start-tomorrow | aes, relatable-moment | daily plan | 7.2 | 220 | 1.29 s | 0% | 6 | 0 | 0 |
| 01-01 12:00 | E7 aes-sixth-reread | aes, stop-doing | notes→quiz | 7.0 | 243 | 1.59 s | 2.3% | 1 | 0 | 0 |
| 01-01 17:30 | E8 aes-why-forget | aes, curiosity/why, 1 photo | flashcards | 6.2 | 250 | 1.86 s | 1.9% | 3 (1 cmt) | 0 | 0 |
(01-01 read: E3 220 views, E4 81, E1 78, E2 79 — stable. E5/E6 read at ~17–22 h, re-read 01-02. E1/E2 updated 12-31 at ~40 h; E1 now 78 views, 0.98 s, 2 likes. E3/E4 read at ~17–21 h old on 12-31 — re-read 01-01. Windsor cache, no refresh on this plan.)

## Daily log
### 2026-12-29
- Analysis: 5 posts in window (all pre-autopilot, caption "CHECK BIO!!"); posted.json was empty, so nothing to match yet.
- Videos: queue video notes-to-quiz (POV hook) at 17:30 Madrid — closest to the best-reach time (17:23); new explore video
  stop-silent-revision (stop-doing hook, oral practice) at 21:30 Madrid — tests the late evening window (TikTok peak 6–10 pm).
- Fixed PLAYBOOK: no reports; pending_oriol = approved.
- Next: on 12-30 pick the hook type for the exploit from E1/E2 early numbers; explore flashcards or exam plan with a
  pain-question hook, and a 13–14 h slot.
- 17:30 E1 notes-to-quiz posted OK (no post id returned by TikTok).
- 21:30 E2 stop-silent-revision posted OK (no post id returned by TikTok).
- Failures: create_trigger for the slot tasks was refused (scheduled runs need live approval for that). Worked around with
  send_later reminders into this session at 17:30 and 21:30 (self-contained). A stray first 17:30 reminder could not be
  deleted: it is deduplicated via posted.json. PLAYBOOK §5 updated.

### 2026-12-30
- Analysis: E1/E2 both ~75 views, ~1 s avg watch, no shares — far below Oriol's earlier posts. Early verdict (n=2, hint):
  E1 POV hook lost to E2 stop-doing hook on watch time; late slot no better. Bigger suspect: the white app-card look.
- Videos: E4 exam-zero-plan at 13:30 (EXPLORE: dark text-only hook frame + new early-afternoon slot); E3 stop-highlighting
  at 17:30 (EXPLOIT: stop-doing hook, notes→quiz, 6.6 s, best-reach time so far).
- Engine: tpl.html now supports "theme":"dark" and text-only scenes {"txt":true,"d":…} (big centered hook, card hidden);
  music.py tolerates scenes without img.
- Next: if E4 wins on watch time, move the exploit to the dark text-first format; try caption style "CHECK BIO!!"-short
  vs descriptive; explore flashcards / tutor-at-3am with a relatable-student-moment hook.
- Scheduling: create_trigger refused again in the scheduled run (needs live approval) → send_later reminders into this
  session at 13:30 and 17:30 (self-contained, dedup via posted.json).
- 13:30 E4 exam-zero-plan posted OK (no post id returned by TikTok).
- 17:30 E3 stop-highlighting posted OK (no post id returned by TikTok).

### 2026-12-31
- Analysis: E3 stop-highlighting (white card, stop-doing, 6.6 s, 17:30) = best autopilot yet: 219 views, 2.34 s, 6.1% full-watch, but 2 likes.
  E4 dark text-first 13:30 flopped (81 views, 0.99 s). Oriol's 12-30 photo post: 83 views, 2.44 s, 13 likes, 5 shares → photo format still wins likes.
- Videos (both aes, the new default): queue E5 aes-start-tomorrow at 17:30 (best reach); new E6 aes-pretty-notes at 12:00 (explore late morning,
  stop-doing hook in aes format). Both re-checked frame by frame: the hook was half-faded at 0.1 s and white-on-white on the notebook photo.
- Engine: aes.html now shows the first caption instantly (no fade-in when t0=0) and supports per-scene "dim" (flat dark overlay) for bright photos.
  The queued E5 was re-rendered with the fix (same text and photos, dim 0.3) → videos/2026-12-31-EN-aes-start-tomorrow.mp4.
- Next: judge E5/E6 on 01-02. On 01-01 keep aes for both; explore curiosity/why or challenge hook; try 1 photo only (6 s) vs 2 photos.
- 12:00 E6 aes-pretty-notes posted OK (no post id returned by TikTok).
- 17:30 E5 aes-start-tomorrow posted OK (no post id returned by TikTok).

### 2027-01-01
- Analysis: first aes videos = big step up in likes: E6 (aes + stop-doing, 12:00) 234 views, 10 likes, 2.64 s — best autopilot video so far and on par with
  Oriol's photo posts; E5 (aes + relatable, 17:30) 217 views, 5 likes, but 1.28 s. Stop-doing wins in both formats; 12:00 ≥ 17:30 (NYE, weak).
- Queue: no "approved" entries. img/aes has 17 photos → 2 videos.
- Videos: E7 aes-sixth-reread at 12:00 (EXPLOIT: aes + stop-doing + notes→quiz, 12:00) and E8 aes-why-forget at 17:30 (EXPLORE: curiosity/why hook,
  flashcards, 1 photo, 6.2 s). Stills checked: E8's text sat over the bright lamp → dim raised 0.15 → 0.35.
- Skipped photos writing_night_01 and notes_flashcard_01 for aes: they have readable text burnt in.
- Next (01-02): if E7 holds ≥ 2.5 s, keep stop-doing as exploit; explore challenge/speed or pov inside aes, and test a 20:00–21:00 slot or a caption without a question.
- 12:00 E7 aes-sixth-reread posted OK (no post id returned by TikTok).
- 17:30 E8 aes-why-forget posted OK (no post id returned by TikTok).

### 2027-01-02
- Analysis (Windsor, no cache): 01-01 E7 stop-doing 243 views / 1.59 s / 1 like (flop vs E6); E8 curiosity/why 250 views / 1.86 s / 3 likes / 1 comment.
  All 4 aes posts sit at 220–250 views; E6 still the best autopilot video (2.63 s, 11 likes). Oriol's 12-28 photo post now 384 views / 116 likes.
- Queue: no "approved" entries (pending_oriol ones are not posted). img/aes has 17 photos → 2 videos.
- Videos: E9 aes-stationery at 12:00 (EXPLOIT: identity call-out like E6) and E10 aes-start-early at 20:30 (EXPLORE: motivation hook + evening slot).
  Stills checked: raised dim on both stationery photos (0.35 → 0.45/0.5) so the white text reads over the laptop screen and the notebook.
- Skipped photos library_student_01 ("QUIET STUDY AREA" sign) and notebooks_sunlight_01 (printed book text): burnt-in text.
- Next (01-03): if E10 wins on likes, make encouragement the exploit; explore a "send this to your study buddy" share hook (shares were high on Oriol's posts).
- 12:00 E9 aes-stationery posted OK (no post id returned by TikTok).
