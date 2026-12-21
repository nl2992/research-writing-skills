#!/bin/sh
# Build every example into ./out and verify fonts. Usage: sh run_all.sh
here="$(cd "$(dirname "$0")" && pwd)"; root="$here/.."
out="${1:-$here/out}"; mkdir -p "$out"; export FIG_OUT="$out"
for f in "$here"/ex_*.py; do python3 "$f" || exit 1; done
for h in "$root"/templates/diagram_*.html "$root"/templates/diagram.html; do
  sh "$root/scripts/html2pdf.sh" "$h" "$out/$(basename "${h%.html}").pdf" >/dev/null || exit 1
done
fail=0
for p in "$out"/*.pdf; do sh "$root/scripts/check_pdf.sh" "$p" | tail -1 | sed "s|^|$(basename "$p"): |"; sh "$root/scripts/check_pdf.sh" "$p" >/dev/null || fail=1; done
exit $fail
