#!/usr/bin/env python3
"""Build feed.xml (RSS 2.0) from the live pages: blog posts + game project cards.

Run from the repo root after adding a blog post or a project:
    python3 tools/make-feed.py

Each item's <guid> is a fixed id based on the page folder, not its URL,
so moving from github.io to jeremye.dev won't make old items look new.
"""
import re, html, datetime, email.utils, pathlib

BASE = "https://dinusty.github.io/jeremye-site/"   # switch to https://jeremye.dev/ once the domain is live
ROOT = pathlib.Path(__file__).resolve().parent.parent

def rfc822(d):
    return email.utils.format_datetime(datetime.datetime(d.year, d.month, d.day, 12, tzinfo=datetime.timezone.utc))

def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

items = []

# Blog posts: blog-news/index.html post cards, "Category · Author · M/D/YY"
blog = (ROOT / "blog-news/index.html").read_text(encoding="utf-8")
for m in re.finditer(r'<a class="post-card" href="([^"]+)/index.html">\s*<img src="([^"]+)"[^>]*>.*?'
                     r'<p class="meta">([^<]*)</p>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', blog, re.S):
    slug, img, meta, title, summary = m.groups()
    mo, dy, yr = re.search(r"(\d+)/(\d+)/(\d+)", meta).groups()
    date = datetime.date(2000 + int(yr), int(mo), int(dy))
    items.append(dict(
        id=f"blog/{slug}", title=text(title), link=f"{BASE}blog-news/{slug}/",
        img=BASE + img.replace("../", ""), summary=text(summary), date=date, cat="Blog"))

# Projects: home page cards (newest first), dated Jan 1 of their year
home = (ROOT / "index.html").read_text(encoding="utf-8")
for m in re.finditer(r'<li class="card"><a href="([^"]+)/index.html"><img src="([^"]+)"[^>]*></a>'
                     r'<h3>.*?>(.*?)</a></h3><p class="year">(\d{4})</p>', home, re.S):
    slug, img, title, year = m.groups()
    page = (ROOT / slug / "index.html").read_text(encoding="utf-8")
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)
    items.append(dict(
        id=f"project/{slug}", title=f"New project: {text(title)}", link=f"{BASE}{slug}/",
        img=BASE + img, summary=html.unescape(desc.group(1)) if desc else "",
        date=datetime.date(int(year), 1, 1), cat="Project"))

items.sort(key=lambda i: i["date"], reverse=True)

def esc(s):
    return html.escape(s, quote=True)

out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
       '<channel>',
       '  <title>Jeremy Estrellado</title>',
       f'  <link>{BASE}</link>',
       f'  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>',
       '  <description>New blog posts and game projects from Jeremy Estrellado, Associate Art Director.</description>',
       '  <language>en-us</language>',
       f'  <lastBuildDate>{rfc822(datetime.date.today())}</lastBuildDate>']
for i in items:
    body = f'<p><a href="{esc(i["link"])}"><img src="{esc(i["img"])}" alt="" style="max-width:100%"></a></p><p>{esc(i["summary"])}</p><p><a href="{esc(i["link"])}">Read more</a></p>'
    out += ['  <item>',
            f'    <title>{esc(i["title"])}</title>',
            f'    <link>{esc(i["link"])}</link>',
            f'    <guid isPermaLink="false">jeremye-{i["id"]}</guid>',
            f'    <pubDate>{rfc822(i["date"])}</pubDate>',
            f'    <category>{i["cat"]}</category>',
            f'    <description><![CDATA[{body}]]></description>',
            '  </item>']
out += ['</channel>', '</rss>', '']
(ROOT / "feed.xml").write_text("\n".join(out), encoding="utf-8")
print(f"feed.xml: {len(items)} items")
