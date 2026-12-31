# Roblox 3D Story Video Workflow

Always read `STATUS.md` first before doing anything. After completing any step (or hitting an error), update `STATUS.md` before replying.

## Hard Rules
- Never run full local video renders or the slow QA self-improve loop (`blocky-studio/lab/config.json` stays `"self_improve": false`).
- All projects live in `blocky-studio/projects/<slug>/`.
- Use the skill in `.agents/skills/blocky-3d-story-video` (same as `.opencode/skills/blocky-3d-story-video`).
- **Complete Movie Production Set:** Stage every Short with layered depth (foreground framing props, midground hero action, background structures/crowds) — zero bare sets or empty skies.
- **Zero Floating Objects:** All placed props go through `placeProps()`, which automatically Box3-grounds every object to `y = 0` via `groundToY()`. Never pass arbitrary floating `y` offsets unless intentionally hanging/mounted.
- **Growing 3D Prop Library:** Before building a Short, check `blocky-studio/src/engine/props/LIBRARY.md`. Whenever a Short needs a new prop, register it in `blocky-studio/src/engine/props/index.ts` and log it in `LIBRARY.md` so the library grows permanently.
- **Glossy Cheese Mascot:** Default hero uses `blocky-studio/data/main-character.json` with `"glossy": true` (`MeshPhysicalMaterial` toy-vinyl clearcoat finish in `src/engine/avatar/build.ts`).
- **Visible Speaking Characters:** Every character with spoken dialogue in `script.txt` MUST be spawned as a visible 3D character rig in the scene (with distinct outfit, hair, and accessories) unless explicitly tagged `narrator_only: true`. Never leave the camera staring at an empty desk while someone speaks.
- **Auto Project Naming:** When the user picks an idea number (e.g., `Build #3`), automatically create a clean 2–3 word lowercase hyphenated slug from the title (strip emojis/articles, e.g., `"The Shadow Bell 🔔"` -> `shadow-bell`). If that folder already exists in `blocky-studio/projects/`, append `-2`. Do NOT ask the user for a project name.

---

## Stage 1 — Pitch 10 Viral Ideas
Triggered when the user asks for ideas (or `STATUS.md` is `idle`).
1. Read `references/title-script-style.md`, `references/catalogue.md`, and `blocky-studio/lab/scores.csv`.
2. Pitch **10 original viral Roblox story Short ideas** modeled on top 2026 "In This World / In This Town" Shorts (like CannonAnimates):
   - Instant 1-second visual hook (`"In this world, ..."` or `"In this town, ..."`), funny/relatable underdog flaw, escalating disaster, clever Reframe where the flaw saves everyone, and a callback punchline.
   - Mix 8–9 World Stories (Title Case, 3–6 words, 1 emoji at end, present tense, no `"I"`) and 1–2 Time-Travel Comedies (ALL CAPS, ending with `...`).
   - 100% stageable with existing sets/VFX in `references/catalogue.md` (no engine rewrites) and zero overlap with sample worlds/names or `lab/scores.csv`.
   - Format:
     `#. Title`
     `   Hook: <one-line rule> | Flaw: <short flaw> | Sets: <set ids>`
3. Save the 10 numbered ideas into `STATUS.md` under `Pitched Ideas`, set `Stage: ideas_pitched`, and **STOP** to wait for the user's pick.

---

## Stage 2 — Build & Cloud-Render (One Pass)
Triggered when the user replies with a number (e.g., `Build #3`, `#3`, or `3`).
1. Pick the auto-generated `<slug>` from the chosen idea in `STATUS.md`, update `STATUS.md` (`Active Project`, `Chosen Idea`, `Stage: building`), and create `blocky-studio/projects/<slug>/`.
2. **Script (`script.txt`):**
   - Write 370–435 words (World Story) or 225–246 words (Time-Travel) matching `references/title-script-style.md`.
   - Run `python scripts/script_check.py projects/<slug>/script.txt` from `blocky-studio/` and fix all `CHECK` issues until it passes with 0 copied phrases.
3. **Set & Prop Production Design (Mandatory before `storyboard.json`):**
   - Design every location like a movie production designer with all 4 layers: **Architecture Shell** + **Anchor Furniture** + **Set Dressing** + **Story Props** + **Lighting Mood**. Never place isolated props in an empty space.
   - Read `blocky-studio/data/prop-catalog.json` first and **reuse** existing saved models.
   - For **any object not yet in `prop-catalog.json`**, immediately build a detailed multi-part procedural model in `blocky-studio/src/engine/props/<category>/<name>.ts`, register it in `blocky-studio/src/engine/props/registry.ts`, and permanently add it to `blocky-studio/data/prop-catalog.json` (and save reusable room layouts to `blocky-studio/src/engine/sets/presets/`).
   - Every placed object in `storyboard.json` / `scene.json` MUST use declarative `mount` rules (`floor`, `on_surface`, `wall`, `ceiling`, `held`) — never guessed floating Y-coordinates.
   - Run the Spatial Validator and fix every error before pushing to GitHub Actions:
     - `node scripts/validate_scene.mjs projects/<slug>/scene.json`
4. **Cast (`cast.json`):**
   - Create distinct, high-contrast outfits that read well in both day and night looks (no reused sample names).
   - Validate with:
     - `npx tsx scripts/validate.ts projects/<slug>/cast.json`
     - `python scripts/validate_cast.py <slug>`
4. **Shots (`make_story.py`):**
   - Model on `references/long-story-example.py` using exact 0-based word indices from `script.txt`.
   - 65–80 punchy shots (~1.4s avg), day -> dusk -> night lighting arc, varied framing (medium/close/wide + push-ins + whip-ins), clean spawns (no walls/tables blocking camera), real walking paths (`to`/`path`), alive faces (`talk`, expression swaps), and layered SFX from `sfx/usage.md`.
5. **Voiceover + Build + Cloud Render:**
   - Update `STATUS.md` to `Stage: rendering`.
   - From `blocky-studio/`, run:
     `python scripts/produce.py --project <slug> --tts auto`
   - (`produce.py` automatically uses `scripts/voice_engine.py` for Fish Audio "adam adam" with local Pocket TTS clone fallback, aligns words, builds `final.json`, mixes audio, pushes to GitHub, runs the 16-part `render-online.yml` workflow, and downloads `export/<slug>.mp4`.)
6. **Finish or Record Error:**
   - On success: update `STATUS.md` to `Stage: done`, record `export/<slug>.mp4`, and report completion.
   - On any error: save the exact failing step and error message in `STATUS.md` (`Stage: error`), stop cleanly, and tell the user what failed so OpenCode can resume.

---

## Resuming a Session (Antigravity CLI or OpenCode)
When asked to continue/resume:
1. Read `STATUS.md`.
2. If `Stage: error` and `audio/narration.wav` already exists, fix the failing file (usually `make_story.py` or `cast.json`) and re-run with `--tts skip` so the voiceover isn't regenerated:
   `python scripts/produce.py --project <slug> --tts skip`
3. If `Stage: rendering` was interrupted after `git push`, check the running GitHub Actions job with `gh run list --workflow=render-online.yml --limit 1`, watch it, and download `video-<slug>` into `export/<slug>.mp4`.