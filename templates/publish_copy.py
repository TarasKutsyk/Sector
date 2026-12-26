"""Make the publish copy of a plan, report or lesson page (the Artifact tool wraps the page itself).

    python <package>/templates/publish_copy.py PAGE.html OUT.html [OLD=NEW ...]

<package> is this repo's Sector package checkout: tools/sector or tools/starmap.

Keeps the page's <title>, every <style> in its head and its <main> (scripts live inside <main>), and inlines the KaTeX stylesheet
with its fonts as data: URIs: the artifact viewer blocks stylesheets from CDNs, and without KaTeX's stylesheet every
formula shows twice (the visible copy and the hidden MathML copy). Each OLD=NEW pair is a plain text replacement, e.g. a
local image path to its published name: ../artifacts/x/fig.png=fig.png.
"""
import base64
import re
import sys
from pathlib import Path

KATEX = Path(__file__).parent / "vendor" / "katex-0.16.9"
LINK = re.compile(r'<link rel="stylesheet" href="https://cdnjs\.cloudflare\.com/ajax/libs/KaTeX/0\.16\.9/katex\.min\.css">')


def inline_katex():
    css = (KATEX / "katex.min.css").read_text(encoding="utf-8")
    def font(m):
        data = base64.b64encode((KATEX / m.group(1)).read_bytes()).decode()
        return f'src:url(data:font/woff2;base64,{data}) format("woff2")'
    css, n = re.subn(r'src:url\((fonts/[\w-]+\.woff2)\) format\("woff2"\)(?:,url\([^)]*\) format\("[\w]+"\))*', font, css)
    assert n == 20 and "fonts/" not in css, (n, "a font reference was not inlined")
    return f"<style>{css}</style>"


page, out, *pairs = sys.argv[1:]
s = Path(page).read_text(encoding="utf-8")
title = re.search(r"<title>.*?</title>", s).group(0)
style = "\n".join(re.findall(r"<style>.*?</style>", s[s.index(title):s.index("<main>")], re.S))   # every style block of the page's own head, after its title
main = s[s.index("<main>"):s.index("</main>") + len("</main>")]
main, n = LINK.subn(lambda m: inline_katex(), main)
assert n == 1, f"expected one KaTeX stylesheet link inside <main>, found {n}"
for pair in pairs:
    old, new = pair.split("=", 1)
    assert old in main, f"not found: {old}"
    main = main.replace(old, new)
Path(out).write_text(f"{title}\n{style}\n{main}", encoding="utf-8")
print(f"{out}: {len(title) + len(style) + len(main):,} chars, KaTeX stylesheet inlined with 20 fonts")
