#!/usr/bin/env python3
"""Flag candidate problems in prose. Usage: check_prose.py FILE|- [--mode paper|casual]"""
import re, sys

STOCK = ["delve", "underscore", "showcase", "leverage", "harness", "foster", "pivotal",
         "tapestry", "realm", "multifaceted", "seamless", "notably", "moreover",
         "furthermore", "novel", "groundbreaking", "game-changing", "testament",
         "it is worth noting", "it's worth noting", "plays a vital role", "a wide range of",
         "in today's", "in recent years", "innovative", "pioneering", "revolutionary",
         "transformative", "superior", "surpass", "remarkable", "unprecedented", "breakthrough",
         "pave the way", "is capable of", "at its essence", "encompass", "profound challenge",
         "stems from", "great potential", "exhibit superior"]
CONTR = re.compile(r"\b\w+(n't|'re|'ve|'ll|'d|'m)\b|\b(it|that|there|here|what|he|she|let)'s\b", re.I)
NOTBUT = re.compile(r"\b(not (just|only|merely)?\s*[^.;]{1,60}?,?\s*but\b|is not [^.;]{1,50}\bit is\b|rather than)", re.I)
QUOTEPUNCT = re.compile(r'[,.]["\u201d]')
DISCLAIM = re.compile(
    r"\b(we|this (paper|work|study|article)|our (work|method|approach|results|study))\s+"
    r"((do(es)?\s+not|don't|doesn't|never|make no|cannot|can't)\s+(claim|attempt|aim|intend|seek|argue|purport|suggest|assert|mean|imply|contend)"
    r"|(only|merely|simply|just|solely)\s+(claim|argue|show|aim|attempt|seek|assert|contend|suggest))"
    r"|\b(no claim is made|is not intended to|are not intended to|without claiming|we make no claim|not to claim|this should not be (taken|read|interpreted))",
    re.I)
BOLDLABEL = re.compile(r"^\s*[-*]\s+\*\*[^*]+\*\*")

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    mode = "paper"
    if "--mode" in sys.argv:
        mode = sys.argv[sys.argv.index("--mode") + 1]
        args = [a for a in args if a != mode]
    if not args:
        sys.exit(__doc__)
    text = sys.stdin.read() if args[0] == "-" else open(args[0], encoding="utf-8").read()
    hits = 0
    def rep(i, kind, s):
        nonlocal hits
        hits += 1
        print(f"line {i}: {kind}: {s.strip()[:110]}")
    paras = re.split(r"\n\s*\n", text)
    for i, line in enumerate(text.splitlines(), 1):
        if "\u2014" in line or "\u2013 " in line or " \u2013" in line:
            rep(i, "EM/EN-DASH", line)
        if re.search(r"(?<!-)--(?!-)|---", line) and not line.lstrip().startswith(("%", "#", "|", "-")):
            rep(i, "DOUBLE-DASH", line)
        if mode == "paper" and CONTR.search(line):
            rep(i, "CONTRACTION", line)
        low = line.lower()
        for w in STOCK:
            if w in low:
                rep(i, f"STOCK '{w}'", line)
        if NOTBUT.search(line):
            rep(i, "NOT-X-BUT-Y", line)
        if DISCLAIM.search(line):
            rep(i, "DISCLAIMER FRAMING (state the claim and its scope positively)", line)
        if mode == "paper" and QUOTEPUNCT.search(line):
            rep(i, "QUOTE-PUNCT (logical style: punctuation outside quotes unless quoted)", line)
        if BOLDLABEL.match(line):
            rep(i, "BOLD-LABEL", line)
    for p in paras:
        n = len(p.split())
        if n > 220:
            hits += 1
            print(f"paragraph of {n} words (guide: one point per paragraph): {p.strip()[:70]}...")
    print(f"\n{hits} candidate(s). Judge each; this is a flagger, not a verdict.")
    sys.exit(1 if hits else 0)

main()
