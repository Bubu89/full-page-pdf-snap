#!/usr/bin/env python3
"""Build docs/notes/from-2-16-to-2-73/index.html (nine languages) from texte_artikel_entwicklung.py.

Head, styles and navigation are taken from an existing nine-language note so the page matches the site.
The page did not exist before this builder (1 December 2026); later hand edits on the page win over this
builder (see AGENTS.md / builder drift check).

After building, run python3 kennzahlen-faerben.py (fixed colour rule for key figures, see kennzahlen.py).
"""
import html
import json
import re
from pathlib import Path

import texte_artikel_entwicklung as t
import texte_methode_rohdaten as mr

HIER = Path(__file__).resolve().parent
VORLAGE = HIER / "docs/notes/a-download-that-never-arrives/index.html"
ZIEL = HIER / f"docs/notes/{t.SLUG}/index.html"
URL = f"https://provinglab.dev/notes/{t.SLUG}/"
LANGS = ["en", "de", "es", "fr", "it", "ja", "pt-BR", "ru", "zh-CN"]


def tabelle(lang, L):
    sp = L["spalten"]
    z = ['<div class="tblwrap"><table>\n  <thead><tr>' + "".join(f'<th scope="col">{html.escape(x)}</th>' for x in sp) + "</tr></thead>\n  <tbody>"]
    for i, ((datum, version, mess), text) in enumerate(zip(t.ZEILEN, L["zeilen"])):
        mess = t.MESS[lang].get(i, mess)
        z.append(f'    <tr><td class="num">{html.escape(datum)}</td><td class="num">{html.escape(version)}</td>'
                 f'<td>{html.escape(text)}</td><td class="num">{html.escape(mess)}</td></tr>')
    z.append("  </tbody>\n</table></div>")
    return "\n".join(z)


def block(lang, L):
    an = ' class="on"' if lang == "en" else ""
    return f'''<div data-lang="{lang}"{an} lang="{lang}">
<header>
  <h1>{html.escape(L["title"])}</h1>
  <p class="standfirst">{html.escape(L["standfirst"])}</p>
  <p class="meta-line">{html.escape(L["meta"])}</p>
  <p class="meta-line"><!--vs--><!--/vs--></p>
</header>
{tabelle(lang, L)}
{L["body_nachher"].strip()}

{mr.block(lang, "verlauf", "/data/2026-12-01-version-history-2-16-to-2-73.json")}

<footer>
      {html.escape(L["footer"])}
      <br><br>
      <a href="../../">← Proving Lab</a> · <a href="../">Notes</a> · <a href="../../disclaimer/">Disclaimer</a>
    </footer>
</div>'''


def kopf():
    v = VORLAGE.read_text(encoding="utf-8")
    kopf = v[: v.index('<div class="wrap">')]
    en = t.T["en"]
    alt = "a-download-that-never-arrives"
    kopf = kopf.replace(f"/notes/{alt}/", f"/notes/{t.SLUG}/")
    kopf = re.sub(r"<title>.*?</title>", f"<title>{html.escape(en['short'])} — Proving Lab</title>", kopf, flags=re.S)
    kopf = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(en["desc"])}">', kopf)
    kopf = re.sub(r'<meta name="keywords" content="[^"]*">',
                  '<meta name="keywords" content="Full Page PDF Snap, version history, browser extension, time anchor, drand, citation file, AI agent, evidence PDF">', kopf)
    kopf = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(en["short"])}">', kopf)
    kopf = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(en["desc"])}">', kopf)
    kopf = re.sub(r'<meta property="article:published_time" content="[^"]*">', f'<meta property="article:published_time" content="{t.DATUM}">', kopf)
    ld = {
        "@context": "https://schema.org", "@type": "TechArticle", "headline": en["short"], "description": en["desc"],
        "datePublished": t.DATUM, "dateModified": t.DATUM, "inLanguage": LANGS, "url": URL,
        "author": {"@type": "Organization", "name": "Proving Lab", "url": "https://provinglab.dev/"},
        "publisher": {"@type": "Organization", "name": "Proving Lab", "url": "https://provinglab.dev/"},
        "about": {"@type": "SoftwareApplication", "name": "Full Page PDF Snap", "applicationCategory": "BrowserApplication",
                  "softwareVersion": "2.70.0", "url": "https://provinglab.dev/tools/full-page-pdf-snap/"},
    }
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>', kopf, flags=re.S)
    assert len(blocks) == 2, len(blocks)
    kopf = kopf.replace(blocks[0], '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>")
    kopf = kopf.replace(blocks[1], "")
    # navigation: this page belongs to Notes
    kopf = kopf.replace('<a class="n" href="../../notes/">Notes</a>', '<a class="n" href="../../notes/" aria-current="page">Notes</a>')
    kopf = kopf.replace('<a class="n" href="../../measurements/" aria-current="page">Measurements</a>', '<a class="n" href="../../measurements/">Measurements</a>')
    assert "a-download" not in kopf and "2026-08-18" not in kopf, "template leftovers"
    return kopf


def main():
    seite = kopf() + '<div class="wrap">\n' + "\n".join(block(l, t.T[l]) for l in LANGS) + "\n</div>\n</body>\n</html>\n"
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(seite, encoding="utf-8")
    print(ZIEL, len(seite))


if __name__ == "__main__":
    main()
