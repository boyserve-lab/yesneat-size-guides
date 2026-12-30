#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把仓库里尚未出现在首页清单的指南页补进首页（幂等），并移除旧 JSON-LD 块交给 inject_jsonld.py 重建。"""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://boyserve-lab.github.io/yesneat-size-guides/"
idx = os.path.join(HERE, "index.html")
s = open(idx, encoding="utf-8").read()

if "<!-- yn-ldjson -->" in s:
    i = s.index("<!-- yn-ldjson -->")
    j = s.index("</head>", i)
    s = s[:i] + s[j:]

pos = s.index("</ul>", s.index("<h2>Longer guides on this site</h2>"))
add = []
for f in sorted(x for x in os.listdir(HERE) if x.endswith(".html") and x != "index.html"):
    if BASE + f in s:
        continue
    h = open(os.path.join(HERE, f), encoding="utf-8").read()
    title = re.search(r"<h1>(.*?)</h1>", h, re.S).group(1).strip()
    lede = re.search(r'<p class="lede">(.*?)</p>', h, re.S).group(1).strip()
    label = re.sub(r"^the ", "", title.split(":")[0].strip().lower())
    add.append('<li><a href="%s%s">%s</a> &mdash; %s</li>' % (BASE, f, html.escape(label), html.escape(lede)))
if add:
    s = s[:pos] + "\n".join(add) + "\n" + s[pos:]
    open(idx, "w", encoding="utf-8", newline="\n").write(s)
print("added %d list items" % len(add))
