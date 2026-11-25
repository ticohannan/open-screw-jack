#!/usr/bin/env bash
# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Tico Hannan
#
# Copy the SolidWorks hand-off from this repo into a clone of the sw-parts workspace.
# It copies files only: it does not commit or push, and it never touches results/ or reports/.
#
#   bash handoff/solidworks/copy_to_sw_parts.sh <path to sw-parts> [parts|studies] [design ...]
#
#   parts    (default) part and assembly specs, their offline previews, and the assembly requests.
#   studies  analysis-only parts (*_fused, osj_v1_pipe), sim/<study>/study.json and the analysis requests.
#            Copy these only when the kit's request checker accepts "Kind: analysis" (KIT_GAPS.md, G13).
#   design   optional: limit the copy to these designs, by their file prefix: c1 s1 m1f tc ts x1 x2 j1 j1c
#
# A request that already exists in sw-parts with a Status other than "open" is left alone and reported.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/sw-parts"
DST="${1:?usage: copy_to_sw_parts.sh <path to sw-parts> [parts|studies] [design ...]}"
MODE="${2:-parts}"
shift $(( $# > 2 ? 2 : $# ))
ONLY=("$@")
[ -f "$DST/swkit.json" ] || { echo "ERROR: $DST is not a kit workspace (no swkit.json)"; exit 1; }
[ "$MODE" = parts ] || [ "$MODE" = studies ] || { echo "ERROR: mode must be parts or studies"; exit 1; }
DST="$(cd "$DST" && pwd)"

is_study_part() { case "$1" in *_fused|osj_v1_pipe) return 0;; *) return 1;; esac; }
wanted() {            # wanted <name>: true when no design filter was given, or the name belongs to a listed design
  [ ${#ONLY[@]} -eq 0 ] && return 0
  local d; for d in "${ONLY[@]}"; do case "$1" in osj_"$d"_*) return 0;; esac; done; return 1
}
copied=0; skipped=0
put() {               # put <relative path>
  mkdir -p "$DST/$(dirname "$1")"; cp "$SRC/$1" "$DST/$1"; echo "  copied  $1"; copied=$((copied + 1))
}
put_request() {       # put_request <name>
  local f="requests/$1.md"
  if [ -f "$DST/$f" ] && ! head -n 1 "$DST/$f" | grep -qi '^Status: *open'; then
    echo "  SKIPPED $f ($(head -n 1 "$DST/$f") in sw-parts: revise it there, do not overwrite)"; skipped=$((skipped + 1)); return
  fi
  put "$f"
}
echo "from $SRC"; echo "to   $DST   (mode: $MODE${ONLY:+, designs: ${ONLY[*]}})"
for f in "$SRC"/specs/*.json; do
  b="$(basename "$f")"; name="${b%.asm.json}"; name="${name%.json}"; part="${name%_asm}"
  wanted "$name" || continue
  if is_study_part "$name"; then [ "$MODE" = studies ] || continue; else [ "$MODE" = parts ] || continue; fi
  put "specs/$b"
  if [ -d "$SRC/drafts/$name" ]; then
    for g in "$SRC/drafts/$name"/*; do put "drafts/$name/$(basename "$g")"; done
  fi
done
for f in "$SRC"/requests/*.md; do
  name="$(basename "$f" .md)"
  wanted "$name" || continue
  if grep -q '^Kind: analysis' "$f"; then [ "$MODE" = studies ] || continue; else [ "$MODE" = parts ] || continue; fi
  put_request "$name"
done
if [ "$MODE" = studies ]; then
  for d in "$SRC"/sim/*/; do
    name="$(basename "$d")"; wanted "$name" || continue
    put "sim/$name/study.json"
  done
fi
echo "copied $copied files, skipped $skipped."
echo "Nothing was committed. Review with:  git -C \"$DST\" status --short"
