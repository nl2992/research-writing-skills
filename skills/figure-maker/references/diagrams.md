# Diagrams

Source rules: Princeton figure guide (CC BY 4.0).

## Content
- Express the core idea in one simple figure. A multi-step pipeline can show key steps only; the full pipeline goes in a later figure or the appendix.
- Side-by-side old versus new, with concrete numbers or examples, makes the difference obvious.
- A few lines of code or pseudo-code can explain an algorithm better than boxes.
- Avoid every step boxed, a legend, arrows crossing rows, and tiny serif text.

## Style
- Text, borders and arrows pure black. Gray is allowed for secondary elements but never the darkest color.
- Arial/Helvetica. No bold (a few words at most). Sentence case, no ALL-CAPS.
- Thin black borders on boxes. Optionally dark fill with white text.
- Arrows: thin, black, sharp, no shadow. Length roughly fills the gap between boxes; avoid far-apart boxes with a tiny arrow.
- Text fills its box: at least top/bottom or left/right sits close to the edges.
- Replace divider lines with colored background blocks or white gaps.
- Large boxes close on all four sides even when split across pages.
- Not too sparse, not crowded.

## How to build
1. Ask for 3 to 4 layout options in one HTML page (`templates/layouts.html` is the pattern), pick one, then refine. Faster than tweaking one design.
2. Write the chosen one with HTML/CSS in `templates/diagram.html`. Keep the source next to the PDF.
3. Export with `scripts/html2pdf.sh in.html out.pdf`. Chrome print-to-PDF keeps it vector. HTML to PNG to PDF is blurry on zoom.
4. Run `scripts/check_pdf.sh out.pdf`. If `pdffonts` lists no fonts, the text was rasterized: redo it.
5. Heavy manual layouts: PowerPoint or Keynote (not Google Slides), or Draw.io.

## Typical AI look to avoid
Bold gray text, ALL-CAPS labels, drop shadows, gray curved arrows, gray divider lines, gradient fills, emoji icons, rounded pill boxes everywhere.
