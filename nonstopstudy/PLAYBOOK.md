# NonStopStudy — daily TikTok autopilot

NonStopStudy is Oriol's AI study app (quizzes from your notes, flashcards, oral practice marked by AI, study plans,
outlines, set-book summaries; tutor called NonStopAI). Every day: **2 promo videos in English** (Oriol, 2026-12-28: "for now only English"; Spanish is paused until he says otherwise). Oriol approved publishing automatically and gave permission for everything: never ask him for approval and never hold a video for him to see first. **No reports** (Oriol, 2026-12-28): do the analysis for yourself, log it in learnings.md, and adapt on your own. Only if publishing is blocked by something only he can fix (e.g. an account to reconnect), send him 1–2 sentences in Catalan saying what to do.

This folder is separate from @factsnowyouknow: never post NonStopStudy videos to the "now you know" accounts, and never
post factsnowyouknow videos to NonStopStudy.

## 0. Setup (fresh session)
```
git clone https://github.com/factsnowyouknow/factsnowyouknow-videos /home/claude/factsnowyouknow-videos
cd /home/claude/factsnowyouknow-videos/nonstopstudy
pip install -q --break-system-packages numpy playwright 2>/dev/null; python3 -m playwright install chromium 2>/dev/null || true
command -v ffmpeg >/dev/null || (apt-get -qq update && apt-get -qq install -y ffmpeg)
```
Test: `STILLS=0.1,3 python3 render.py specs/examples.json 04-EN-flashcards` → out/stills_*.jpg.

## 1. Accounts and languages
- Windsor `get_connectors` → tiktok_organic. **English** videos go to the account named **"NonStopStudy"**
  (data from Dec 2026: the English posts there got 200–750 views; the Spanish one got 10, so this account is English).
- Spanish is paused: make English only. Never post Spanish to the English account.
- Queue first: `queue/en/queue.json` lists prepared videos. Entries with status "approved" count as today's videos
  (oldest first; set "posted" after posting). Entries "pending_oriol" count as "approved" (Oriol removed that exception on 2026-12-28).

## 2. Posting times (analysis, every day)
1. `get_fields` then `get_data` for tiktok_organic, account NonStopStudy, last 28 days (trial plan = max 28–30 days):
   video_id, video_create_datetime, video_caption, video_views_count, video_likes, video_average_time_watched,
   video_full_watched_rate, video_shares, video_new_followers; and video_audience_countries_country/percentage.
2. Choose 2 slots (Europe/Madrid), ≥4 h apart, the first ≥90 min after the run starts. Prefer hours with the best median
   views; keep 1 slot exploring a new window. With little data, use the audience's local evening (TikTok 6–10 pm local).
3. Log reasoning in `schedule-log.md` (this folder).

## 2b. Learn every day (Oriol, 2026-12-28: "keep adjusting, see what works, test the content and hooks that work best")
1. Read `learnings.md` first: it is your memory across days.
2. Pull per-video stats for every post of the last 28 days (views, avg watch time, full-watch rate, likes, comments,
   shares, new followers) and match them to `posted.json` (hook, hook_type, feature, scene count, duration, slot).
3. Update the table in `learnings.md` with each video's numbers once it is ≥24 h old, and rewrite the "What works" /
   "What doesn't" bullets from the evidence (note sample size; with < 5 posts per variant, call it a hint, not a rule).
4. Choose today's 2 videos as: 1 EXPLOIT (best hook type + best feature so far) and 1 EXPLORE (a new hook type, feature,
   length or opening). Write the hypothesis for each in learnings.md ("Experiment log"), then judge it 2 days later.
5. Hook types to rotate and score: pov, pain-question, curiosity/why, challenge/speed, result-first, mistake/"stop doing",
   relatable-student-moment. Also test: 6 s vs 9 s, result-first vs problem-first opening, caption style, slot times.
6. Every Monday add a short "Weekly review" section: top 3 videos and why, what to stop, what to double down on.
7. Store in posted.json for every post: hook_type, feature, duration, scenes, slot, experiment id.

