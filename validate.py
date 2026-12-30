import re, json, glob, xml.dom.minidom

bad = 0
for f in sorted(glob.glob("*.html")):
    h = open(f, encoding="utf-8").read()
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    for b in blocks:
        try:
            json.loads(b)
        except Exception as e:
            print("FAIL", f, str(e)[:60])
            bad += 1
    if len(blocks) != (3 if f == "index.html" else 2):
        print("COUNT", f, len(blocks))
print("html files:", len(glob.glob("*.html")), "bad:", bad)

d = xml.dom.minidom.parse("sitemap.xml")
print("sitemap urls:", len(d.getElementsByTagName("url")))
print("robots:", open("robots.txt").read().strip().splitlines()[-1])
idx = open("index.html", encoding="utf-8").read()
items = len(re.findall(r'"@type":"ListItem"', idx))
print("index ListItem count:", items)
