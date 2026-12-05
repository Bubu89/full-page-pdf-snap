#!/usr/bin/env python3
"""Writes the box "Today: version X in Firefox and Chrome" between <!--sh-->...<!--/sh--> markers (5 December 2026).

  python3 stand_heute.py --einsetzen   # inserts markers where missing (placement per page below), then fills them
  python3 stand_heute.py --anwenden    # rewrite existing boxes from texte_stand_heute.py
Two variants: "voll" (benefit, store buttons, "New in 2.73", measured strengths, limits) on hub and tool pages,
"kurz" (one line + buttons + which date the page's figures belong to) on older notes, measurements and how-tos.
Placement modes:
  vor_gp       before every <!--gp--> marker (the "Tested with" block)
  je_header    after the first </header> inside each language block
  nach_vs      after the status line <!--vs-->...<!--/vs--></p> of each language block
  geteilt      after the single shared </header>: one wrapper per page language (plain English if the page has none)
"""
import html, re, sys
from pathlib import Path
import texte_stand_heute as T

D = Path(__file__).resolve().parent / "docs"
STYLE = ('<style>.sh{margin:22px 0;padding:16px 18px;border:1px solid var(--good,#3fbf87);border-radius:10px}'
         '.sh h2{margin:0 0 6px;font-size:1.15rem}.sh h3{margin:10px 0 4px;font-size:1rem}.sh p{margin:6px 0;font-size:.92rem}'
         '.sh ul{margin:4px 0 6px 1.1em;padding:0;font-size:.92rem}.sh .ok{color:var(--good,#3fbf87);font-weight:600;white-space:nowrap}'
         '.sh .shb{display:inline-block;margin:4px 6px 4px 0;padding:6px 12px;border:1px solid var(--good,#3fbf87);border-radius:8px;'
         'text-decoration:none;font-size:.9rem}.sh .shb.p{border-width:2px;font-weight:600}.sh .shg,.sh .shn{opacity:.8;font-size:.85rem}'
         '.sh.k{padding:10px 14px}</style>')

SEITEN = {
 # the most visited pages and the agent page for Firefox
 "index.html": ("voll", "vor_gp"),
 "tools/index.html": ("voll", "je_header"),
 "tools/full-page-pdf-snap/index.html": ("voll", "vor_gp"),
 "mitmachen/index.html": ("voll", "je_header"),
 "for-agents/index.html": ("voll", "je_header"),
 "firefox-for-agents/index.html": ("voll", "nach_vs"),
 "measurements/webpage-to-pdf-for-ocr/index.html": ("kurz", "geteilt"),
 "measurements/citation-extraction/index.html": ("kurz", "geteilt"),
 "measurements/print-to-pdf-vs-screenshot/index.html": ("kurz", "geteilt"),
 "measurements/reading-list-to-bibliography/index.html": ("kurz", "geteilt"),
}
MARK = re.compile(r"<!--sh-->.*?<!--/sh-->", re.S)
BLOCK = re.compile(r'<(div|article|section)\b[^>]*\bdata-lang="([^"]+)"[^>]*>')


def box(lang, art, first):
    L = T.T[lang]; v = T.VERSION; st = STYLE if first else ""
    btn = (f'<a class="shb p" href="{T.AMO}">{html.escape(L["ff"])}</a><a class="shb" href="{T.CWS}">{html.escape(L["ch"])}</a>')
    if art == "kurz":
        return (f'<div class="sh k">{st}<p>{L["kurz"].format(v=v)} {btn}</p><p class="shn">{L["kurz_n"].format(v=v)}</p></div>')
    neu = "".join(f"<li>{x}</li>" for x in L["neu"])
    return (f'<section class="sh"{' id="stand-heute"' if first else ''}>{st}<h2>{html.escape(L["h"].format(v=v))}</h2><p>{html.escape(L["lead"])}</p>'
            f'<p>{btn}<a class="shb" href="/for-agents/">{html.escape(L["ag"])}</a></p>'
            f'<h3>{html.escape(L["neu_h"])}</h3><ul>{neu}</ul><p>{L["mess"]}</p><p class="shg">{html.escape(L["grenze"])}</p></section>')


def blocks(t):
    """(lang, start, end) of every language block (div/article/section with data-lang), end = start of the next one."""
    ms = [m for m in BLOCK.finditer(t)]
    return [(m.group(2), m.end(), ms[i + 1].start() if i + 1 < len(ms) else len(t)) for i, m in enumerate(ms)]


def lang_of(t, pos):
    m = re.findall(r'data-lang="([^"]+)"', t[:pos]); return m[-1] if m else "en"


def einsetzen(t, modus):
    if "<!--sh-->" in t: return t
    E = "<!--sh--><!--/sh-->"
    if modus == "vor_gp":
        return t.replace("<!--gp-->", E + "<!--gp-->")
    if modus in ("je_header", "nach_vs"):
        such = "</header>" if modus == "je_header" else "<!--/vs--></p>"
        stellen = []; gesehen = set()
        for lang, s, e in blocks(t):
            if lang in gesehen or lang not in T.T: continue
            i = t.find(such, s, e)
            if i >= 0: stellen.append(i + len(such)); gesehen.add(lang)
        for i in sorted(stellen, reverse=True): t = t[:i] + "\n" + E + t[i:]
        return t
    if modus == "geteilt":
        langs = []
        for lang, s, e in blocks(t):
            if lang in T.T and lang not in langs: langs.append(lang)
        if not langs: wr = E
        else: wr = "".join(f'<div data-lang="{l}"{" class=\"on\"" if l == "en" else ""} lang="{l}">{E}</div>' for l in langs)
        return t.replace("</header>", "</header>\n" + wr, 1)
    raise ValueError(modus)


def lauf(einsetzen_an):
    for rel, (art, modus) in SEITEN.items():
        p = D / rel; t = p.read_text(encoding="utf-8")
        if einsetzen_an: t = einsetzen(t, modus)
        first = {"v": True}
        def g(m):
            b = box(lang_of(t, m.start()), art, first["v"]); first["v"] = False
            return "<!--sh-->" + b + "<!--/sh-->"
        t = MARK.sub(g, t)
        p.write_text(t, encoding="utf-8"); print(rel, art, modus, t.count("<!--sh-->"))


if __name__ == "__main__":
    lauf("--einsetzen" in sys.argv)
