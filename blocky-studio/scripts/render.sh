#!/usr/bin/env bash
# The one way this project renders: --gl=angle is added HERE, so a workflow or command edit can no longer
# drop it. (On the CI runners a render without --gl=angle dies on frame 1 with
# "THREE.WebGLRenderer: A WebGL context could not be created ... GL_VENDOR = Disabled".)
# Usage:
#   bash scripts/render.sh Final out/name-door.mp4 --props=projects/name-door/final.json --crf=16 --concurrency=2 --timeout=180000
#   bash scripts/render.sh Final out/name-door_board --props=projects/name-door/storyboard.json --sequence --image-format=jpeg --concurrency=1 --timeout=180000

set -euo pipefail
COMP="${1:-}"; OUT="${2:-}"
if [ -z "$COMP" ] || [ -z "$OUT" ]; then
  echo "usage: bash scripts/render.sh <composition> <out.mp4|out/dir> [remotion flags...]" >&2
  exit 1
fi
shift 2
for a in "$@"; do
  case "$a" in
    --gl*) echo "render.sh adds --gl=swangle for CI (headless) or --gl=angle locally; do not pass --gl manually (another value breaks the CI render)" >&2; exit 1 ;;
  esac
done
# Use --gl=swangle on CI (headless) where GL_VENDOR=Disabled occurs; local runs use --gl=angle
if [ -n "${CI:-}" ] && [ "$CI" = "true" ]; then
  exec npx remotion render src/index.ts "$COMP" "$OUT" --gl=swangle "$@"
else
  exec npx remotion render src/index.ts "$COMP" "$OUT" --gl=angle "$@"
fi
