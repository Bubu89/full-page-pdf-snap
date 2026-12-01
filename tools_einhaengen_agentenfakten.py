#!/usr/bin/env python3
"""Insert the note nine-mistakes-our-tests-caught into notes/index.html and the homepage (all nine
language blocks), feed.xml, sitemap.xml, llms.txt and llms-full.txt. Idempotent: does nothing if present."""
import html, re
from pathlib import Path
import texte_artikel_agentenfakten as t

D = Path(__file__).resolve().parent / "docs"
LANGS = ["en", "de", "es", "fr", "it", "ja", "pt-BR", "ru", "zh-CN"]
DATUM = {"en": "1 December 2026", "de": "1. Dezember 2026", "es": "1 de diciembre de 2026", "fr": "1 décembre 2026",
         "it": "1 dicembre 2026", "ja": "2026年12月1日", "pt-BR": "1 de dezembro de 2026", "ru": "1 декабря 2026 г.",
         "zh-CN": "2026年12月1日"}
SLUG = t.SLUG


def item(lang, href, h):
    L = t.T[lang]
    figs = "".join(f"<span><b>{html.escape(n)}</b> {html.escape(l)}</span>" for n, l in L["figures"])
    return (f'<div class="item">\n  <p class="date">{DATUM[lang]}</p>\n'
            f'  <{h}><a href="{href}">{html.escape(L["short"])}</a></{h}>\n'
            f'  <p>{html.escape(L["desc"])}</p>\n  <div class="figures">{figs}</div>\n</div>\n')


def in_bloecke(pfad, href, h):
    s = pfad.read_text(encoding="utf-8")
    if f"{SLUG}/" in s:
        print("schon drin:", pfad); return
    for lang in LANGS:
        m = re.search(rf'<div data-lang="{re.escape(lang)}"[^>]*>', s)
        i = s.index('<div class="item">', m.end())
        ws = s[s.rfind("\n", 0, i) + 1:i]
        s = s[:i] + item(lang, href, h).replace("\n", "\n" + ws).rstrip(" ") + ws + s[i:]
    pfad.write_text(s, encoding="utf-8"); print("eingefuegt:", pfad)


in_bloecke(D / "notes/index.html", f"{SLUG}/", "h2")
in_bloecke(D / "index.html", f"notes/{SLUG}/", "h3")

url = f"https://provinglab.dev/notes/{SLUG}/"
en = t.T["en"]
f = D / "feed.xml"; s = f.read_text(encoding="utf-8")
if url not in s:
    e = (f"  <entry>\n    <title>{html.escape(en['short'])}</title>\n    <id>{url}</id>\n"
         f'    <link rel="alternate" type="text/html" href="{url}"/>\n'
         f"    <published>{t.DATUM}T00:00:00Z</published>\n    <updated>{t.DATUM}T00:00:00Z</updated>\n"
         f'    <summary type="text">{html.escape(en["desc"])}</summary>\n  </entry>\n')
    i = s.index("  <entry>")
    s = s[:i] + e + s[i:]
    s = re.sub(r"(<feed[^>]*>.*?<updated>)[^<]*(</updated>)", rf"\g<1>{t.DATUM}T00:00:00Z\2", s, count=1, flags=re.S)
    f.write_text(s, encoding="utf-8"); print("feed")

f = D / "sitemap.xml"; s = f.read_text(encoding="utf-8")
if url not in s:
    e = f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{t.DATUM}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n"
    s = s.replace("</urlset>", e + "</urlset>")
    s = re.sub(r"(<loc>https://provinglab.dev/notes/</loc>\s*<lastmod>)[^<]*", rf"\g<1>{t.DATUM}", s)
    s = re.sub(r"(<loc>https://provinglab.dev/</loc>\s*<lastmod>)[^<]*", rf"\g<1>{t.DATUM}", s)
    f.write_text(s, encoding="utf-8"); print("sitemap")

zeile = f"- [{en['short']}]({url}): {en['desc']}\n"
for name in ("llms.txt", "llms-full.txt"):
    f = D / name; s = f.read_text(encoding="utf-8")
    if url in s:
        continue
    i = s.index("## Notes"); j = s.index("\n\n", i) + 2
    s = s[:j] + zeile + s[j:]
    f.write_text(s, encoding="utf-8"); print(name)
