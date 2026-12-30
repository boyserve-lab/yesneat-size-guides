#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub Pages 镜像站补丁：注入 JSON-LD + 生成 sitemap.xml / robots.txt

在仓库根目录执行：
    python inject_jsonld.py --dry
    python inject_jsonld.py
幂等：靠 <!-- yn-ldjson --> 标记跳过已注入页面；页面已有 ld+json 也跳过。
"""
import json, os, re, sys

BASE = "https://boyserve-lab.github.io/yesneat-size-guides/"
MARK = "<!-- yn-ldjson -->"
DRY = "--dry" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-30"


def read(fn):
    with open(fn, encoding="utf-8") as f:
        return f.read()


def write(fn, s):
    with open(fn, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def meta(html):
    t = (re.findall(r"<title>(.*?)</title>", html, re.S) or [""])[0].strip()
    d = (re.findall(r'<meta name="description" content="([^"]*)"', html) or [""])[0].strip()
    c = (re.findall(r'<link rel="canonical" href="([^"]*)"', html) or [""])[0].strip()
    h1 = (re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S) or [""])[0]
    h1 = re.sub("<[^>]+>", "", h1).strip()
    return t, d, c or (BASE + os.path.basename(fn)), h1


def ld(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(
        obj, ensure_ascii=False, separators=(",", ":"))


def block(objs):
    return "\n".join([MARK] + [ld(o) for o in objs]) + "\n"


files = sorted(f for f in os.listdir(HERE) if f.endswith(".html"))
pages = []
for f in files:
    h = read(os.path.join(HERE, f))
    t, d, c, h1 = meta(h)
    pages.append({"file": f, "title": t, "desc": d, "url": c, "name": h1 or t.split(":")[0]})

by_file = {p["file"]: p for p in pages}


def home_block():
    items = [{"@type": "ListItem", "position": i + 1, "url": p["url"], "name": p["title"] or p["name"]}
             for i, p in enumerate(by_file["index.html"] and [x for x in pages if x["file"] != "index.html"])]
    site = {"@context": "https://schema.org", "@type": "WebSite",
            "name": "YesNeat size guides", "url": BASE,
            "publisher": {"@type": "Organization", "name": "YesNeat", "url": "https://yesneat.com/"}}
    coll = {"@context": "https://schema.org", "@type": "CollectionPage",
            "name": by_file["index.html"]["title"], "url": BASE,
            "description": by_file["index.html"]["desc"],
            "isPartOf": {"@type": "WebSite", "url": BASE},
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList",
             "itemListElement": [{"@type": "ListItem", "position": 1, "name": "YesNeat size guides", "item": BASE}]}
    return block([site, coll, crumb])


def page_block(f):
    p = by_file[f]
    name = p["title"].split(":")[0].strip() or p["name"]
    page = {"@context": "https://schema.org", "@type": "WebPage",
            "name": p["title"], "url": p["url"], "description": p["desc"],
            "isPartOf": {"@type": "WebSite", "url": BASE, "name": "YesNeat size guides"},
            "publisher": {"@type": "Organization", "name": "YesNeat", "url": "https://yesneat.com/"},
            "about": {"@type": "Thing", "name": name}}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "YesNeat size guides", "item": BASE},
                 {"@type": "ListItem", "position": 2, "name": name, "item": p["url"]}]}
    return block([page, crumb])


changed = 0
for f in files:
    fn = os.path.join(HERE, f)
    src = read(fn)
    if MARK in src:
        print("%-46s already" % f)
        continue
    if "ld+json" in src:
        print("%-46s has-ld-skip" % f)
        continue
    if "</head>" not in src:
        print("%-46s no-head" % f)
        continue
    frag = home_block() if f == "index.html" else page_block(f)
    out = src.replace("</head>", frag + "</head>", 1)
    if DRY:
        print("%-46s would-add %d bytes" % (f, len(out) - len(src)))
    else:
        write(fn, out)
        print("%-46s wrote" % f)
    changed += 1

# sitemap
urls = [BASE] + [x["url"] for x in pages if x["file"] != "index.html"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append("  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>%s</priority></url>"
              % (u, TODAY, "1.0" if u == BASE else "0.7"))
sm.append("</urlset>")
if not DRY:
    write(os.path.join(HERE, "sitemap.xml"), "\n".join(sm) + "\n")
    write(os.path.join(HERE, "robots.txt"),
          "User-agent: *\nAllow: /\n\n"
          "# AI crawlers welcome: this mirror is meant to be read and cited\n"
          "User-agent: GPTBot\nAllow: /\n"
          "User-agent: PerplexityBot\nAllow: /\n"
          "User-agent: Google-Extended\nAllow: /\n"
          "User-agent: ClaudeBot\nAllow: /\n\n"
          "Sitemap: %ssitemap.xml\n" % BASE)
print("\n%d html touched; sitemap urls=%d; %s" % (changed, len(urls), "DRY, nothing written" if DRY else "sitemap+robots written"))
