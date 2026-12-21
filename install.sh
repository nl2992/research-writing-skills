#!/bin/sh
# Symlink the skills into ~/.claude/skills. Refuses to replace existing real directories.
here="$(cd "$(dirname "$0")" && pwd)"; dst="$HOME/.claude/skills"; mkdir -p "$dst"
for s in academic-writer figure-maker manuscript-builder; do
  t="$dst/$s"
  if [ -L "$t" ]; then rm "$t"; elif [ -e "$t" ]; then echo "skip $s: $t exists and is not a symlink"; continue; fi
  ln -s "$here/skills/$s" "$t" && echo "linked $s"
done
