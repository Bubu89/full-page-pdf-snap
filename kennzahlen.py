#!/usr/bin/env python3
"""Fixed rule for colouring key figures on the overview pages (1 December 2026).

Only the CLASS of a figure changes (kz-gut / kz-schlecht; no class = neutral). Values and texts stay as they are.
Why: all figures used to be green, so green meant nothing. Now the colour carries a statement, and it is
documented here before it is applied.

CRITERIA (decided before looking at any colour; the same for every page and language):

  gut      the figure itself states a favourable result:
           (a) it names a worse comparison value in the same figure and beats it ("100 % accurate, against 79 %",
               "1 : 26 pages", "−78 %"), or
           (b) a count of errors / wrong results / permissions that is meant to be zero is zero
               ("0 wrong records", "0 host permissions", "0 false block reports"), or
           (c) everything passed: ratio of 100 % ("13 of 13", "23/23", "3 of 3"), or at least 95 %.
  schlecht the figure itself states a failure, loss, gap or limitation:
           (a) a success ratio below 70 % ("10/20", "4/11", "8/12"), or
           (b) a loss or defect count ("19.3 % gone", "13 pages carry an outdated figure", "1 flag that fails
               silently", "3 versions built and never uploaded"), or
           (c) an explicit "not tested / still untested / failed".
  neutral  everything else: counts, sizes, durations, versions, descriptions, ratios from 70 % to below 95 %.

Not coloured by this rule: a figure that is merely large or small. Colour is never the only carrier: the page
style adds a marker (check mark / triangle) before the value, and the contrast of both colours against both
page backgrounds is above 4.5:1 (dark theme: green #3fbf87, orange #e0a24f on #141320; light theme:
green #17724f, orange #8a5a12 on #ffffff).

The registry lists, per page and item, the class of each figure IN THE ORDER OF THE ENGLISH TEXT (the order is the
same in all nine languages): n = neutral, g = gut, s = schlecht. A page whose figure count differs from the registry
is skipped and reported, never guessed.
"""
REGISTER = {
    "notes": {
        "from-2-16-to-2-73": "nsg",                 # 15 steps | 3 versions never uploaded (loss) | 17 s instead of 50 s (a)
        "nine-mistakes-our-tests-caught": "ngnn",    # 9 mistakes | 13 of 13 (c) | 9 of 10 = 90 % neutral | 2.3 s
        "a-download-that-never-arrives": "nnnn",
        "firefox-and-chrome": "nnng",                # 0 host permissions (b)
        "for-students": "nggn",                      # 100 % against 79 % (a) | 0 wrong against 3 (a/b) | 14/20 = 70 % neutral
        "installing-your-own-tool": "nnn",
        "agent-cites-a-source": "nnn",
        "nineteen-issues": "ssnn",                   # 13 pages outdated, 15 versions lagged (b)
        "smaller-files-better-ocr": "ggs",           # 113 kB against 1327 (a) | 989 against 987 (a) | SSIM 0.199 on photos (b)
        "what-an-agent-may-install": "nnnn",
        "who-actually-reads-this": "nnns",           # 20 requests not reading (b)
        "what-an-agent-can-do-with-an-extension": "nss",  # 1 flag fails silently (b) | 0 ways into a browser you cannot reach (limit)
        "sources-a-machine-cannot-cite": "nnn",
        "mcp-server-what-it-solves": "nnn",
        "save-a-webpage-as-pdf": "gggs",             # 26 against 1 (a) | 9 against 0 (a) | 91.5 against 87.6 (a) | 19.3 % gone (b)
        "pages-gone-before-you-need-them": "nn",
        "building-with-ai-what-went-wrong": "ns",    # 1 still untested (c)
    },
    "how-to": {
        "save-a-hit-list-page-by-page": "nngn",      # 3 of 3 (c)
        "abrufdatum-literaturverzeichnis": "sn" "sg",  # 19.3 % gone (b) | 14/20 neutral | 5/11 (a) | 0 wrong against 3 (a/b)
        "firefox-and-chrome": "nnng",
        "for-students": "nggn",
        "save-a-webpage-as-pdf": "gggs",
    },
    "measurements": {
        "chromium-alt-shift-shortcuts": "nngn",      # 3 of 3 identical runs (c)
        "full-page-pdf-size-without-losing-text": "ggn",  # −78 % (a) | 25,970 words unchanged (c) | 2 methods rejected
        "mcp-source-capture": "ggn",                 # 23/23 (c) | 4/4 (c)
        "install-an-extension-without-a-click": "nnns",   # 179 s for the click route, which failed (c)
        "de-plattformen": "ssgn",                    # 4/11 (a) | 1 measured wall (b) | 0 unreachable (b) | 0.75 s
        "reading-list-to-bibliography": "gssn",      # 14/20 on 4 Aug against 10/20 on 3 Aug (a) | 1 bot defence (b) | 5 pages without data (b)
        "citation-triage": "snn",                    # 8/12 = 67 % (a)
        "citation-by-platform": "snn",               # 11/18 = 61 % (a)
        "citation-extraction": "ggn",                # 13/13 (c) | 0 false block reports (b)
        "android-capture-extensions": "nns",         # 0 tested on a device (c)
        "web-citations-that-vanish": "snn",          # 19.3 % gone (b)
        "print-to-pdf-vs-screenshot": "gnn",         # 1 : 26 (a)
        "webpage-to-pdf-for-ocr": "ngs",             # 8/8 (c) | 72 dpi collapse (b)
        "pdf-extension-permissions": "nn",
        "extension-permissions-risk": "nn",
    },
    "tools": {
        "full-page-pdf-snap": "nnn",
        "pushdictate": "ngn",                        # 0 accounts, no telemetry (b)
        "mcp-server-what-it-solves": "nnn",
    },
}
# Key figure tiles (.kf) on article pages, per page, in the order of the English text
KACHELN = {
    "for-agents": "nnss",   # 10/20 is the 3 Aug run, descriptive, neutral (corrected 1 Dec 2026) | 0.4 s | 1 stopped by a bot defence (b) | 5 declare no citation data (b)
    "nine-mistakes-our-tests-caught": "ngnn",
    "save-a-hit-list-page-by-page": "nngn",
    "chromium-alt-shift-shortcuts": "nngn",
    "follow-pages": "gnn",   # 11 of 11 as expected (c) | 3 ways | 1.6 s
}
# The home page shows other figures for some items than the index pages (shortened lists); own entries, same criteria
REGISTER["home"] = {
    "firefox-and-chrome": "nnn",
    "for-students": "ngn",                           # 61 % coverage | 100 % against 79 % (a) | 6 of 20 handed back: descriptive, neutral (corrected 1 Dec 2026)
    "reading-list-to-bibliography": "gss",           # 14/20 against 10/20 (a) | 1 bot defence (b) | 5 pages without data (b)
    "mitmachen": "nnn",
}
CLASS = {"g": "kz-gut", "s": "kz-schlecht"}
