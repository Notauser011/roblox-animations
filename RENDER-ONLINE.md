# Render online — for slow or low-RAM computers

Rendering is the heaviest step: it runs the 3D scene in a headless browser, frame by frame.
On a 4 GB RAM laptop a 2-minute video can take an hour or more, and low memory can even cause
black frames (the browser runs out of memory mid-render). This pack now includes a **GitHub
Actions workflow** that renders the video on GitHub's computer instead of yours — for free —
and hands you back the finished MP4.

Your computer only does the light work (writing the script, your voice-over, mixing audio).
The heavy render happens on GitHub's machine: a fast Linux server with several cores and
plenty of RAM.

## How it works

```
You (OpenCode, stages 1-6)          GitHub (the workflow)
--------------------------------    --------------------------------
script -> voice-over -> cast ->     installs dependencies
storyboard -> sound -> mixed        renders the video (--gl=angle)
audio = "render-ready" project  ->  checks a mid-video frame is not black
     commit + push the studio       gives you the MP4 as an "Artifact"
```

## One-time setup (about 10 minutes)

1. **Install Git** — https://git-scm.com (during install on Windows, keep the default options).
2. **Create a free GitHub account** if you don't have one — https://github.com/signup
3. **Create a PRIVATE repository.** On github.com click the `+` (top right) -> New repository ->
   name it e.g. `roblox-animations` -> choose **Private** -> Create.
   **Private matters:** your pack contains the music track and your voice recordings. In a
   public repo they would be published to the whole world.
4. **Push the pack folder** (in a terminal inside `Roblox-Animation-OpenCode-Pack/`):
   ```
   git init
   git add .
   git commit -m "My animation studio"
   git remote add origin https://github.com/<YOUR-USERNAME>/roblox-animations.git
   git branch -M main
   git push -u origin main
   ```
   (GitHub will ask you to log in — follow the browser prompt. Do NOT paste passwords; if it
   asks for a token, create one via github.com -> Settings -> Developer settings -> Tokens.)
5. The workflow file is already in the pack at `.github/workflows/render-online.yml` — GitHub
   finds it automatically.

## Rendering a video online

Do everything as usual in OpenCode (script, voice, characters, storyboard, sound). When the
agent says the project is **render-ready** and normally you would say "render":

1. In OpenCode, tell the agent: **"render online"** — it commits the new project files and
   pushes them (the AGENTS.md superprompt knows this procedure). Or do it yourself:
   ```
   git add .
   git commit -m "Render <name>"
   git push
   ```
2. On github.com open your repo -> **Actions** tab -> **Render video online** -> **Run
   workflow** -> type the project name (e.g. `lost-cat`) -> **Run workflow**.
3. Wait roughly 10-30 minutes. When the run turns green, open it, scroll to **Artifacts**,
   and download `video-<name>` — that is your finished MP4.

## Free limits and options

- Private repositories include **2,000 free render-minutes per month** — roughly 60-100
  story shorts. A counter is visible at github.com -> Settings -> Billing.
- Public repositories get faster machines (4 cores / 16 GB instead of ~2 cores / 8 GB) and
  unlimited minutes — but everything in them, including the music and your recordings, is
  world-visible. Only use a public repo if you replace the commercial music track with
  royalty-free music and accept your voice-overs being public.
- You can also start a run from the terminal with `gh workflow run render-online.yml -f
  project=<name>` if you install the GitHub CLI (https://cli.github.com) — the agent can do
  this for you when you say "render online".

## If something fails

- **Red run**: open it and click the failed step; the log tells you what went wrong. The most
  common cause is pushing before the render-ready files exist (`final.json` missing) — make
  the project render-ready in OpenCode first, push again, re-run.
- **"MID-VIDEO FRAME IS BLACK"**: GitHub's machine has no GPU, and the workflow already uses
  the safe `--gl=angle` path, so this should be rare. If it happens, edit the workflow's
  render command to `--gl=swiftshader --concurrency=1` and re-run (or ask the agent to do it).
- **Run exceeded time**: only likely for very long videos; split the story into two shorts.