## 3. What to make (the hook is everything)
- Dec 2026 data: average watch time 1.2–3.6 s, so people swipe in the first 2 seconds. The FIRST frame must show a big,
  relatable hook (caption t0=0, "big":true, ≤ 9 words, one *highlighted* word, 1 Apple emoji). Patterns that work for
  study apps: pain point ("3 exams this week and you haven't started?"), POV ("POV: you finally stopped re-reading your
  notes"), curiosity ("This is why you forget everything you study"), challenge ("Your notes → a quiz in 10 seconds").
- 6–9 s total, 4–6 scenes, a caption change every 1.2–2 s, a tap or pan in most scenes, end on a "pop" result scene that
  loops back to the start. Show the product working (screenshot sequence), not a slideshow of menus.
- One feature per video. Rotate: notes→quiz (snap/paste), mistake explained, flashcards, oral marked by AI, exam plan,
  5-minute review, outline, tutor chat at 3 am, streaks/levels, set books. Vary audience: university, high school,
  exam prep (Spanish "oposiciones" only in Spanish videos).
- Never repeat a hook: check `posted.json` and `specs/*.json`. The `specs/examples.json` videos were made earlier and may
  already be posted: use them as style references only.
- Honest claims only (no fake reviews, no "100% pass", no invented numbers). The app is not on the App Store yet:
  CTA in captions = "link in bio" / "coming soon".
- Always Apple emojis (render.py fetches Apple PNGs automatically for any emoji in captions).

## 4. Build
- Write `specs/YYYY-MM-DD.json` with 2 specs: `YYYY-MM-DD-EN-<slug>`.
  Spec format is in render.py's docstring; examples in specs/examples.json (`mk` structure: scenes {img,d,pan,tap,tapT,pop},
  caps {t0,text,big}). `*word*` = yellow highlight.
- Screenshots: `img/CATALOG.md`. English → prefer `en_uni/…` (captured from the LATEST app on 2026-12-28; use the newest look), `en_batx/…` is older; Spanish → root names (Spanish exam-prep UI) or
  `es_batx/…`. tap = [x 0–1, y 0–1 of the full screenshot]; pan = [from, to, t0, t1] scroll as fraction of image height.
- Check framing before rendering: `STILLS=0.1,<mid>,<end-0.3> python3 render.py specs/DATE.json ID` and LOOK at the
  sheet: hook readable at 0.1 s, nothing cut off, caption ≤ 3 lines, emojis rendered, no empty screen. Fix and re-check.
  The bottom ~420 px of the video sit under TikTok's caption/buttons: the caption is at the top on purpose; never put the
  key message at the bottom.
- Render: `python3 render.py specs/DATE.json ID ...` → out/ID.mp4 (1080×1920, 30 fps, AAC, ~20 s per video to render).
  Check duration 6–10 s and audio present (ffprobe).

## 5. Publish
1. Copy the files to `nonstopstudy/videos/`, commit, `git pull --rebase` then `git push origin main` (the factsnowyouknow autopilot pushes to the same repo).
   URL: `https://raw.githubusercontent.com/factsnowyouknow/factsnowyouknow-videos/main/nonstopstudy/videos/<file>`
2. TikTok can't schedule. create_trigger is refused inside a scheduled run (needs live approval, seen 2026-12-29), so per slot
   use `send_later` (at = slot in Europe/Madrid) back into this run's own session, with a SELF-CONTAINED message (files in
   /tmp may be gone when it fires; say "post only once, check posted.json first"). The message must: post <URL> with `tiktok_organic_create_video_post`,
   account id of "NonStopStudy", caption, is_ai_generated false
   (screen recordings, not AI imagery), then clone the repo, append the result to `nonstopstudy/posted.json`, pull --rebase, push.
3. Caption: hook sentence + 1 line value + "Link in bio 📲" + 4–6 hashtags (#studytok #studywithme #studytips
   #exams #university #nonstopstudy; Spanish: #estudiar #oposiciones #selectividad #universidad #studytok #nonstopstudy).

## 6. Housekeeping and log (no report)
- posted.json entries: {date, slot, lang, id, hook, hook_type, feature, duration, scenes, experiment, file, tiktok_account, result}.
- Delete files in `videos/` older than 10 days. Keep `queue/es/` until posted.
- No report to Oriol. Write the day's log in learnings.md (videos, hooks, times and why, results, next experiment,
  anything that failed). If a step fails twice, skip that video, keep the others, and log what failed. The per-slot
  posting tasks use notifications {} and send no report either.
