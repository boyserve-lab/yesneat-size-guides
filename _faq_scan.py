#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描镜像页里的问答小节，输出可生成 FAQPage 的页面与题目数。"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
row = []
for f in sorted(x for x in os.listdir(HERE) if x.endswith(".html") and x != "index.html"):
    s = open(os.path.join(HERE, f), encoding="utf-8").read()
    body = s.split("<body>", 1)[-1]
    # 找 FAQ 型小节
    m = re.search(r"<h2>((?:[^<]*(?:question|FAQ)[^<]*))</h2>", body, re.I)
    if not m:
        row.append((0, f, "-"))
        continue
    tail = body[m.end():]
    # 只统计到下一个 h2 之前
    nxt = re.search(r"<h2>", tail)
    seg = tail[:nxt.start()] if nxt else tail
    qs = re.findall(r"<h3>(.*?)</h3>", seg, re.S)
    row.append((len(qs), f, m.group(1).strip()))
for n, f, sec in sorted(row, reverse=True):
    if n:
        print("%-45s %2d  q  [%s]" % (f, n, sec))
print("---")
print("pages with Q&A:", sum(1 for n, _, _ in row if n))
print("no Q&A:", sum(1 for n, _, _ in row if not n))
