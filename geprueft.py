#!/usr/bin/env python3
"""Writes the block "Tested with (as of 1 December 2026)" between <!--gp-->...<!--/gp--> markers (nine languages).

  python3 geprueft.py --einsetzen   # first time: inserts marker + block after the status line of each language block
  python3 geprueft.py --anwenden    # rewrite existing blocks from texte_geprueft.py
Pages: home and tool page get the full table (+ JSON-LD ItemList), for-agents a short note with a link.
"""
import html, json, re, sys
from pathlib import Path
import texte_geprueft as T

D = Path(__file__).resolve().parent / "docs"
STYLE = ('<style>.gp{margin:22px 0;padding:16px 18px;border:1px solid var(--line,#33324a);border-radius:10px}.gp h2{margin:0 0 6px;font-size:1.15rem}'
         '.gp p{margin:6px 0;font-size:.9rem}.gp table{width:100%;border-collapse:collapse;font-size:.88rem}.gp th,.gp td{text-align:left;padding:8px 10px;'
         'border-top:1px solid var(--line,#33324a);vertical-align:top}.gp .gpn{color:var(--dim,#9a98b0)}.gp .gpok{color:var(--good,#3fbf87)}</style>')
OK = ("86/86", "10/10", "3/3", "63/63", "13 of 13", "13 von 13", "11 of 11", "11 von 11", "34/34", "5/5", "4 of 4", "23 of 23")


def zelle(text, keys):
    t = html.escape(text)
    t = re.sub(r"(\d+/\d+|\b\d+ (?:of|von|de|sur|su|из|/)\s*\d+)", r'<strong class="gpok">\1</strong>', t) if False else t
    links = " ".join(f'<a href="{T.LINKS[k]}">{html.escape(T.T["en"]["more"] if False else "·")}</a>' for k in keys)
    return t


def block(lang, voll=True, first=False):
    L = T.T[lang]
    if not voll:
        return f'<div class="gp"><p>{html.escape(L["kurz"])} <a href="/tools/full-page-pdf-snap/">→</a></p></div>'
    rows = []
    for (w, f, g), keys in zip(L["rows"], T.ROWS):
        nt = "nicht" in g.lower() or g.startswith(("Not ", "No ", "Non ", "Não", "Не ", "未", "没"))
        lk = " ".join(f'<a href="{T.LINKS[k]}">{html.escape(L["more"])}{" " + str(i + 1) if len(keys) > 1 else ""}</a>' for i, k in enumerate(keys))
        rows.append(f'<tr><th scope="row">{html.escape(w)}</th><td>{html.escape(f)}</td><td{" class=\"gpn\"" if nt else ""}>{html.escape(g)} {lk}</td></tr>')
    th = "".join(f'<th scope="col">{html.escape(x)}</th>' for x in L["th"])
    return (f'<div class="gp" id="getestet">{STYLE if first else ""}<h2>{html.escape(L["h"])}</h2><p>{html.escape(L["intro"])}</p>'
            f'<table><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table><p class="gpn">{html.escape(L["foot"])}</p></div>')


def jsonld():
    L = T.T["en"]
    items = [{"@type": "ListItem", "position": i + 1, "name": f"{w}: {f}"} for i, (w, f, g) in enumerate(L["rows"])]
    return ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": L["h"], "numberOfItems": len(items), "itemListElement": items}, ensure_ascii=False) + "</script>")


SEITEN = {"index.html": True, "tools/full-page-pdf-snap/index.html": True, "for-agents/index.html": False}
MARK = re.compile(r"<!--gp-->.*?<!--/gp-->", re.S)


def lang_of(t, pos):
    m = re.findall(r'data-lang="([^"]+)"', t[:pos]); return m[-1] if m else "en"


def lauf(einsetzen):
    for rel, voll in SEITEN.items():
        p = D / rel; t = p.read_text(encoding="utf-8")
        if einsetzen and "<!--gp-->" not in t and rel.startswith("tools/"):
            wr = "".join(f'<div data-lang="{l}"{" class=\"on\"" if l == "en" else ""} lang="{l}"><div class="wrap"><!--gp--><!--/gp--></div></div>\n' for l in ("en", "de"))
            t = t.replace("</header>\n", "</header>\n" + wr, 1)
        elif einsetzen and "<!--gp-->" not in t:
            # after the first status line (<!--/vs-->…</p>) of every language block
            def f(m):
                lang = lang_of(t, m.start())
                if lang not in T.T: return m.group(0)
                return m.group(0) + "\n<!--gp--><!--/gp-->"
            t = re.sub(r"<!--vs-->.*?<!--/vs--></p>", f, t, flags=re.S)
        first = {"v": True}
        def g(m):
            lang = lang_of(t, m.start()); b = block(lang, voll, first["v"]); first["v"] = False
            return "<!--gp-->" + b + "<!--/gp-->"
        t = MARK.sub(g, t)
        if voll and "<!--gp-->" in t:
            alt = re.compile(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "ItemList", "name": "' + re.escape(T.T["en"]["h"]) + r'".*?</script>', re.S)
            if alt.search(t): t = alt.sub(lambda m: jsonld(), t, count=1)   # keep the ItemList in step with the table
            elif "ItemList" not in t: t = t.replace("</head>", jsonld() + "\n</head>", 1)
        p.write_text(t, encoding="utf-8"); print(rel, t.count("<!--gp-->"))


if __name__ == "__main__":
    lauf("--einsetzen" in sys.argv)
