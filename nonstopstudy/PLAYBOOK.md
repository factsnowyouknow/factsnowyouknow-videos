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

## 3. What to make (changed 2026-12-30 after the data review — read this first)
**Data (Windsor, 12-26 → 12-30):** Oriol's own posts with a REAL photo of a study desk/notes and one short relatable line
in TikTok's native white text got 10–114 likes and 2.5–4 s average watch. Every autopilot video in the
"white/dark card with app screenshots" format got 0–2 likes, 0.7–1.1 s average watch and ~60–80 views. The app-demo
look reads as an ad and people swipe in under a second. So:

**Default format = "aes" (study-aesthetic photo), at least 1 of the 2 daily videos, ideally both:**
- Background = a real photo from `img/aes/`: Oriol's own photos, or free-licence Unsplash photos listed in
  `img/aes/CREDITS.md` (Unsplash License allows commercial use). NEVER Pinterest/TikTok/RedNote images or other people's
  photos, never AI-generated, never a photo with text already burnt in. To add more, use images.unsplash.com photos that
  are NOT Unsplash+ and add them to CREDITS.md. Full screen, slow Ken Burns zoom (`zoom`), 1–3 photos, 2–3 s each.
- Text = ONE relatable student line, lower-case, TikTok native look (white, medium weight, centred, `\n` for line
  breaks), ≤ 14 words, max 1 Apple emoji. Feelings, not features: "me promising myself I'll start tomorrow 🫠",
  "3 exams in 5 days and I'm still choosing a pen colour", "the library at 8 am vs me at 8 am".
- A second line may turn it towards the app in plain words ("until an app started telling me what to do each day").
- End card (1.5–1.8 s): `end` with a phone showing ONE app screenshot + "NonStopStudy / link in bio". The app appears
  only at the end — never in the first 3 seconds.
- 5–8 s total. Music = lofi.py (automatic for tpl "aes").
- Spec example:
  `{"id":"…","tpl":"aes","scenes":[{"bg":"aes/desk_night_01","d":2.6,"zoom":[1.02,1.1]},{"bg":"aes/notes_02","d":2.6,"zoom":[1.1,1.03],"dx":-10}],
    "caps":[{"t0":0,"text":"me promising myself\nI'll start studying tomorrow 🫠"},{"t0":2.6,"text":"until an app started\ntelling me what to study each day 📚"}],
    "end":{"img":"en_uni/today","d":1.8,"label":"NonStopStudy","sub":"link in bio"}}`
- Never reuse the same photo two days running; track it in posted.json ("bg").
- If `img/aes/` has fewer than 6 photos, post only ONE video that day (the old card format, dark text-first hook,
  ≤ 6 s) and remind Oriol in the report that the photo library is missing.

**Old card format (tpl.html):** at most 1 per day and only as an EXPLORE test, dark theme, text-only first 1.3 s.

**Captions:** short and human, like Oriol's: 1 line + a question that invites comments ("what's your worst study
habit?") + 3–4 hashtags (#studytok #studywithme #university #nonstopstudy). No long feature descriptions.

**General rules (unchanged):** honest claims only (no fake reviews, no "100% pass", no invented numbers); the app is not
on the App Store yet, CTA = "link in bio"; never repeat a hook (check posted.json and specs/*.json); always Apple emojis.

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
