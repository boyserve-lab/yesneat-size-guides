#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 setup-*.html 追加到 README 指南清单末尾（幂等）。"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "README.md")
s = open(p, encoding="utf-8").read()
lines = s.split("\n")
add = []
for f in sorted(x for x in os.listdir(HERE) if x.startswith("setup-") and x.endswith(".html")):
    if "(%s)" % f in s:
        continue
    h = open(os.path.join(HERE, f), encoding="utf-8").read()
    t = re.search(r"<h1>(.*?)</h1>", h, re.S).group(1).strip()
    add.append("- [%s](%s)" % (t, f))
if not add:
    print("nothing to add")
else:
    last = max(i for i, l in enumerate(lines) if l.startswith("- ["))
    lines[last + 1:last + 1] = add
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("README +%d lines" % len(add))
