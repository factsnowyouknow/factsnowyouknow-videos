# 3D story style (Blender) — the DEFAULT style since 2026-12-30 (Oriol)

Reference look: stylised 3D story told by a narrator (like the "fox" video, 3d/fox/), word-by-word captions (2–3 words,
white Inter Black with dark outline + soft shadow, y≈1290), a cut every 1.5–3 s, low/wide-angle cameras with slow push-ins,
bright saturated lighting (blue sky gradient, warm sun, AgX Punchy, exposure +0.5). Apple emojis pop in near the top.
Big stat overlays (green good / red bad) when there's a number. @factsnowyouknow watermark centred, semi-transparent.

## Pipeline
Reusable kit (preferred): 3d/lib3d.py (setup, materials, sky, camera, lights, glow, rings, labels, arrows, fox import, output)
and 3d/compkit.py (Story class: captions, emojis/overlays, time-stretch to the voice, seamless loop, music, final mux).
Templates: 3d/octo/ (procedural octopus, underwater) and 3d/pizza/ (room, table, pizza boxes, bitcoin coins, coin mountain,
calendar, confetti): `python3 scene.py <scene> still 0.3 <frame>` / `scene.py <scene> anim 0.42`, then
`python3 comp.py r 0 1 2 3 4 5 6 && python3 comp.py final`. They expect lib3d.py/compkit.py in /home/claude and output in
/home/claude/<name>/r<scene>/ — copy them there (or edit the paths). Older example: 3d/fox/.

1. `pip install --break-system-packages bpy` (Blender 5.x as a Python module). Only Cycles CPU works (no GPU: EEVEE fails).
2. Script lines (lines.txt) -> `python3 engine/cbvoice.py <dir> 0.8 0.4` (expressive voice, see PLAYBOOK 3b) -> durations. Plan scenes to the voice.
3. `scene.py <scene> still 0.3 [frame]` for quick checks of EVERY scene (fix framing first!), then
   `scene.py <scene> anim 0.42` per scene. Settings: samples 6, denoise, adaptive 0.06, bounces 3, persistent data.
   Cost: ~3–8 s/frame at 0.42 res -> keep a video ≤ ~450 rendered frames; run renders with run_in_background and poll.
   Reuse: time-stretch frames (comp2.py src_frame blends neighbours) instead of re-rendering to fit the voice.
   Paths in the fox template are hard-coded (/home/claude/fox, /home/claude/fox2, /home/claude/assets/Fox.glb, emoji in
   /home/claude/emoji, engine in /home/claude/facts): copy the folder to a new work dir and change them.
4. comp3.py (latest; scene lengths follow the voice automatically) / comp2.py: upscale to 1080x1920 + sharpen + vignette, captions, emojis, stat overlays, watermark, audio, concat.

## Seamless loop (mandatory)
- Last voice line starts a sentence the first line completes ("And scientists think that's because..." -> "foxes might...").
- Last scene = the opening shot's frames played backwards, so the final frame == the first frame. No end card, no fades.
- Music rendered longer and the overflow crossfaded onto the start (comp2.audio).

## Assets / licences
- Only CC0 or CC-BY assets, or models built procedurally in the script (preferred: primitives, low-poly, procedural
  materials — see moon3d.py for a procedural Moon). CC-BY assets MUST be credited in the caption.
- 3d/assets/Fox.glb: Khronos glTF-Sample-Assets "Fox" — model PixelMannen (CC0), rigging & animation tomkranis (CC BY 4.0),
  glTF conversion @AsoboStudio & @scurest (CC BY 4.0). Animations: Survey, Walk, Run.
- More rigged/animated CC0/CC-BY glTF models: github.com/KhronosGroup/glTF-Sample-Assets (raw.githubusercontent.com works).
- Never copy other creators' characters, logos or branded designs.

## Added 2026-12-31
- Templates 3d/tickle/ (procedural blob character in a living room), 3d/stomach/ (stomach character, acid, slime, cell grid), 3d/fireworks/ (night skyline, ballistic spark bursts + bloom in comp).
- compkit Story.GRADE = (saturation, contrast), e.g. (1.3, 1.25): Cycles+AgX renders come out pastel; grade them in comp.
- 3d/check.py <mp4> <sheet.jpg>: contact sheet + loop diff + audio level start/end.
- Voice QA: engine/asrcheck.py <dir...> (pip install faster-whisper; transcribes every vo line). Chatterbox mispronounces CAPS words -> voice lines lowercase, CAPS only in captions. engine/cbregen.py <dir> <idx> <seed> regenerates one line.
- Render speed seen: room+SSS character ~9 s/frame, simple dark scenes ~2-3 s/frame at 0.42.

## Added 2027-01-01
- Templates 3d/otters/ (Ocean-modifier sea at golden hour, procedural sea otters, kelp), 3d/nose/ (blob character in a bedroom + inside-the-nose tunnels), 3d/blink/ (blob with animated eyelids in a park, light dimming, transparent head with visual-cortex glow).
- OCEAN MODIFIER: wave_scale 0.6 makes ~0.6 m swells that swallow 1 m characters on some frames (stills at other frames looked fine!). Keep wave_scale <= 0.3 and make floating things ride the surface (otters/scene.py sea_h(): sample the evaluated ocean mesh per keyframe). Always check stills at frame 1 AND mid AND end.
- Render speed seen: room scene with blob ~10 s/frame, ocean ~6 s/frame at 0.42.

## Added 2027-01-02
- 3d/kit2.py: shared helpers (sph, bcube, cyl, tube, blob(mood="cold"/"wow", scarf+hat), shiver, snowfall, star_world). Copy next to lib3d.py in /home/claude.
- Templates 3d/earth/ (procedural Earth with clouds + atmosphere, textured Sun + halo, star world, orbit diagram, tilted axis; comp has a warm BLOOM pass), 3d/penny/ (copper coins with embossed text, studio spotlights, growing/shrinking stacks, living room + couch, glass jar via alpha), 3d/wombat/ (procedural wombat, Australian bush, cube poop, magnifier, see-through gut tube with a Cast-modifier lump morphing sphere -> cube).
- A Sun lamp must be AIMED (kit: sunlamp(src, dst) with to_track_quat) and emissive spheres need visible_shadow = False or a light inside them is blocked.
- Weekly compilation (Saturdays, PLAYBOOK 0b): 3d/compilation/build.py (items.json = [[file, chapter title], ...]) -> 1920x1080, blurred backdrop, 3-s title card + 2-s chapter cards, chapters.txt for the YouTube description. Re-encode to ~1.7 Mbit/s so the file stays < 100 MB for GitHub.
- Render speed seen: space scenes ~8-12 s/frame, bush/room ~12-20 s/frame at 0.42 while another job runs; bloom comp ~5 min per scene.
