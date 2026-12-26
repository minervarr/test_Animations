#!/usr/bin/env bash
# Developer helper (moved from src_EnglishAnimations/educationEnglish/render.sh).
# Usage: ./render.sh [l|m|h|k] scene_file SceneA [SceneB ...]   (renders scenes in parallel)
# Runs inside the uv project of the sibling src_EnglishAnimations/educationEnglish (override with EA_PROJECT),
# so scene_file is relative to that project (e.g. scenes/fibonacci.py). Output (media/) is git-ignored.
set -euo pipefail
q="${1:?quality l|m|h|k}"; file="${2:?scene file}"; shift 2
proj="${EA_PROJECT:-$(dirname "$(readlink -f "$0")")/../../src_EnglishAnimations/educationEnglish}"
[ -d "$proj" ] && cd "$proj"
printf '%s\n' "$@" | xargs -P "$(nproc)" -I{} uv run manim -q"$q" "$file" {}
