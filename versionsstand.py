#!/usr/bin/env python3
"""Single place for the store versions of Full Page PDF Snap that the pages state (1 December 2026, Chrome updated 5 December 2026).

When a store delivers a new version, change ONLY the values below and run  python3 versionsstand.py --anwenden
(rewrites every marked status line  <!--vs-->...<!--/vs-->  in docs/, nine languages) and then the checks.

  python3 versionsstand.py --pruefen    # compare the values below with AMO and report (read-only)
  python3 versionsstand.py --anwenden   # rewrite the marked status lines
"""
import re, sys, json, urllib.request
from pathlib import Path

FIREFOX = {"version": "2.73.0", "seit": (2026, 12, 1)}          # addons.mozilla.org, checked 1 December 2026
CHROME = {"version": "2.73.0", "in_pruefung": None, "stand": (2026, 12, 5), "seit": None}   # update service + store page, checked 5 December 2026 (release day unknown)
MCP = {"version": "1.29.0", "tools": 12, "stand": (2026, 12, 1)}   # read from the live server (initialize / tools/list), 1 December 2026
# Chrome Web Store: when a new version is in review set in_pruefung; once delivered set version, in_pruefung = None and seit = (Y, M, D) if the release day is known, otherwise stand = day checked.

MONATE = {
 "en": ["January","February","March","April","May","June","July","August","September","October","November","December"],
 "de": ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"],
 "es": ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"],
 "fr": ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"],
 "it": ["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"],
 "pt-BR": ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"],
 "ru": ["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"],
}


def datum(lang, d):
    j, m, t = d
    if lang == "en": return f"{t} {MONATE['en'][m-1]} {j}"
    if lang == "de": return f"{t}. {MONATE['de'][m-1]} {j}"
    if lang == "es": return f"{t} de {MONATE['es'][m-1]} de {j}"
    if lang == "fr": return f"{'1er' if t == 1 else t} {MONATE['fr'][m-1]} {j}"
    if lang == "it": return f"{'1°' if t == 1 else t} {MONATE['it'][m-1]} {j}"
    if lang == "pt-BR": return f"{'1º' if t == 1 else t} de {MONATE['pt-BR'][m-1]} de {j}"
    if lang == "ru": return f"{t} {MONATE['ru'][m-1]} {j}"
    return f"{j}年{m}月{t}日" if lang == "ja" else f"{j} 年 {m} 月 {t} 日"


VORLAGE = {   # {ff} Firefox version, {ffd} date, {ch} Chrome version, {cp} pending, {cd} date
 "en": ("Firefox Add-ons: {ff} since {ffd} · Chrome Web Store: {ch}", " ({cp} in review, as of {cd})", " (since {cd})"),
 "de": ("Firefox Add-ons: {ff} seit {ffd} · Chrome Web Store: {ch}", " ({cp} in Prüfung, Stand {cd})", " (seit {cd})"),
 "es": ("Firefox Add-ons: {ff} desde el {ffd} · Chrome Web Store: {ch}", " ({cp} en revisión, a {cd})", " (desde el {cd})"),
 "fr": ("Firefox Add-ons : {ff} depuis le {ffd} · Chrome Web Store : {ch}", " ({cp} en cours d’examen, au {cd})", " (depuis le {cd})"),
 "it": ("Firefox Add-ons: {ff} dal {ffd} · Chrome Web Store: {ch}", " ({cp} in revisione, al {cd})", " (dal {cd})"),
 "pt-BR": ("Firefox Add-ons: {ff} desde {ffd} · Chrome Web Store: {ch}", " ({cp} em análise, em {cd})", " (desde {cd})"),
 "ru": ("Firefox Add-ons: {ff} с {ffd} · Chrome Web Store: {ch}", " ({cp} на проверке, по состоянию на {cd})", " (с {cd})"),
 "ja": ("Firefox アドオン:{ff}({ffd}から) · Chrome ウェブストア:{ch}", "({cp} は審査中、{cd} 時点)", "({cd}から)"),
 "zh-CN": ("Firefox 附加组件:{ff}(自 {ffd} 起) · Chrome 应用商店:{ch}", "({cp} 审核中,截至 {cd})", "(自 {cd} 起)"),
}


