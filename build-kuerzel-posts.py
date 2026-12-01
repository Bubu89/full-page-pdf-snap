#!/usr/bin/env python3
"""Build two pages in nine languages from texte_artikel_kuerzel.py (1 December 2026):

  docs/how-to/save-a-hit-list-page-by-page/index.html        (menu: How to)
  docs/measurements/chromium-alt-shift-shortcuts/index.html  (menu: Measurements)

Head, styles and navigation are taken from an existing nine-language page so the pages match the site.
Each page ends with the visible section "Method and raw data" (texte_methode_rohdaten.py).
Later hand edits on the pages win over this builder.

After building, run python3 kennzahlen-faerben.py (fixed colour rule for key figures, see kennzahlen.py).
"""
import html
import json
import re
from pathlib import Path

import texte_artikel_kuerzel as t
import texte_artikel_agenten as ta
import texte_methode_rohdaten as mr

HIER = Path(__file__).resolve().parent
VORLAGE = HIER / "docs/notes/a-download-that-never-arrives/index.html"
LANGS = ["en", "de", "es", "fr", "it", "ja", "pt-BR", "ru", "zh-CN"]

SEITEN = [
    dict(section="how-to", slug=t.HOWTO_SLUG, T=t.HOWTO, kind="howto", daten="/data/2026-12-01-page-by-page-shortcuts.json", nav="How&nbsp;to",
         keywords="Full Page PDF Snap, keyboard shortcut, Alt+Shift+J, Alt+Shift+M, save page by page, hit list, series, 2.73.0",
         about=dict(name="Page-by-page shortcuts of Full Page PDF Snap 2.73.0", file="/data/2026-12-01-page-by-page-shortcuts.json")),
    dict(section="measurements", slug=t.MESS_SLUG, T=t.MESS, kind="messung", daten=t.DATEN, nav="Measurements",
         keywords="Chromium, extension shortcut, commands, suggested_key, Alt+Shift, chrome.commands.getAll, Manifest V3",
         about=dict(name="Chromium assignment of Alt+Shift+letter extension shortcuts, 1 December 2026", file=t.DATEN)),
    dict(section="for-agents", slug=ta.SLUG, T=ta.T, kind="folgeseiten", daten=ta.DATEN, nav="For&nbsp;agents",
         keywords="Full Page PDF Snap, agent page, text mode, navigation map, next page, rel=next, page bar, range bar, command-line wrapper, 2.73.0",
         about=dict(name="Following pages as an agent: test run on the Firefox store file 2.73.0, 1 December 2026", file=ta.DATEN)),
]


def tabelle(lang, L):
    kopf = L["kopf"]
    z = [f'<div class="tblwrap"><table>\n  <thead><tr>' + "".join(f'<th scope="col">{html.escape(x)}</th>' for x in kopf) + "</tr></thead>\n  <tbody>"]
    z.append(f'    <tr><th scope="row" class="win">{html.escape(L["zeilen"][0])}</th><td class="num">{" ".join(t.ZUGEWIESEN)}</td><td class="num">{len(t.ZUGEWIESEN)}</td></tr>')
    z.append(f'    <tr><th scope="row" class="lose">{html.escape(L["zeilen"][1])}</th><td class="num">{" ".join(t.NICHT)}</td><td class="num">{len(t.NICHT)}</td></tr>')
    z.append("  </tbody>\n</table></div>")
    return "\n".join(z)


def tabelle_agent(lang, L):
    z = ['<div class="tblwrap"><table>\n  <thead><tr>' + "".join(f'<th scope="col">{html.escape(x)}</th>' for x in L["kopf"]) + "</tr></thead>\n  <tbody>"]
    for key, res, sek in ta.ZEILEN:
        z.append(f'    <tr><th scope="row">{html.escape(L["faelle"][key])}</th><td class="num win">{html.escape(res)}</td><td class="num">{sek}</td></tr>')
    z.append("  </tbody>\n</table></div>")
    return "\n".join(z)


