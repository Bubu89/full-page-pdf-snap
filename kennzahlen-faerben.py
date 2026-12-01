#!/usr/bin/env python3
"""Apply the fixed colour rule of kennzahlen.py to the overview pages, the home page and the key figure tiles of
/for-agents/. Only classes and the style block change; values and texts stay. Idempotent.

    python3 kennzahlen-faerben.py            # apply and print the list of recoloured figures
    python3 kennzahlen-faerben.py --pruefen  # only report; exit 1 if a page would change
"""
import re, sys
from pathlib import Path
import kennzahlen as K

D = Path(__file__).resolve().parent / "docs"
SEITEN = {"notes/index.html": "notes", "how-to/index.html": "how-to", "measurements/index.html": "measurements",
          "tools/index.html": "tools", "index.html": "home"}
CSS_ALT = re.compile(r"\.figures b\{color:var\(--good\);font-weight:600;font-variant-numeric:tabular-nums\}")
CSS_NEU = (".figures b{color:var(--tx);font-weight:600;font-variant-numeric:tabular-nums}\n"
           "  .figures .kz-gut b{color:var(--good)} .figures .kz-gut b::before{content:\"\\2713\\00a0\"}\n"
           "  .figures .kz-schlecht b{color:var(--warn)} .figures .kz-schlecht b::before{content:\"\\25B2\\00a0\"}")
KF_CSS = (".kf.kz-gut .n{color:var(--good)} .kf.kz-gut .n::before{content:\"\\2713\\00a0\";font-size:.6em}\n"
          "  .kf.kz-schlecht .n{color:var(--warn)} .kf.kz-schlecht .n::before{content:\"\\25B2\\00a0\";font-size:.6em}")
bericht = []


def register_fuer(seite, href):
    teile = [p for p in href.replace("../", "").strip("/").split("/") if p]
    slug = teile[-1]
    ordner = teile[0] if len(teile) > 1 else None
    if seite != "home":
        return K.REGISTER.get(seite, {}).get(slug), slug
    for kand in ["home"] + ([ordner] if ordner in K.REGISTER else []) + ["notes", "how-to", "measurements", "tools"]:
        if slug in K.REGISTER.get(kand, {}):
            return K.REGISTER[kand][slug], slug
    return None, slug


def verarbeite(pfad, seite, nur_pruefen):
    s = pfad.read_text(encoding="utf-8"); neu = s
    def item(m):
        blk = m.group(0)
        h = re.search(r'<h[23]><a href="([^"]+)"', blk)
        fg = re.search(r'(<div class="figures">)(.*?)(</div>)', blk, re.S)
        if not h or not fg:
            return blk
        reg, slug = register_fuer(seite, h.group(1))
        spans = re.findall(r'<span(?: class="kz-[a-z]+")?>(.*?)</span>', fg.group(2), re.S)
        if reg is None:
            bericht.append(f"{pfad.name}: {slug}: nicht im Register"); return blk
        if len(spans) != len(reg):
            bericht.append(f"{pfad.name}: {slug}: {len(spans)} Kennzahlen, Register {len(reg)} -> übersprungen"); return blk
        neu_spans = "".join(('<span class="%s">' % K.CLASS[c] if c in K.CLASS else "<span>") + x + "</span>" for c, x in zip(reg, spans))
        return blk[:fg.start(2)] + neu_spans + blk[fg.end(2):]
    neu = re.sub(r'<div class="item">.*?(?=<div class="item">|</section>|<div data-lang=|</div>\s*</div>\s*<footer|$)', item, s, flags=re.S)
    if CSS_ALT.search(neu):
        neu = CSS_ALT.sub(lambda m: CSS_NEU, neu)
    elif ".kz-gut" not in neu:
        bericht.append(f"{pfad.name}: Stilregel der Kennzahlen nicht gefunden")
    if neu != s and not nur_pruefen:
        pfad.write_text(neu, encoding="utf-8")
    return neu != s


def kacheln(pfad, schluessel, nur_pruefen):
    """Tiles (.kf) in document order: nine languages x len(register) tiles; tile i gets register[i % len]."""
    s = pfad.read_text(encoding="utf-8")
    reg = K.KACHELN[schluessel]
    tiles = list(re.finditer(r'<div class="kf(?: (?:a|b|kz-gut|kz-schlecht))?">', s))
    if not tiles or len(tiles) % len(reg):
        bericht.append(f"{pfad.parent.name}: {len(tiles)} Kacheln, Register {len(reg)} -> übersprungen"); return False
    neu = s
    for i, t in reversed(list(enumerate(tiles))):
        c = reg[i % len(reg)]
        neu = neu[:t.start()] + '<div class="kf%s">' % ((" " + K.CLASS[c]) if c in K.CLASS else "") + neu[t.end():]
    if "kz-gut .n" not in neu:
        neu = neu.replace(".kf.b .n{color:var(--warn)}", ".kf.b .n{color:var(--warn)}\n  " + KF_CSS) if ".kf.b .n{color:var(--warn)}" in neu else neu.replace("</style>", "  " + KF_CSS + "\n</style>", 1)
    if neu != s and not nur_pruefen:
        pfad.write_text(neu, encoding="utf-8")
    return neu != s


def main():
    nur = "--pruefen" in sys.argv; geaendert = []
    for rel, seite in SEITEN.items():
        if verarbeite(D / rel, seite, nur): geaendert.append(rel)
    for rel, key in (("for-agents/index.html", "for-agents"), ("notes/nine-mistakes-our-tests-caught/index.html", "nine-mistakes-our-tests-caught"),
                     ("how-to/save-a-hit-list-page-by-page/index.html", "save-a-hit-list-page-by-page"),
                     ("measurements/chromium-alt-shift-shortcuts/index.html", "chromium-alt-shift-shortcuts"), ("for-agents/follow-pages/index.html", "follow-pages")):
        if (D / rel).exists() and kacheln(D / rel, key, nur): geaendert.append(rel)
    print("geändert:" if not nur else "würde ändern:", ", ".join(geaendert) or "nichts")
    for b in bericht: print("HINWEIS", b)
    sys.exit(1 if (nur and geaendert) else 0)


if __name__ == "__main__":
    main()