def zeile(lang):
    kopf, pruef, seit = VORLAGE[lang]
    s = kopf.format(ff=FIREFOX["version"], ffd=datum(lang, FIREFOX["seit"]), ch=CHROME["version"])
    if CHROME.get("in_pruefung"):
        s += pruef.format(cp=CHROME["in_pruefung"], cd=datum(lang, CHROME["stand"]))
    elif CHROME.get("seit"):
        s += seit.format(cd=datum(lang, CHROME["seit"]))
    elif CHROME.get("stand"):
        s += STAND[lang].format(cd=datum(lang, CHROME["stand"]))
    return s


STAND = {   # Chrome delivers the version, release day not known: say when it was checked
 "en": " (as of {cd})", "de": " (Stand {cd})", "es": " (a {cd})", "fr": " (au {cd})", "it": " (al {cd})",
 "pt-BR": " (em {cd})", "ru": " (по состоянию на {cd})", "ja": "({cd} 時点)", "zh-CN": "(截至 {cd})",
}


MCPV = {
 "en": "MCP server version {v}, {n} tools (as of {d})",
 "de": "MCP-Server Version {v}, {n} Werkzeuge (Stand {d})",
 "es": "Servidor MCP versión {v}, {n} herramientas (a {d})",
 "fr": "Serveur MCP version {v}, {n} outils (au {d})",
 "it": "Server MCP versione {v}, {n} strumenti (al {d})",
 "pt-BR": "Servidor MCP versão {v}, {n} ferramentas (em {d})",
 "ru": "MCP-сервер версии {v}, инструментов: {n} (по состоянию на {d})",
 "ja": "MCP サーバー バージョン {v}、ツール {n} 件({d} 時点)",
 "zh-CN": "MCP 服务器版本 {v},{n} 个工具(截至 {d})",
}


def mcpzeile(lang):
    return MCPV[lang].format(v=MCP["version"], n=MCP["tools"], d=datum(lang, MCP["stand"]))


MARKE = re.compile(r"<!--(vs|mcp)-->.*?<!--/\1-->", re.S)


def anwenden():
    D = Path(__file__).resolve().parent / "docs"; n = 0
    for f in D.rglob("*.html"):
        t = f.read_text(encoding="utf-8")
        if "<!--vs-->" not in t and "<!--mcp-->" not in t: continue
        out = []; pos = 0
        for m in MARKE.finditer(t):
            langs = re.findall(r'data-lang="([^"]+)"', t[:m.start()])
            lang = langs[-1] if langs else "en"
            k = m.group(1); out.append(t[pos:m.start()] + f"<!--{k}-->" + (zeile(lang) if k == "vs" else mcpzeile(lang)) + f"<!--/{k}-->"); pos = m.end(); n += 1
        out.append(t[pos:]); f.write_text("".join(out), encoding="utf-8")
    print("Statuszeilen geschrieben:", n)


def pruefen():
    d = json.load(urllib.request.urlopen(urllib.request.Request("https://addons.mozilla.org/api/v5/addons/addon/full_page_pdf_snap_webpagesave/", headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
    live = d["current_version"]["version"]
    print("AMO live:", live, "| hier:", FIREFOX["version"], "| OK" if live == FIREFOX["version"] else "| ABWEICHUNG")
    print("Chrome (Update-Dienst, manuell zu prüfen):", CHROME["version"], "in Prüfung:", CHROME.get("in_pruefung"))
    return live == FIREFOX["version"]


if __name__ == "__main__":
    if "--anwenden" in sys.argv: anwenden()
    elif "--pruefen" in sys.argv: sys.exit(0 if pruefen() else 1)
    else: print("\n".join(f"{l}: {zeile(l)}" for l in VORLAGE))
