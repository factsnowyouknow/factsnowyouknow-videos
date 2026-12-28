# NonStopStudy — daily TikTok autopilot

NonStopStudy is Oriol's AI study app (quizzes from your notes, flashcards, oral practice marked by AI, study plans,
outlines, set-book summaries; tutor called NonStopAI). Every day: **2 new promo videos**, made in **English and Spanish**
(same idea, two languages). Oriol approved publishing automatically: never ask him first. Reports to him **in Catalan**.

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
- **Spanish** videos go to a second TikTok account only if one is connected whose name contains "ES", "Español" or
  "España" (e.g. "NonStopStudy ES"). If there is none yet, keep the Spanish file in `queue/es/` and mention it in the
  report (Oriol may create @nonstopstudy.es and connect it in Windsor; when it appears, post the queued ones there first,
  oldest first, max 2 a day).
- Never mix languages on one account.

## 2. Posting times (analysis, every day)
1. `get_fields` then `get_data` for tiktok_organic, account NonStopStudy, last 28 days (trial plan = max 28–30 days):
   video_id, video_create_datetime, video_caption, video_views_count, video_likes, video_average_time_watched,
   video_full_watched_rate, video_shares, video_new_followers; and video_audience_countries_country/percentage.
2. Choose 2 slots (Europe/Madrid), ≥4 h apart, the first ≥90 min after the run starts. Prefer hours with the best median
   views; keep 1 slot exploring a new window. With little data, use the audience's local evening (TikTok 6–10 pm local).
3. Log reasoning in `schedule-log.md` (this folder).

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
- Write `specs/YYYY-MM-DD.json` with 4 specs: `YYYY-MM-DD-EN-<slug>`, `YYYY-MM-DD-ES-<slug>` for each idea.
  Spec format is in render.py's docstring; examples in specs/examples.json (`mk` structure: scenes {img,d,pan,tap,tapT,pop},
  caps {t0,text,big}). `*word*` = yellow highlight.
- Screenshots: `img/CATALOG.md`. English → `en_uni/…` or `en_batx/…`; Spanish → root names (Spanish exam-prep UI) or
  `es_batx/…`. tap = [x 0–1, y 0–1 of the full screenshot]; pan = [from, to, t0, t1] scroll as fraction of image height.
- Check framing before rendering: `STILLS=0.1,<mid>,<end-0.3> python3 render.py specs/DATE.json ID` and LOOK at the
  sheet: hook readable at 0.1 s, nothing cut off, caption ≤ 3 lines, emojis rendered, no empty screen. Fix and re-check.
  The bottom ~420 px of the video sit under TikTok's caption/buttons: the caption is at the top on purpose; never put the
  key message at the bottom.
- Render: `python3 render.py specs/DATE.json ID ...` → out/ID.mp4 (1080×1920, 30 fps, AAC, ~20 s per video to render).
  Check duration 6–10 s and audio present (ffprobe).

## 5. Publish
1. Copy English files to `nonstopstudy/videos/`, Spanish to `nonstopstudy/queue/es/` (or `videos/` if a Spanish account
   exists), commit, `git pull --rebase` then `git push origin main` (the factsnowyouknow autopilot pushes to the same repo).
   URL: `https://raw.githubusercontent.com/factsnowyouknow/factsnowyouknow-videos/main/nonstopstudy/videos/<file>`
2. TikTok can't schedule: per slot create ONE one-time scheduled task (create_trigger, run_once_at = slot,
   Europe/Madrid, permission auto) whose prompt is self-contained: post <URL> with `tiktok_organic_create_video_post`,
   account id of "NonStopStudy" (and the Spanish one with the Spanish URL if it exists), caption, is_ai_generated false
   (screen recordings, not AI imagery), then clone the repo, append the result to `nonstopstudy/posted.json`, pull --rebase, push.
3. Caption: hook sentence + 1 line value + "Link in bio 📲" + 4–6 hashtags (#studytok #studywithme #studytips
   #exams #university #nonstopstudy; Spanish: #estudiar #oposiciones #selectividad #universidad #studytok #nonstopstudy).

## 6. Housekeeping and report
- posted.json entries: {date, slot, lang, id, hook, feature, file, tiktok_account, result}.
- Delete files in `videos/` older than 10 days. Keep `queue/es/` until posted.
- Report to Oriol in **Catalan**, short (SendUserMessage): the 2 ideas and hooks, posting times and why, yesterday's
  numbers for the account (views, avg watch time, new followers) and one lesson for tomorrow. If a step fails twice, skip
  that video and say what failed.