def block(S, lang, L):
    an = ' class="on"' if lang == "en" else ""
    figs = "".join(f'<div class="kf"><div class="n">{html.escape(n)}</div><div class="l">{html.escape(l)}</div></div>' for n, l in L["figures"])
    tab = tabelle_agent(lang, L) if S["kind"] == "folgeseiten" else (tabelle(lang, L) if "kopf" in L and S["kind"] == "messung" else "")
    body = L["body"].replace("{TABELLE}", tab)
    raw = f' · <a href="{S["daten"]}">{html.escape(mr.LINK[lang])}</a>'
    vs = '<p class="meta-line"><!--vs--><!--/vs--></p>' if S["kind"] == "howto" else ""
    return f'''<div data-lang="{lang}"{an} lang="{lang}">
<header>
  <h1>{html.escape(L["title"])}</h1>
  <p class="standfirst">{html.escape(L["standfirst"])}</p>
  <p class="meta-line">{html.escape(L["meta"])}{raw}</p>
  {vs}
</header>
<div class="keyfig">{figs}</div>
{body.strip()}

{mr.block(lang, S["kind"], S["daten"])}

<footer>
      {html.escape(L["footer"])}
      <br><br>
      <a href="../../">← Proving Lab</a> · <a href="../">{html.escape(S["nav"].replace("&nbsp;", " "))}</a> · <a href="../../disclaimer/">Disclaimer</a>
    </footer>
</div>'''


def kopf(S):
    v = VORLAGE.read_text(encoding="utf-8")
    k = v[: v.index('<div class="wrap">')]
    en = S["T"]["en"]
    alt = "a-download-that-never-arrives"
    url = f"https://provinglab.dev/{S['section']}/{S['slug']}/"
    k = k.replace(f"/notes/{alt}/", f"/{S['section']}/{S['slug']}/")
    k = re.sub(r"<title>.*?</title>", f"<title>{html.escape(en['short'])} — Proving Lab</title>", k, flags=re.S)
    k = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(en["desc"])}">', k)
    k = re.sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{html.escape(S["keywords"])}">', k)
    k = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(en["short"])}">', k)
    k = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(en["desc"])}">', k)
    k = re.sub(r'<meta property="article:published_time" content="[^"]*">', f'<meta property="article:published_time" content="{t.DATUM}">', k)
    ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": en["short"], "description": en["desc"],
          "datePublished": t.DATUM, "dateModified": t.DATUM, "inLanguage": LANGS, "url": url,
          "author": {"@type": "Organization", "name": "Proving Lab", "url": "https://provinglab.dev/"},
          "publisher": {"@type": "Organization", "name": "Proving Lab", "url": "https://provinglab.dev/"},
          "about": {"@type": "Dataset", "name": S["about"]["name"], "license": "https://creativecommons.org/licenses/by/4.0/",
                    "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": "https://provinglab.dev" + S["about"]["file"]}]}}
    ds = {"@context": "https://schema.org", "@type": "Dataset", "name": S["about"]["name"], "description": en["desc"],
          "url": "https://provinglab.dev" + S["about"]["file"], "identifier": "https://provinglab.dev" + S["about"]["file"],
          "datePublished": t.DATUM, "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True, "inLanguage": "en"}
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>', k, flags=re.S)
    assert len(blocks) == 2, len(blocks)
    k = k.replace(blocks[0], '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + "\n</script>")
    k = k.replace(blocks[1], '<script type="application/ld+json">\n' + json.dumps(ds, ensure_ascii=False, indent=2) + "\n</script>")
    # menu: mark this page's section
    k = k.replace('<a class="n" href="../../measurements/" aria-current="page">Measurements</a>', '<a class="n" href="../../measurements/">Measurements</a>')
    if S["section"] == "for-agents":
        k = k.replace('<a class="n" href="../../for-agents/">For&nbsp;agents</a>', '<a class="n" href="../../for-agents/" aria-current="page">For&nbsp;agents</a>')
    elif S["section"] == "measurements":
        k = k.replace('<a class="n" href="../../measurements/">Measurements</a>', '<a class="n" href="../../measurements/" aria-current="page">Measurements</a>')
    else:
        k = k.replace('<a class="n" href="../../how-to/">How&nbsp;to</a>', '<a class="n" href="../../how-to/" aria-current="page">How&nbsp;to</a>')
    assert "a-download" not in k and "2026-08-18" not in k, "template leftovers"
    return k


def main():
    for S in SEITEN:
        seite = kopf(S) + '<div class="wrap">\n' + "\n".join(block(S, l, S["T"][l]) for l in LANGS) + "\n</div>\n</body>\n</html>\n"
        ziel = HIER / f"docs/{S['section']}/{S['slug']}/index.html"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(seite, encoding="utf-8")
        print(ziel, len(seite))


if __name__ == "__main__":
    main()
