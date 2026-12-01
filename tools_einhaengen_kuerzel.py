#!/usr/bin/env python3
"""List the how-to save-a-hit-list-page-by-page and the measurement chromium-alt-shift-shortcuts in the how-to and
measurements indexes, on the home page (all nine language blocks), in feed.xml, sitemap.xml, llms.txt and
llms-full.txt. Idempotent."""
import html, re
from pathlib import Path
import texte_artikel_kuerzel as t

D = Path(__file__).resolve().parent / "docs"
LANGS = ["en", "de", "es", "fr", "it", "ja", "pt-BR", "ru", "zh-CN"]
DATUM = {"en": "1 December 2026", "de": "1. Dezember 2026", "es": "1 de diciembre de 2026", "fr": "1 décembre 2026",
         "it": "1 dicembre 2026", "ja": "2026年12月1日", "pt-BR": "1 de dezembro de 2026", "ru": "1 декабря 2026 г.", "zh-CN": "2026年12月1日"}


def item(T, lang, href, h):
    L = T[lang]
    figs = "".join(f"<span><b>{html.escape(n)}</b> {html.escape(l)}</span>" for n, l in L.get("figures", []))
    return (f'<div class="item">\n  <p class="date">{DATUM[lang]}</p>\n'
            f'  <{h}><a href="{href}">{html.escape(L["short"])}</a></{h}>\n'
            f'  <p>{html.escape(L["desc"])}</p>\n  <div class="figures">{figs}</div>\n</div>\n')


def einfuegen(pfad, T, href, h, key, vor=None):
    """Insert before the first item (or the first item whose href starts with `vor`) of each language block."""
    s = pfad.read_text(encoding="utf-8")
    if key in s:
        print("schon drin:", pfad.name, key); return
    for lang in reversed(LANGS):
        m = re.search(rf'<div data-lang="{re.escape(lang)}"[^>]*>', s)
        ende = s.find('<div data-lang="', m.end())
        ende = len(s) if ende < 0 else ende
        if vor:
            mm = re.search(rf'<div class="item">\s*(?:<p class="date">[^<]*</p>\s*)?<h[23]><a href="{re.escape(vor)}', s[m.end():ende])
            assert mm, (pfad, lang, vor)
            i = m.end() + mm.start()
        else:
            i = s.index('<div class="item">', m.end())
        ws = s[s.rfind("\n", 0, i) + 1:i]
        s = s[:i] + item(T, lang, href, h).replace("\n", "\n" + ws).rstrip(" ") + ws + s[i:]
    pfad.write_text(s, encoding="utf-8"); print("eingefuegt:", pfad.name, key)


HT, MS = t.HOWTO, t.MESS
einfuegen(D / "how-to/index.html", HT, f"{t.HOWTO_SLUG}/", "h2", t.HOWTO_SLUG)
einfuegen(D / "measurements/index.html", MS, f"{t.MESS_SLUG}/", "h2", t.MESS_SLUG)
einfuegen(D / "index.html", HT, f"how-to/{t.HOWTO_SLUG}/", "h3", t.HOWTO_SLUG)
einfuegen(D / "index.html", MS, f"measurements/{t.MESS_SLUG}/", "h3", t.MESS_SLUG, vor="measurements/")

en_h, en_m = HT["en"], MS["en"]
f = D / "feed.xml"; s = f.read_text(encoding="utf-8")
for slug, sec, L in ((t.HOWTO_SLUG, "how-to", en_h), (t.MESS_SLUG, "measurements", en_m)):
    url = f"https://provinglab.dev/{sec}/{slug}/"
    if url in s: continue
    e = (f"  <entry>\n    <title>{html.escape(L['short'])}</title>\n    <id>{url}</id>\n"
         f'    <link rel="alternate" type="text/html" href="{url}"/>\n'
         f"    <published>{t.DATUM}T00:00:00Z</published>\n    <updated>{t.DATUM}T00:00:00Z</updated>\n"
         f'    <summary type="text">{html.escape(L["desc"])}</summary>\n  </entry>\n')
    i = s.index("  <entry>"); s = s[:i] + e + s[i:]
f.write_text(s, encoding="utf-8")

f = D / "sitemap.xml"; s = f.read_text(encoding="utf-8")
for slug, sec in ((t.HOWTO_SLUG, "how-to"), (t.MESS_SLUG, "measurements")):
    url = f"https://provinglab.dev/{sec}/{slug}/"
    if url in s: continue
    e = f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{t.DATUM}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n"
    s = s.replace("</urlset>", e + "</urlset>")
for u in ("how-to/", "measurements/", ""):
    s = re.sub(rf"(<loc>https://provinglab.dev/{re.escape(u)}</loc>\s*<lastmod>)[^<]*", rf"\g<1>{t.DATUM}", s)
f.write_text(s, encoding="utf-8")

for name in ("llms.txt", "llms-full.txt"):
    f = D / name; s = f.read_text(encoding="utf-8")
    for slug, sec, L, abschnitt in ((t.HOWTO_SLUG, "how-to", en_h, "## Notes"), (t.MESS_SLUG, "measurements", en_m, "## Measurements")):
        url = f"https://provinglab.dev/{sec}/{slug}/"
        if url in s: continue
        zeile = f"- [{L['short']}]({url}): {L['desc']}\n"
        i = s.index(abschnitt); j = s.index("\n\n", i) + 2
        s = s[:j] + zeile + s[j:]
    f.write_text(s, encoding="utf-8")
print("fertig")
