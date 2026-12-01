#!/usr/bin/env python3
"""Build docs/notes/nine-mistakes-our-tests-caught/index.html (nine languages) from texte_artikel_agentenfakten.py.

Head, styles and navigation are taken from an existing nine-language note so the page matches the site.
The page did not exist before this builder (1 December 2026); later hand edits on the page win over this
builder (see AGENTS.md / builder drift check).

After building, run python3 kennzahlen-faerben.py (fixed colour rule for key figures, see kennzahlen.py).
"""
import html
import json
import re
from pathlib import Path

import texte_artikel_agentenfakten as t
import texte_methode_rohdaten as mr

HIER = Path(__file__).resolve().parent
VORLAGE = HIER / "docs/notes/a-download-that-never-arrives/index.html"
ZIEL = HIER / f"docs/notes/{t.SLUG}/index.html"
URL = f"https://provinglab.dev/notes/{t.SLUG}/"
LANGS = ["en", "de", "es", "fr", "it", "ja", "pt-BR", "ru", "zh-CN"]


def tabelle_reihen(L):
    sp = L["spalten"]
    z = [f'<div class="tblwrap"><table>\n  <thead><tr>' + "".join(f'<th scope="col">{html.escape(s)}</th>' for s in sp) + "</tr></thead>\n  <tbody>"]
    for key, a, b, c in t.REIHEN:
        z.append(f'    <tr><th scope="row">{html.escape(L["reihe"][key])}</th>'
                 + "".join(f'<td class="num">{html.escape(v)}</td>' for v in (a, b, c)) + "</tr>")
    z.append("  </tbody>\n</table></div>")
    return "\n".join(z)


def zelle(v, L):
    if v == "–":
        return '<td class="num">–</td>'
    if v.startswith("x "):
        return f'<td class="num lose">{html.escape(L["failed"])} · {v[2:]}</td>'
    return f'<td class="num win">{v}</td>'


def tabelle_aufgaben(L):
    sp = L["aspalten"]
    z = ['<div class="tblwrap"><table>\n  <thead><tr><th scope="col">#</th>'
         + "".join(f'<th scope="col">{html.escape(s)}</th>' for s in sp) + "</tr></thead>\n  <tbody>"]
    for i, (key, a, b, c) in enumerate(t.AUFGABEN, 1):
        z.append(f'    <tr><td class="num">{i}</td><th scope="row">{html.escape(L["aufgabe"][key])}</th>'
                 + zelle(a, L) + zelle(b, L) + zelle(c, L) + "</tr>")
    z.append(f'    <tr><td></td><th scope="row">{html.escape(L["total"])}</th>'
             '<td class="num">9/10</td><td class="num">9/10</td><td class="num win">13/13</td></tr>')
    z.append("  </tbody>\n</table></div>")
    return "\n".join(z)


def block(lang, L):
    an = ' class="on"' if lang == "en" else ""
    figs = "".join(f'<div class="kf"><div class="n">{html.escape(n)}</div><div class="l">{html.escape(l)}</div></div>'
                   for n, l in L["figures"])
    body = L["body"].replace("{TABELLE_REIHEN}", tabelle_reihen(L)).replace("{TABELLE_AUFGABEN}", tabelle_aufgaben(L))
    return f'''<div data-lang="{lang}"{an} lang="{lang}">
<header>
  <h1>{html.escape(L["title"])}</h1>
  <p class="standfirst">{html.escape(L["standfirst"])}</p>
  <p class="meta-line">{html.escape(L["meta"])} · <a href="{t.DATEN}">{html.escape(L["rohdaten"])}</a></p>
  <p class="meta-line"><!--vs--><!--/vs--></p>
</header>
<div class="keyfig">{figs}</div>
{body.strip()}

{mr.block(lang, "tests", t.DATEN)}

<div class="box"><h3>{t.AGENT[lang][0]}</h3><p>{t.AGENT[lang][1]}</p></div>

<footer>
      {html.escape(L["footer"])} {html.escape(t.AGENT[lang][2])}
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
                  '<meta name="keywords" content="Full Page PDF Snap, acceptance test, browser extension, AI agent, evidence PDF, consent wall, pagination, Firefox">', kopf)
    kopf = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(en["short"])}">', kopf)
    kopf = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(en["desc"])}">', kopf)
    kopf = re.sub(r'<meta property="article:published_time" content="[^"]*">', f'<meta property="article:published_time" content="{t.DATUM}">', kopf)
    ld = {
        "@context": "https://schema.org", "@type": "TechArticle", "headline": en["short"], "description": en["desc"],
        "datePublished": t.DATUM, "dateModified": t.DATUM, "inLanguage": LANGS, "url": URL,
        "author": {"@type": "Organization", "name": "Proving Lab", "url": "https://provinglab.dev/"},
        "publisher": {"@type": "Organization", "name": "Proving Lab", "url": "https://provinglab.dev/"},
        "about": {"@type": "Dataset", "name": "Acceptance suites and agent tasks on the Firefox store file, 25-27 November 2026",
                  "license": "https://creativecommons.org/licenses/by/4.0/",
                  "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json",
                                    "contentUrl": "https://provinglab.dev" + t.DATEN}]},
    }
    ds = {"@context": "https://schema.org", "@type": "Dataset",
          "name": "Full Page PDF Snap: acceptance suites and agent tasks on the Firefox store file, 25-27 November 2026",
          "description": "Suite results for 2.68.1, 2.70.0 and 2.73.0 and thirteen agent tasks on real pages for the store files 2.68.1, 2.68.2 and 2.70.0; retailer names and prices omitted.",
          "url": "https://provinglab.dev" + t.DATEN, "identifier": "https://provinglab.dev" + t.DATEN,
          "datePublished": t.DATUM, "license": "https://creativecommons.org/licenses/by/4.0/",
          "isAccessibleForFree": True, "inLanguage": "en"}
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>', kopf, flags=re.S)
    assert len(blocks) == 2, len(blocks)
    kopf = kopf.replace(blocks[0], '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>")
    kopf = kopf.replace(blocks[1], '<script type="application/ld+json">\n' + json.dumps(ds, ensure_ascii=False, indent=2) + "\n</script>")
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
