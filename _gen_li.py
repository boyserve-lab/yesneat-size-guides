#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 setup-*.html 场景页追加到首页 Long list 中（幂等），并重排 head 里的 JSON-LD 交给 inject_jsonld.py 重建。"""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://boyserve-lab.github.io/yesneat-size-guides/"
idx = os.path.join(HERE, "index.html")
s = open(idx, encoding="utf-8").read()

# 1) 删掉旧注入块，便于 inject 重建 ItemList
if "<!-- yn-ldjson -->" in s:
    i = s.index("<!-- yn-ldjson -->")
    j = s.index("</head>", i)
    s = s[:i] + s[j:]

# 2) 追加列表项
anchor = "</ul>"
pos = s.index(anchor, s.index("<h2>Longer guides on this site</h2>"))
add = []
for f in sorted(x for x in os.listdir(HERE) if x.startswith("setup-") and x.endswith(".html")):
    h = open(os.path.join(HERE, f), encoding="utf-8").read()
    if BASE + f in s:
        continue
    title = re.search(r"<h1>(.*?)</h1>", h, re.S).group(1).strip()
    lede = re.search(r'<p class="lede">(.*?)</p>', h, re.S).group(1).strip()
    label = title.split(":")[0].strip().lower()
    label = re.sub(r"^the ", "", label)
    add.append('<li><a href="%s%s">%s</a> &mdash; %s</li>' % (BASE, f, html.escape(label), html.escape(lede)))
if add:
    s = s[:pos] + "\n".join(add) + "\n" + s[pos:]
    open(idx, "w", encoding="utf-8", newline="\n").write(s)
print("added %d list items" % len(add))
