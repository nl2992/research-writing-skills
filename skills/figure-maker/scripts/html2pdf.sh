#!/bin/sh
# Usage: html2pdf.sh in.html out.pdf   Chrome headless print-to-PDF (vector), then crop.
set -e
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -x "$CHROME" ] || { echo "Chrome not found; set CHROME=/path/to/chrome"; exit 2; }
in="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; out="$2"
tmp="${out%.pdf}.raw.pdf"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="$tmp" "file://$in" >/dev/null 2>&1
command -v pdfcrop >/dev/null && pdfcrop "$tmp" "$out" >/dev/null && rm -f "$tmp" || mv "$tmp" "$out"
echo "$out"
