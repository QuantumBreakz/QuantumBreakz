"""Replace the block between the LATEST-ARTICLES markers in README.md with the newest posts from aliahmed.si's RSS feed."""
import re
import urllib.request
import xml.etree.ElementTree as ET

FEED = "https://aliahmed.si/blog/rss.xml"
COUNT = 6

req = urllib.request.Request(FEED, headers={"User-Agent": "QuantumBreakz-profile-readme/1.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    items = ET.fromstring(r.read()).findall("./channel/item")[:COUNT]
if not items:
    raise SystemExit("feed has no items; leaving README unchanged")
lines = [f"- [{i.findtext('title').strip()}]({i.findtext('link').strip()})" for i in items]
lines.append("- More: [all articles](https://aliahmed.si/blog/)")

readme = open("README.md", encoding="utf-8").read()
pattern = r"(<!-- LATEST-ARTICLES:START -->\n).*?(<!-- LATEST-ARTICLES:END -->)"
assert re.search(pattern, readme, re.S), "markers missing"
new = re.sub(pattern, lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), readme, flags=re.S)
open("README.md", "w", encoding="utf-8").write(new)
