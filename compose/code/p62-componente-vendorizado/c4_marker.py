#!/usr/bin/env python3
"""C4 — MARKER-AS-DATA detector, narrowed by INSPECTION, not relaxed (61-L9 + automotive 6/6).

A markdown row is a defect only when it would compile into an entity whose every field is a
generic label. Two exemptions, both established by re-inspecting real rows first:
  1. HEADER  — the row is immediately followed by a |---| separator. The compiler reads it as a
               table header, never as data.
  2. KEY-VALUE ROW LABEL — at least one cell carries a real VALUE (link, number, prose) beside the
               label. `| Repo | [owner/name](url) |` is a datum, not a placeholder.
A placeholder row with no separator beneath it and no value in any cell still FAILS.
"""
import re, sys, io
LABELS = {"nombre","name","repo","licencia","license","descripcion","descripción",
          "description","tbd","xxx","ejemplo","example","stars","★","versión","version"}
SEP = re.compile(r'^\|[\s:|-]*-[\s:|-]*\|?\s*$')
bad = []
for path in sys.argv[1:]:
    lines = io.open(path, encoding="utf-8").read().split("\n")
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not all(c.lower().strip("*` ") in LABELS for c in cells if c):
            continue                       # exemption 2: some cell carries a real value
        if i + 1 < len(lines) and SEP.match(lines[i + 1]):
            continue                       # exemption 1: it is a table header
        bad.append("%s:%d  %s" % (path, i + 1, line[:90]))
for b in bad:
    print("     " + b)
sys.exit(1 if bad else 0)
