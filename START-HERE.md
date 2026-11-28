# START HERE — Roblox Animation Shorts for OpenCode

A ready-to-use package for making narrated Roblox/blocky-style story shorts with AI coding agents.
Everything is pre-audited (no malware, no data collection — all network activity is library installs
and optional public-domain sound downloads) and pre-arranged for OpenCode.

## What's inside

```
Roblox-Animation-OpenCode-Pack/
├─ AGENTS.md                      <- the "superprompt": OpenCode reads this automatically
├─ RENDER-ONLINE.md               <- render on GitHub's computers instead of your own (slow PC fix)
├─ .github/workflows/
│  └─ render-online.yml           <- the online rendering workflow (used by RENDER-ONLINE.md)
├─ .opencode/skills/
│  └─ blocky-3d-story-video/      <- the skill (engine template, references, sound library,
│     │                              plus the 10 extra CC0 sounds in extra-sounds/)
└─ music/
   └─ Numbers-TEMPOREX.mp3        <- your default background music, wired into the studio
```

## One-time requirements (on your computer)

- **Node.js 18+** — https://nodejs.org
- **Python 3.10+** — https://www.python.org
- **ffmpeg** — https://ffmpeg.org (or `winget install Gyan.FFmpeg` / `brew install ffmpeg` / `sudo apt install ffmpeg`)
- ~2 GB free disk space and internet for the first setup (video libraries, a ~130 MB headless browser,
  a speech model)

## Setup (2 minutes)

1. **Put the folder anywhere** you keep projects (e.g. `C:\videos\` or `~/videos/`).
2. Open a terminal **inside `Roblox-Animation-OpenCode-Pack/`** and run `opencode`.
   OpenCode auto-discovers the skill in `.opencode/skills/` and the instructions in `AGENTS.md`.
3. Type:
   ```
   Set up the studio for Roblox blocky story videos
   ```
   It creates `blocky-studio/`, installs everything, and copies in the extra sounds and your music.
   First setup takes a few minutes.

## Making a video

Just type in the same folder:

- `Make a blocky Roblox-style story video` — starts the 9-stage pipeline:
  10 titles -> script -> your voice-over -> characters -> storyboard -> sound -> render -> review.
- The agent **stops for your approval at every stage** and **never renders until you say "render"**.
- A 2-minute video takes roughly **20-30 minutes to render** on a normal PC. Don't let the PC sleep.
- Record your voice clean, no music — the studio adds music and sound effects itself
  (your TEMPOREX track is the default bed, mixed 7 dB under the voice).

## Publishing note

"TEMPOREX – Numbers" is a popular commercial song. The agent will remind you once before your first
render: publishing a video with it is your responsibility to clear. For a zero-risk alternative, ask
the agent to mix with the built-in synthesised pad (omit `--music`) or fetch CC0 music.

## If your computer is slow (low RAM)

Rendering happens on your machine by default, and it needs memory. If your PC struggles
(e.g. 4 GB RAM) or renders take forever, the pack now includes a free way to render on
GitHub's computers instead: finish the video up to the "render-ready" stage in OpenCode as
usual, then say **"render online"** — see **RENDER-ONLINE.md** for the one-time setup
(about 10 minutes, needs a free GitHub account).

## If the video goes black after a second or two

This is a known GPU/graphics-driver issue with the renderer. Fix it yourself in the terminal:

1. Inside `blocky-studio/`, re-render with a single GPU context:
   `npx remotion render src/index.ts Final out/<name>.mp4 --props=projects/<name>/final.json --gl=angle --crf=16 --concurrency=1 --timeout=180000`
2. Still black? Use software rendering instead (slower but always produces picture):
   same command with `--gl=swiftshader`.
3. Or just tell the agent: "the video has black frames, re-render it" — AGENTS.md now contains a
   mandatory recovery procedure, so it will do the above automatically and verify a frame from the
   second half is not black before calling it done.
4. Also make sure the first-run browser download finished (`npx remotion browser ensure`) and that
   leftover chrome-headless-shell processes from an earlier interrupted render are closed.

## If something breaks

Ask the agent to check `AGENTS.md` section "First-time setup", or the skill's
`references/troubleshooting.md` — it covers the common cases (esbuild scripts, blank frames, slow
renders, missing Python packages). Always keep renders in the foreground.
