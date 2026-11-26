#!/usr/bin/env python3
"""Measure pixel width of dialogue lines with the game's real font table.
Usage: textwidth.py [--limit N] files...   (prints lines wider than limit)"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
cm = {}
for line in (ROOT / "charmap.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"^'(.+)'\s*=\s*([0-9A-Fa-f]{2})\s*$", line)
    if m and m.group(1) not in cm: cm[m.group(1).replace("\\'", "'")] = int(m.group(2), 16)
src = (ROOT / "src/text.c").read_text()
body = re.search(r"sFontNormalLatinGlyphWidths\[\]\s*=\s*\{(.*?)\};", src, re.S).group(1)
W = [int(x, 0) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+", body)]
def width(s):
    s = s.replace("{PLAYER}", "WWWWWWW").replace("{RIVAL}", "WWWWWWW")
    s = re.sub(r"\{STR_VAR_\d\}", "WWWWWWWWWW", s)
    s = re.sub(r"\{[^}]*\}", "", s).rstrip("$")
    w = 0
    for ch in s:
        w += W[cm[ch]] if ch in cm and cm[ch] < len(W) else 6
    return w
def lines_of(text):
    """Yield (display line) from .string literals, splitting on \\n \\l \\p."""
    buf = ""
    for m in re.finditer(r'\.string\s+"((?:[^"\\]|\\.)*)"', text):
        parts = re.split(r'(\\[nlp])', m.group(1))
        for p in parts:
            if p in ("\\n", "\\l", "\\p"): yield buf; buf = ""
            else: buf += p
        if m.group(1).endswith("$"): yield buf; buf = ""
if __name__ == "__main__":
    args = sys.argv[1:]; limit = 208
    if args and args[0] == "--limit": limit = int(args[1]); args = args[2:]
    if args and args[0] == "--max":
        ws = sorted((width(l), l) for f in args[1:] for l in lines_of(pathlib.Path(f).read_text(encoding="utf-8")))
        for w, l in ws[-8:]: print(w, l)
        sys.exit()
    bad = 0
    for f in args:
        for l in lines_of(pathlib.Path(f).read_text(encoding="utf-8")):
            if width(l) > limit: print(f"{f}: {width(l)}px: {l}"); bad += 1
    sys.exit(1 if bad else 0)
