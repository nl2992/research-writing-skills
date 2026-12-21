#!/usr/bin/env python3
"""Lint a manuscript project. Usage: ms_lint.py PROJECT_DIR   Exit 1 if problems found."""
import glob, os, re, subprocess, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
tex_files = glob.glob(os.path.join(root, "main.tex")) + glob.glob(os.path.join(root, "sections", "*.tex")) + glob.glob(os.path.join(root, "exps", "*.tex")) + glob.glob(os.path.join(root, "algs", "*.tex"))
text = {f: open(f, encoding="utf-8").read() for f in tex_files}
problems = []
def bad(f, msg): problems.append(f"{os.path.relpath(f, root)}: {msg}")

def strip(t): return re.sub(r"(?<!\\)%.*", "", t)
allsrc = "\n".join(strip(t) for t in text.values())

labels = set(re.findall(r"\\label\{([^}]+)\}", allsrc))
refs = re.findall(r"\\(?:auto|c|C|eq)?ref\{([^}]+)\}", allsrc)
for r in sorted(set(refs) - labels): problems.append(f"undefined \\ref{{{r}}}")
for l in sorted(labels):
    if not re.fullmatch(r"(fig|tab|sec|eq|alg|app|thm|lem):[a-z0-9_]+", l):
        problems.append(f"label {l!r} should be prefix:lower_snake_case")
fig_labels = {l for l in labels if l.startswith(("fig:", "tab:"))}
for l in sorted(fig_labels - set(refs)): problems.append(f"{l} is never referenced in the text")

bibkeys = set()
for b in glob.glob(os.path.join(root, "*.bib")):
    bibkeys |= set(re.findall(r"@\w+\{([^,\s]+),", open(b, encoding="utf-8").read()))
cites = set()
for m in re.findall(r"\\cite[a-z]*\{([^}]+)\}", allsrc):
    cites |= {k.strip() for k in m.split(",")}
for k in sorted(cites - bibkeys): problems.append(f"cited key {k!r} not in .bib")
for k in sorted(bibkeys - cites): problems.append(f"bib entry {k!r} is never cited (warning)")

for f, t in text.items():
    body = strip(t)
    if re.search(r"(?<!~)\\(?:cite[a-z]*|ref|Cref|cref|autoref)\{", body) and re.search(r"\w \\(?:cite|ref)\{", body):
        bad(f, "space instead of ~ before \\cite or \\ref")
    if "\u2014" in body: bad(f, "em-dash")
    if re.search(r"(?<!-)---(?!-)", body.replace("\\textemdash", "")): bad(f, "--- (em-dash in LaTeX)")
    for pat in (r"\\todo", r"TODO", r"XXX", r"\[(?:cite|citation|ref|TBD|X+|\?\?)\]", r"\\textbf\{\?\?\}", r"placeholder", r"Lorem ipsum"):
        if re.search(pat, body, re.I): bad(f, f"placeholder-like text matches {pat}")
    if re.search(r"\b\d+\.\d+\s*\\?%", body) and "numbers" not in f:
        bad(f, "hard-coded percentage; use \\num{key} from results/numbers.json (warning)")

for fig in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", allsrc):
    cands = [os.path.join(root, fig), os.path.join(root, fig + ".pdf"), os.path.join(root, "figs", fig), os.path.join(root, "figs", fig + ".pdf")]
    if not any(os.path.exists(c) for c in cands): problems.append(f"missing figure file {fig}")

cp = os.path.expanduser("~/.claude/skills/academic-writer/scripts/check_prose.py")
if os.path.exists(cp):
    for f in text:
        if "/sections/" in f:
            t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", strip(text[f]))
            if len(t.split()) > 20:
                r = subprocess.run([sys.executable, cp, "-"], input=t, capture_output=True, text=True)
                for ln in r.stdout.splitlines():
                    if ln.startswith("line") or ln.startswith("paragraph"):
                        problems.append(f"{os.path.relpath(f, root)}: prose {ln}")

for p in problems: print(p)
errors = [p for p in problems if "(warning)" not in p]
print(f"\n{len(errors)} problem(s), {len(problems) - len(errors)} warning(s)")
sys.exit(1 if errors else 0)
