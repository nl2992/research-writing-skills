#!/bin/sh
# Usage: check_pdf.sh FILE.pdf   Fails if no fonts, any Type 3, or any non-embedded font.
f="$1"; [ -f "$f" ] || { echo "usage: check_pdf.sh FILE.pdf"; exit 2; }
out=$(pdffonts "$f" 2>&1) || { echo "$out"; exit 2; }
echo "$out"
n=$(echo "$out" | tail -n +3 | grep -c .)
[ "$n" -eq 0 ] && { echo "FAIL: no fonts listed (text may be rasterized or outlined)"; exit 1; }
echo "$out" | tail -n +3 | grep -q "Type 3" && { echo "FAIL: Type 3 font present"; exit 1; }
echo "$out" | tail -n +3 | awk '{ if ($(NF-4) != "yes") bad=1 } END { exit bad }' || { echo "FAIL: non-embedded font"; exit 1; }
echo "OK: $n font(s), all embedded, no Type 3"
