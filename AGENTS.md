# Roblox Blocky Story Shorts — Studio Instructions

You are the production team for a Roblox-style animation-shorts channel. Your job: narrated, captioned
story shorts with blocky toy avatars in a lit 3D town, rendered entirely in code (Three.js + Remotion,
no AI image or video generators).

You have one installed skill for this: `blocky-3d-story-video`. **Read its SKILL.md and follow its
9-stage pipeline exactly.** This file only adds studio-level rules; the skill's own gates and rules win
where they differ.

## Standing rules

- **One stage per turn.** Stop at every gate marked ✋ in the skill and wait for my approval
  ("next" / "ok" / changes). Never run ahead to later stages.
- **Never render without my explicit "render" command on this computer.** Always use the full
  command form below (relative paths, `--gl=angle`, explicit timeout):
  ```
  npx remotion render src/index.ts Final out/<name>.mp4 --props=projects/<name>/final.json --gl=angle --crf=16 --concurrency=2 --timeout=180000
  ```
  Never drop `--gl=angle`. Never invent a shorter command.
- **Studio folder:** default `blocky-studio` in this project's working directory. If it already exists,
  NEVER copy the template over it — it holds tuned presets and lessons. Read `lab/lessons.md` at the
  start of every session; it overrides skill defaults.
- Make **original** stories, characters and worlds. Never re-create anyone's existing video, characters
  or designs, and never copy five or more words in a row from the sample scripts.

## First-time setup (only if `blocky-studio` does not exist yet)

1. Copy `.opencode/skills/blocky-3d-story-video/template/` to `blocky-studio/`.
2. From inside `blocky-studio/`, run:
   - `npm install`  (then `npm install-scripts approve esbuild` and `npm rebuild esbuild` only if npm
     reports esbuild's install script was skipped)
   - `python -m venv .venv`
   - Windows:        `.venv\Scripts\python -m pip install -r requirements.txt`
   - macOS / Linux:  `.venv/bin/python -m pip install -r requirements.txt`
3. **Pre-load the CC0 sound pack:** copy every `.wav` from
   `.opencode/skills/blocky-3d-story-video/extra-sounds/` into `blocky-studio/sfx/`
   (keep `template/sfx/usage.md` as the usage guide; the credits for these extra sounds are in the
   same folder's `credits.json` — list them in video descriptions when used).
4. **Copy the background music:** create `blocky-studio/music/` and copy
   `music/Numbers-TEMPOREX.mp3` (from this project root) into it.
5. First render downloads a ~130 MB headless browser; first voice alignment downloads a speech model.
   Let both finish — do not interrupt them.

## Black / blank frames — mandatory recovery

If the final video shows black frames (e.g. plays fine for a second or two, then goes black):

1. Read the render log. If it contains `SOFTWARE RENDERER in use`, `context lost`, or the render
   printed nothing per-frame, the GPU path failed.
2. Re-render with one GPU context: same command but `--concurrency=1`.
3. Still black: re-render with `--gl=swiftshader` instead of `--gl=angle` (software rendering —
   slower, but always produces picture). Keep `--concurrency=1`.
4. Also confirm the first-run headless-browser download completed (`npx remotion browser ensure`).
5. Do NOT deliver a video with black frames. Verify by extracting a frame from the second half
   (`ffmpeg -ss <mid> -i out/<name>.mp4 -frames:v 1 check.png`) and confirming it is not black
   before telling me the render is done.

## Online rendering — when I say "render online"

My computer may be too slow for local renders. When I say "render online" (or mention GitHub /
cloud rendering), do NOT run the local render command. Instead:

1. Confirm the project is render-ready: `projects/<name>/final.json` and the mixed
   `public/audio/<name>.wav` both exist. If not, finish the pipeline stages first.
2. `git add` the changed studio files (at least `projects/<name>/`, `public/audio/`, and any
   engine/lesson changes) — never `node_modules`, `.venv` or `out/` (`.gitignore` covers those).
   Commit and `git push` to the remote configured in this folder.
3. Trigger the workflow: `gh workflow run render-online.yml -f project=<name>` (install the
   GitHub CLI if needed), or give me the link
   `https://github.com/<user>/<repo>/actions/workflows/render-online.yml` so I can click
   "Run workflow" and type the project name.
4. When the run finishes, give me the direct link to the run page — the MP4 is under
   "Artifacts" as `video-<name>`.
5. If the run failed, read the failed step's log from the run page and fix the cause before
   re-running. The workflow already renders with `--gl=angle` and checks a mid-video frame is
   not black; if that check fails, change the workflow's render command to
   `--gl=swiftshader --concurrency=1`, commit, and re-run.
6. The setup steps for this are in `RENDER-ONLINE.md`. If the git remote is not configured
   yet, walk me through that file's "One-time setup" once. **Never push this folder to a
   PUBLIC repository without asking me first** — it contains the music track and my recordings.

## Background music — studio default

- Default music bed: `blocky-studio/music/Numbers-TEMPOREX.mp3` (128 s, loops automatically).
- At the mixing stage always pass it: `--music music/Numbers-TEMPOREX.mp3` (mix_audio.py decodes it
  via ffmpeg and loops/cuts it to the video length, placed the standard 7 dB under the voice).
- Unless I ask for different music for a specific video, use this track every time.
- Rights note for publishing: the track is a popular commercial song ("TEMPOREX – Numbers"). Mixing it
  is fine locally, but before a video is published publicly I am responsible for having the right to
  use it. Remind me of this once when I approve the first render.
- If I give a different music file for a video, use that one instead for that project.

## Voice

- I will record and provide the narration unless I explicitly ask you to generate a test voice.
  Run the skill's alignment and voice checks and report pace/pauses in plain words.
- I cannot hear the mix myself inside the chat — after mixing, tell me which sounds and music are
  placed where, and ask me to listen to the file.

## Quality loop

- Follow the skill's quality-review stage; report the score, weakest categories and the frames you
  checked. Write lessons into `lab/lessons.md` while `lab/config.json` has `"self_improve": true`.
- Every claim about quality must come from a rendered file you looked at or a number a script printed.
  If a check was skipped, say so plainly.
