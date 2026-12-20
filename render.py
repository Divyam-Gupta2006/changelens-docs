"""Render the Markdown policy sources into self-contained static HTML."""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"

def inline(s):
    s = escape(s)
    s = re.sub(r'\[([^\]]+)\]\((https://[^\s)]+|/privacy|/terms)\)', r'<a href="\2">\1</a>', s)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)

def markdown(s):
    out, paragraph, items = [], [], []
    def flush():
        if paragraph:
            out.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph.clear()
        if items:
            out.append("<ul>" + "".join("<li>" + inline(i) + "</li>" for i in items) + "</ul>")
            items.clear()
    for line in s.splitlines():
        if line.startswith("# "):
            flush()
            out.append("<h1>" + inline(line[2:]) + "</h1>")
        elif line.startswith("## "):
            flush()
            out.append("<h2>" + inline(line[3:]) + "</h2>")
        elif line.startswith("- "):
            if paragraph:
                flush()
            items.append(line[2:])
        elif not line.strip():
            flush()
        else:
            if items:
                flush()
            paragraph.append(line)
    flush()
    return "\n".join(out)

def page(title, body, current):
    def link(path, label):
        attr = ' aria-current="page"' if current == path else ''
        return f'<a href="{path}"{attr}>{label}</a>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="ChangeLens legal information and policies.">
<title>{escape(title)} | ChangeLens</title>
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="nav"><a class="brand" href="/">ChangeLens</a>
<nav aria-label="Legal pages">{link('/privacy','Privacy Policy')}{link('/terms','Terms of Service')}</nav></div></header>
<main id="main">{body}</main>
<footer><div>ChangeLens <span>·</span> Engineering change intelligence</div></footer>
</body>
</html>
"""

PUBLIC.mkdir(exist_ok=True)
for source, route, title in [
    ("PRIVACY_POLICY.md", "privacy", "Privacy Policy"),
    ("TERMS_OF_SERVICE.md", "terms", "Terms of Service"),
]:
    body = markdown((ROOT / source).read_text(encoding="utf-8"))
    (PUBLIC / (route + ".html")).write_text(page(title, body, "/" + route), encoding="utf-8")

body = """<h1>Legal information</h1><p>Read the policies governing ChangeLens and its handling of engineering information.</p>
<div class="cards"><a class="card" href="/privacy"><h2>Privacy Policy</h2><p>Data collection, permissions, storage and privacy rights.</p><span>Read privacy policy &rarr;</span></a>
<a class="card" href="/terms"><h2>Terms of Service</h2><p>Authorized use, AI limitations and service terms.</p><span>Read terms of service &rarr;</span></a></div>"""
(PUBLIC / "index.html").write_text(page("Legal information", body, "/"), encoding="utf-8")
