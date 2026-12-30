## 2026-12-30 — Background script tests (#23)

The Chrome loader test now checks that the vector module stays unloaded.
Both browsers must guard each optional vector call. The Firefox package list
is checked when the ignored local packaging script is available.

## 2026-12-05 (4) — Website: P3 small items, English box on one note, sitemap (no new build)

- /measurements/citation-triage/: title shortened ("Agent cites 8 of 12 sources and names the 4 it can’t").
- /measurements/de-plattformen/: dataset name "German-language scholarly platforms: citation data measured" instead of
  the slug "De plattformen".
- /measurements/citation-by-platform/: English description ends "German version included." (was a German sentence).
- /notes/sources-a-machine-cannot-cite/: raw data link in the head line of all nine languages.
- /notes/what-an-agent-may-install/: the English text has no language block of its own, so the box was missing in
  English; it now has one (checked: one box in en, de, fr, ja).
- `sitemap.xml` regenerated (lastmod from git for the pages changed today).

## 2026-12-05 (3) — Website: short "Today" box on 27 older pages, PushDictate 3.5.0, JSON-LD (no new build)

- Short box (`stand_heute.py`, mode per page) on the older measurements, notes and how-tos, including the German
  how-to: version 2.73.0 in both stores, Alt+Shift+J/M (tested in Firefox), store buttons, and the statement that the
  page's figures belong to the date given there, not to 2.73.0. Checked in a local Chromium render: exactly one box
  visible per page in en, de and ja (37 pages).
- PushDictate 3.5.0 (repository Bubu89/pushdictate, 1 December 2026): /tools/ (nine languages) and /tools/pushdictate/
  (en/de, box "New in 3.5.0"): German hesitation sounds are removed, rule-based, no extra network call; 19 of 19 tests
  of the text function on Linux; not yet tested with a microphone on Windows. JSON-LD softwareVersion 3.5.0.
- Tool page JSON-LD: Chrome 116+ in operatingSystem and browserRequirements, dateModified 2026-12-05.
- dateModified 2026-12-05 on every changed page (article blocks only; dataset blocks keep their date).

## 2026-12-05 (2) — Website: box "Today: version 2.73.0 in Firefox and Chrome" on the most visited pages (no new build)

Why: the older pages opened with history and limits; a visitor (or an agent) had to read far to learn what the
extension does today. Guideline: benefit and buttons first, "New in 2.73", measured strengths in green with date and
version, limits stated plainly at the end.

- `stand_heute.py` + `texte_stand_heute.py` (nine languages) write the box between `<!--sh-->` markers, like the
  "Tested with" block; a version change means editing the text module and running `--anwenden`.
- Full box on home, /tools/, the tool page, /mitmachen/, /for-agents/, /firefox-for-agents/: Firefox and Chrome
  buttons, Alt+Shift+J/M, list-dom (2.71.0), 86 of 86 / 11 of 11 / 13 of 13 each with version and date, limits
  (40,000 px, drand time anchor, Chrome store file 2.73.0 and Firefox for Android not tested).
- Short box on the OCR, citation, print-to-pdf and reading-list measurements: one line plus the statement that the
  page's figures belong to the date given there, not to 2.73.0.
- Checked in a local Chromium render: exactly one box visible per chosen language (en, de, ja, zh-CN, fallback pages).
  Colour is not the only signal (check mark). dateModified 2026-12-05.

## 2026-12-05 (1) — Website: Chrome Web Store serves 2.73.0 (no new build)

Why: on 5 December 2026 the Chrome Web Store update service and the store page both report 2.73.0 (the release day is not
known, so the pages say "as of 5 December 2026", not "since"). The store file was downloaded; its manifest is 2.73.0 and
declares Alt+Shift+Y, Alt+Shift+J and Alt+Shift+M (SHA-256 of the CRX 63d214f1…334b0b0).

- `versionsstand.py`: Chrome 2.73.0, new "as of" wording when the release day is unknown (nine languages); 146 status lines
  rewritten. The dated version notices of five older notes now use the same marker, so the next store change updates them too.
- `extension-versions.json` regenerated (Chromium 2.73.0; the notice "stores deliver different versions" is gone).
- How-to "save a hit list page by page": the shortcuts are in the Chrome store file too; Chrome itself is stated as not tested.
- "Tested with" block: the Chrome row is labelled with the store version 2.73.0; the test cell still names the built package
  2.70.0 it was run on and says the store file 2.73.0 is not tested yet. `geprueft.py` now also rewrites the ItemList
  JSON-LD from the table (before, it was written once and kept stale values).
- Tool page: the two "Chrome store served 2.70.0" remarks (scope line, FAQ in HTML and JSON-LD) name both store states.
- Note "from 2.16 to 2.73", `llms.txt`, `llms-full.txt`, agent skill `use-the-agent-page.md` (checksum in the skill index
  updated). dateModified 2026-12-05 on every changed page.

## 2026-12-01 (8) — Website: P1-P4 of the 51-page review, browser split, "Tested with" block (no new build)

Why: the review by holo-9a found withdrawn figures, drand-contradicting statements and stale store states. All fixes are statements
tied to raw data or the code; no new measurement was run.

- P1: print-to-pdf (5 Aug values, FAQ = JSON-LD), reading-list (14 of 20 on 4 Aug on top, 10 of 20 as the 3 Aug run), drand stated
  in OCR/permission measurements, "solved in 2.54.0", install-without-a-click 4.1 s (the 9.4 s was not in the raw data), disclaimer
  (one date, drand sentence), how-to (Alt+Shift+Y, umlauts, J/M link), mitmachen (English meta), five notes with dated version notice.
- P2: `versionsstand.py` is the single source for Firefox/Chrome (marker `<!--vs-->`) and the MCP line (`<!--mcp-->`, server 1.29.0,
  12 tools, read from the live server on 1 Dec 2026); `extension-versions.json` regenerated (carries the MCP block).
  2.63.0 row: PDF bookmarks from headings (at most 300) and the 40,000 px limit (source: extension changelog, commit c471419).
- P3: dateModified/inLanguage/hreflang on the hub pages. P4: "6 of 20 handed back" and the 10/20 tile (3 Aug run) neutral.
- Block "Tested with (as of 1 December 2026)" (`geprueft.py`, `texte_geprueft.py`): seven rows with date, sample and raw data link,
  untested combinations stated; a test result is no assurance. Agent tasks 13 of 13 are on the store file 2.70.0, not 2.73.0.
- Not done tonight: "Stand heute" boxes on the older pages, the further rubric articles, the "friendlier" guideline.

## 2026-12-01 (7) — Website: fixed colour rule for key figures (no new build)

Why: every key figure on the overview pages was green, so the colour said nothing; on /for-agents/ "10/20" was
orange while other limits were white. Now `kennzahlen.py` states the criteria first (good / bad / neutral, the same for
every page and language), lists the class of each figure per item, and `kennzahlen-faerben.py` applies only the
class and the style block — values and texts stay. Neutral is the plain text colour, good is green with a check
mark, bad is orange with a triangle, so colour is not the only carrier. Measured contrast of the three classes against
both themes: at least 5.5:1 (dark: green 7.9, orange 7.9; light: green 5.5, orange 6.3).

Applied to: notes, how-to, measurements and tools indexes, the home page, the key figure tiles of /for-agents/ and of
today's new pages. Pages whose figure count differs from the register are skipped and reported. Older measurement
pages keep their hand-set tile colours until they are put into the register.

## 2026-12-01 (6) — Website: store version 2.73.0, a how-to and a measurement on the new shortcuts, "Method and raw data" (no new build)

Why: the Firefox store received 2.73.0 on 1 December 2026 at 19:17 local time (18:17 UTC). The store file was
compared with the accepted package: the zip checksum matches the acceptance record; the store file differs only in
the store's signature files and the formatting of the manifest (identical content). Pages that said "built, not
uploaded" or pointed at 2.70.0 as the current version were brought up to date; the 24 and 13 agent tasks stay
attributed to the 2.70.0 file (not run again on 2.73.0).

- New how-to `how-to/save-a-hit-list-page-by-page/` (nine languages): Alt+Shift+J and Alt+Shift+M, steps, stop
  conditions, Firefox/Chrome differences, what was and was not tested. Raw data `data/2026-12-01-page-by-page-shortcuts.json`.
- New measurement `measurements/chromium-alt-shift-shortcuts/` (nine languages): all 26 letters, three complete
  runs with fresh profiles, Chromium 145.0.7632.6; 17 assigned, 9 not (A B C N P T W X Z). Raw data
  `data/2026-12-01-chromium-alt-shift-shortcuts.json`. Measured today because the changelog entry of 27 November left no raw data.
- Every new page ends with a visible section "Method and raw data" with a link to its raw file
  (`texte_methode_rohdaten.py`); new raw file `data/2026-12-01-version-history-2-16-to-2-73.json`.
- Store state 2.73.0: home page, tool page, `/for-agents/`, `/firefox-for-agents/` (SHA-256 of the store file,
  list reading since 2.71.0), `use-the-agent-page.md` (checksum in the skill index updated), llms files, privacy
  page, the two notes of today and the datasets.
- Listed in the how-to and measurements indexes, the home page, feed, sitemap and llms files.
- Side effects of the full acceptance run (rewritten how-to page, refreshed crawler data) were reverted.

Open from the full acceptance run: builder-drift (text modules older than the pages), two links not answering 200,
one of 34 agent-tool checks.

## 2026-12-01 (5) — Website: sources of the corrected statements brought in line (no new build)

- `texte_indexseiten.py` (tools block) and `texte_startseite.py` (description, key figures, evidence line,
  version line, "without a store" label and suffix) now carry the wording that is live; `build-startseite.py`
  links the 2.70.0 store file and the older 2.16.0 file. A dry run of the home-page builder reproduces the
  nine download blocks exactly. The note lists in both source modules are still older than the pages (later
  entries were added by hand), so the home page, notes and measurements indexes must not be rebuilt from
  them yet.
- `/privacy.html`: meta and JSON-LD description now read "No analytics, no tracking; one time-anchor request
  per capture to the public drand network (the service sees IP address and time)."; `build-meta-nachschlag.py`
  keywords likewise.
- Italian and Russian sentence "everything happens in your browser" in two how-to pages now says the capture
  happens in the browser and the page content is not uploaded.
- `llms.txt` and `llms-full.txt` carry the identical sentence on the 40,000 px limit.

## 2026-12-01 (4) — Website: remaining outdated statements aligned with the code (nine languages, no new build)

Why: the tool page and others still said "runs entirely on the device", "no data collection", "nothing cut
off", "One click captures the entire page" and "0 network requests" — statements the store version 2.70.0
does not support (a public time anchor is fetched with every capture and the service sees IP address and
time; pages that keep growing end at 40,000 px and are reported as cut off since 2.63.0; the capture is
started from the toolbar icon "Capture whole page", the right-click menu or Alt+Shift+Y).

- Home page (nine languages): description sentence and the third key figure ("Page not uploaded" instead
  of "Stays on your device").
- `/tools/` (nine languages) and `/tools/full-page-pdf-snap/`: "no analytics, no upload of the page" plus the
  one time-anchor request, the 40,000 px limit, the capture caption, the page-limit row and FAQ, the
  "without a store" card (a signed file, but the older 2.16.0), and one sentence on agent mode (capture
  without a click through the agent page, only in your own profile or with the profile owner's consent).
- `/privacy.html` keywords, `llms.txt`, `llms-full.txt`, and the repository `README.md` (public repository
  state 2.44.0 versus the store's 2.52.0 permission, time anchor named, optional requests named).
- Left as they are: "One click" for installing from the store listing (Firefox then shows its installation
  dialog) and "One click" in the install-without-a-click measurement.
- Scan: 0 hits of the old phrases in all nine languages on `docs/` and `README.md`.

## 2026-12-01 (3) — Website: corrections after an independent re-check (no new build)

Why: a second reviewer found ten statements on the pages published earlier today that the logs or the
code do not support in that form.

- Notes `nine-mistakes-our-tests-caught` and `from-2-16-to-2-73` (nine languages): 2.68.2 and 2.70.0
  reached the Firefox store on 26 November (21:41 and 23:02 local time; AMO 20:41Z / 22:02Z) before their
  full acceptance had ended (reports 22:06 and 23:21); both passed afterwards, 2.70.0 only on the repeat of
  the hostile suite (59 of 86, then 86 of 86); the store file matched the accepted package. So 2.68.1 was
  the only release to pass the gate before upload. The sidecar file with the SHA-256 of the PDF file
  belongs to the non-public wrapper; inside the PDF the time anchor's stamp covers image data and
  provenance. Agent-page codes made exact (consent_paywall; login page only with guard=1; bot check as a
  warning, "barrier" in the wrapper; the add-on never clicks "accept"). Time anchor 2.30.0 (5 August) and
  its permanent activation 2.34.0 (17 August) dated separately. The 2.69.0 functions were first released
  with 2.70.0. Dated "amended" line in both footers.
- `/for-agents/` box (nine languages): agent page since 2.61.0 (24 November), store version 2.70.0 since
  26 November.
- Home page: "one automatic network request of its own (two more only on your explicit action)" in nine
  languages; the "without a store" link now points to the 2.16.0 file (the 2.27.0 release holds only zip
  files) and says so.
- `/tools/full-page-pdf-snap/`: one request per capture to the drand network named in the no-data-collection
  block, repository state (2.44.0) stated; Firefox one pass since 2.52.0, Chrome by scrolling; permissions
  per browser (Chrome: contextMenus, offscreen, clipboardWrite optional) in table, FAQ and JSON-LD;
  "without a store" = older 2.16.0.
- `/privacy.html`: "behind Cloudflare DNS / no third-party scripts" replaced by delivery through Cloudflare's
  proxy, which processes every request and can insert its own scripts (none found in the home page HTML on
  1 December).
- Repository files `CHANGELOG.md` and `PLAN_REICHWEITE_2026-08-17.md`: AMO account numbers, a display name
  and vault entry names made neutral ("another account"). The git history still contains the old wording;
  rewriting it needs the owner's approval and was not done.

## 2026-12-01 (2) — Website: privacy policy and version lines brought in line with the code, version history as a note (no new build)

Why: a review of the store listing against this site (1 December) found statements the code does not
support: the time anchor called "on by default" although it has had no switch since 2.34.0, "exactly one
network request" although two more happen on the user's explicit action, no word on the agent page, a
"without a store" link to 2.16.0 called "identical", version lines 2.56.0 and 2.33.4 next to a store at
2.70.0, and "the same statements as the listing" on the tool page.

What:
- `/privacy.html` (EN/DE): time anchor always on since 2.34.0 (only an administrator's browser policy can
  change it); opt-in downloads of the publisher's original file and the store's review page named; new
  section on the agent page (since 2.61.0); permission table completed per browser (activeTab/scripting,
  clipboard, Chrome offscreen); verification paragraph says the public repository shows 2.44.0 while the
  store serves 2.70.0; contact address added; the website section names what is still open under Art. 13
  GDPR (responsible person, legal basis, data-subject rights, supervisory authority, US transfer) instead
  of inventing it. Previous version date kept in the header.
- `/tools/full-page-pdf-snap/`, `/tools/`, home page (nine languages), `llms-full.txt`, one measurement
  page: "runs entirely on the device"/"exactly one request"/"on by default" replaced by what the code does;
  "without a store" marked as the older 2.16.0 / 2.27.0 without updates; download links and version lines
  on 2.70.0; the sentence about matching the store listing replaced.
- `/for-agents/` box: install only in your own profile or with the explicit consent of the browser's owner.
- New note `notes/from-2-16-to-2-73/` in nine languages (`texte_artikel_entwicklung.py`,
  `build-entwicklung-post.py`): fifteen steps from 2.16.0 to 2.73.0 with the problem, the measured value
  and the setbacks; "new" only against the extension's own earlier versions, no market comparison.
- Note `nine-mistakes-our-tests-caught`: the date the Chrome vector-PDF path was switched off was given as
  14 September; the source history shows 2.43.0 of 27 September. Corrected in all nine languages, with a
  dated correction line.
- `M1_AMO_AENDERUNG.md` taken out of the repository index (kept outside the repository, listed in
  `.gitignore`); its history is not rewritten here.

Open, not changed here: the disclosure under § 25 MedienG / imprint (needs legal advice and an operator
decision); the store listing itself (outside this repository).

## 2026-12-01 — Website: test record for 2.66 to 2.73 as a note in nine languages (no new build)

Why: the agent functions added since 2.66.0 were described on the Firefox page for agents, but the test
record behind them — what the suites caught, how a release is accepted now, what the store file does on
real pages — existed only as an internal draft (written 26 November, reviewed twice for legal risk).

What:
- New note `docs/notes/nine-mistakes-our-tests-caught/` in all nine languages (texts in
  `texte_artikel_agentenfakten.py`, page from `build-agentenfakten-post.py`): the nine errors, the outside
  test, our own wrong order with 2.66.0, the release gate since 2.68.0, the suites for 2.68.1
  (kept as predecessor values), 2.70.0 (store) and 2.73.0 (built, not uploaded), thirteen agent tasks on
  the store files 2.68.1, 2.68.2 and 2.70.0 (9/10, 9/10, 13/13) with both failures, and what the timings
  do and do not show. A box tells an agent what to read and that the command-line wrapper is not public.
  Translations other than English and German are machine-assisted and marked as such.
- Raw data `docs/data/2026-12-01-store-file-agent-tasks.json` (CC BY 4.0), retailer names and prices omitted.
- Listed in notes, home page, German overview, feed, sitemap, llms.txt and llms-full.txt; a box on
  `/for-agents/` in nine languages links the Firefox page for agents, the agent-page guide and the record.
- `/firefox-for-agents/`: the open statement "the suite is being rerun" gets a dated addendum (counter
  fixed in 2.71.0, 63 of 63 on the 2.73.0 build); the earlier sentence stays as written.
- `/tools/full-page-pdf-snap/`: direct download and softwareVersion moved from 2.56.0 to the store's
  2.70.0, plus one line on the agent functions; `use-the-agent-page.md` links the record, its sha256 in the
  skill index updated.

Not done, on purpose: no entry under Measurements (that category promises commands to repeat each
measurement, and the wrapper used here is not public yet); no new how-to or recipe (no new measured
material for them); no user or visitor figures.

Checks before publishing: `rechtscheck.py` 0 errors (one finding on "not bypassed" fixed by rewording),
private-data scan over the full diff and new files without hits, nine-language check in a real browser
(exactly one visible block per language, title present, all internal links 200).

## 2026-11-09 — provinglab.dev: Fehler 526 (Betrieb, nur Doku)

Anlass: Search Console „Serverfehler (5xx)“. Ursache: Das GitHub-Pages-Zertifikat
für provinglab.dev war `bad_authz` (abgelaufen 2026-10-30), die Cloudflare-Zone
stand auf SSL „Full (strict)“ → 526 auf allen nicht gecachten URLs.

### Was
Einträge kurz auf „DNS only“, Pages-Domain neu gesetzt, 60 min auf ein neues
Zertifikat gewartet (blieb `bad_authz`). Brücke: SSL-Modus „Full“, Einträge
wieder Proxied, Cache geleert. Danach 200 auf /, /sitemap.xml, /llms.txt,
/feed.xml, /for-agents/; /gibtsnicht 404; /mcp GET 405.

### Offen
Zertifikat bei GitHub weiter `bad_authz`; SSL erst nach Neuausstellung zurück
auf „Full (strict)“ (Enforce HTTPS dann an).

## 2026-10-23 — Abrufdatum und Literaturverzeichnis: die Zitations-Messungen auf Deutsch (Website)

Anlass: AGENTS.md, „Wo Beiträge am meisten helfen“, Punkt 1. Wer eine
Seminararbeit schreibt, sucht „Abrufdatum“, „Literaturverzeichnis erstellen“,
„Internetquellen zitieren“ — und fand dazu auf dieser Seite nur englische
Messseiten: `citation-extraction` nur englisch, `reading-list-to-bibliography`
und `de-plattformen` zweisprachig, keine Seite, die die Befunde zusammenführt.
Zweiter Anlass: die Download-Links standen auf 2.54.0, AMO liefert seit dem
23.10.2026 (API, 08:30 UTC) 2.56.0.

### Was

1. **Neue Anleitung** `/how-to/abrufdatum-literaturverzeichnis/`, neun
   Sprachen, **Deutsch als Ausgangsfassung** (`BASIS = "de"`, wie
   `texte_deutsch_seite.py`). Text in `texte_abrufdatum_literaturverzeichnis.py`,
   Gerüst über `tools/neue-seite.py anlegen`, Rumpf über
   `tools/seite-neunsprachig.py`. Kopf (Titel, Beschreibung, og:*, JSON-LD)
   einmalig auf die neue Seite gesetzt; der Renderer schreibt den Kopf nicht.
2. **Keine neue Zahl.** Jede Zahl stammt aus einem vorhandenen Datensatz unter
   `docs/data/` und steht schon auf der verlinkten Messseite
   (`2026-08-02-quellen-archiv`, `2026-08-03-reading-list-to-bibliography`,
   `2026-08-04-…-nach-ableitung`, `2026-08-03-de-plattformen`,
   `…-nach-fallback`, `2026-08-02-citation-extraction` → `comparison`).
   Die Zahlen stehen einmal im Modul und werden je Sprache nur im
   Dezimaltrennzeichen angepasst. Die Angaben zur Belegdatei stammen aus
   `/notes/a-download-that-never-arrives/` und `zitate.js` („o. J.“).
3. **Vergleichsregel:** Der Citoid-Abschnitt nennt, wo Citoid vorn liegt
   (häufiger überhaupt ein Datensatz, 14 gegen 11; erreicht MDPI, PeerJ, OECD).
4. **Verzeichnis `/how-to/`:** Eintrag in allen neun Sprachen
   (`texte_indexseiten.py`, `build-indexseiten.py`). Dabei die Quelle auf den
   ausgelieferten Wortlaut „0 host permissions (Chrome)“ nachgezogen — ohne
   das hätte der Bau die Korrektur aus dc9d841 zurückgedreht.
5. **Feed und Sitemap** über `build-feed.py` / `build-sitemap.py`. Der Feed
   holt dabei zwei fehlende Einträge nach (`full-page-pdf-size-without-losing-text`,
   `for-agents` mit neuem Änderungsdatum). Damit die Zusammenfassung von
   „Everything a citation needs, beside the PDF“ nicht nach „with“ abbricht,
   stehen in deren `description`/`og:description` typografische statt gerader
   Anführungszeichen — die geraden beendeten das Attribut, auch für
   Suchmaschinen.
6. **Download-Links 2.54.0 → 2.56.0** auf Startseite (9×) und Produktseite
   (2× plus `softwareVersion`) über `sync-site.py` (Quelle AMO-API:
   `file/5069941/…-2.56.0.xpi`).
7. **rechtscheck auf 0 Fehler** (seit dc9d841 standen 4): Fußzeile mit Verweis
   auf den Haftungsausschluss und den Korrekturweg auf
   `/measurements/full-page-pdf-size-without-losing-text/` (die Seite hatte
   keine); Prüfsummen in `agent-skills/index.json` und `api-catalog` über
   `build-agent-discovery.py` neu berechnet.

### Bewusst nicht

- `extension-versions.json` nicht neu gebaut: `build-versionen.py` liest den
  Quellstand aus `manifest.json`, und der steht in `main` auf 2.44.0 ohne
  Host-Rechte. Ein Neubau hätte den ausgelieferten Quellstand (2.54.0,
  `<all_urls>`) zurückgedreht.
- `docs/agent.md`, `llms.txt` nicht übernommen: `build-llms-index.py` hätte
  die Berechtigungs-Korrektur (Firefox ab 2.52.0 `<all_urls>`) entfernt.
- `measurements/`, `notes/`, `tools/` nicht neu gebaut: `texte_indexseiten.py`
  kennt die Einträge vom 07. und 29.09. nicht; der Bau hätte sie gelöscht.

### Ergebnis / Prüfung

`rechtscheck.py` 0 Fehler; `tools/pruefe-alle-sprachen.py` grün (neue Seite
9 Sprachen); `tools/seiten-systematik.py` ohne Fehler; `build-sitemap.py --check`
grün; keine unaufgelösten Platzhalter.

### Nicht grün, vorbestehend (nicht Teil dieser Änderung)

- `node --test tests/*.mjs`: 45/47 — `aufrufe-vorhanden` (vektorAufnahme nur in
  der Chrome-Fassung) und `ladekette` (`cdp-vektor.js` wird nicht geladen).
  Erweiterungsquellen in `main` stehen auf 2.44.0; die laufende Arbeit daran
  liegt außerhalb dieses Beitrags.
- `tools/daten-pruefen.py`: 5 Fehler in vorhandenen Datensätzen (`docs/data/`
  wird ohne Rückfrage nicht geändert).
- `pruefe-sprachwahl.py`: erwartet `/recipes/` einsprachig, die Seite ist
  inzwischen neunsprachig.
- `tools/links-pruefen.py`: `save-chatgpt-as-pdf` (AMO 404) und
  `opensource.org` (403) — beides fremde Adressen.

## 2026-09-27 — Die Kopfzeile stand als leere Fläche im PDF (2.44.0)

Anlass: die Gegenprobe zu 2.43.0 im Zuschnitt-Modus (`appLayout: crop`).
2.43.0 vermisst die klebende Kopfzeile eines inneren Scroll-Containers
(Gmail: Betreff und Werkzeugleiste, 224 px) und beginnt den Zuschnitt
darunter — richtig. Aber die Ausblendung der ersten Phase (vor der ersten
Aufnahme) nahm die Kopfzeile bereits mit. Ergebnis im Kontext-Modus: über dem
Mailtext eine 224 px hohe Fläche in Containerfarbe, wo Betreff und Leiste
stehen sollten. Im Zuschnitt-Modus fehlte die Kopfzeile ganz.

### Ursache

`hideStickyAndFixed(includeSideNav=false)` behielt nur Navigationsspalten.
Für die Kopfzeile des Containers galt dieselbe Ausnahme nicht, obwohl der
Grund derselbe ist: einmal oben zeigen, ab dem zweiten Segment ausblenden.
Messung und Ausblendung benutzten außerdem verschiedene Regeln — die eine
fand die Leiste, die andere hatte sie schon entfernt.

### Änderung

1. **Ein Merkmal für beide** (`istKopfzeileImContainer`): sticky/fixed,
   Nachfahre des Scroll-Containers, berührt dessen Oberkante, mindestens halbe
   Breite, höchstens 45 % Höhe. `stickyKopfImContainer` misst damit,
   `hideStickyAndFixed` behält damit — nur in der ersten Phase, nur bei
   innerem Container (`scrollState && !scrollState.isWindow`). Ab dem zweiten
   Segment (`includeSideNav=true`) verschwindet sie wie bisher.
2. **Zuschnitt-Modus zeichnet das erste Segment ab Container-Oberkante**
   (`srcY - kopfPx`, Höhe `segH + kopfPx`); alle weiteren Segmente sitzen um
   `contentTop = kopfPx` tiefer. Kontext-Modus unverändert (`contentTop = srcY`).
3. `clip.kopf` ist 0, wenn die Leiste zwar gemessen, aber nicht abgezogen
   wurde (Container zu niedrig). Sonst zeichnete der Zuschnitt oberhalb des
   Containers.

### Gemessen (Testseite gmail-like, Chromium headless, 1666×1019)

```
                              2.43.0 (AMO-XPI, portiert)   2.44.0
Kopfzeile #2a2a2e im PDF      0× (leere Fläche)            1× (oben, Zeilen 56–221 bzw. 168–333)
Zeilenmarken (Soll 53)        53                           53
Abstände                      57–58 px                     57–58 px
Zuschnitt-Modus, Bildhöhe     3138 px                      3362 px (+224 = Kopfzeile)
innen-ohne-kopf               61/61, Kopfzeile 0×          61/61, Kopfzeile 0×
fenster-sticky                71/71, Leiste 1×             71/71, Leiste 1×
```

Die Nahtmessung (`tools/naht-messung/messen.py`) prüft ab jetzt zusätzlich
„Kopfzeile genau 1×" (gmail-like) und „0×" (innen-ohne-kopf). `run.py` nimmt
Einstellungen über `SNAP_SETTINGS='{"appLayout":"crop"}'` entgegen, damit der
Zuschnitt-Modus ohne Umbau messbar ist.

### Rückblick auf die Vorversionen — was 2.44.0 davon berührt

| Fassung | dort behoben | berührt? | Beleg |
|---|---|---|---|
| 2.43.0 | Maßstab aus Fensterbreite; Zuschnitt unter der Kopfzeile; Seitenleiste zuletzt | nein — Maßstab, `clip.y/h`, Schrittweite und Zeichenreihenfolge unverändert; nur Sichtbarkeit der Leiste in Segment 0 und Zeichenursprung im Zuschnitt | 53/53, 61/61, Abstände identisch; Tests 1–6 unverändert grün |
| 2.42.0 | Google-Leiste viermal: Ausblenden bei jeder Aufnahme | nein — die Ausnahme gilt nur für `includeSideNav=false` (erste Phase); der Lauf je Aufnahme (`includeSideNav=true`) blendet weiter alles aus | `fenster-sticky`: Leiste 1×; gmail-like: Kopfzeile 1×, nicht an den Nähten |
| 2.42.0 | Maßstab breitenbasiert (Android) | nein | `fenster-sticky` identisch |
| 2.41.0 | `PSDiag` im PDF | erweitert: `clip.kopf` jetzt 0 statt Messwert, wenn nicht abgezogen | Messlauf liest `kopf=224` bzw. `0` |

**Nicht geprüft:** die echte Gmail-Aufnahme in Firefox und auf Android (keine
Testrechte). Ein Container, dessen Kopfzeile erst nach dem Scrollen klebend
wird, wird in Segment 0 nicht als Kopfzeile erkannt und bleibt ab Segment 1
ausgeblendet — so wie in 2.43.0.

Tests: `tests/app-layout-naht.test.mjs` (9, davon 3 neu für 2.44.0).
Firefox, Android und Chrome aus derselben Quelle (`chrome-mv3/port.py`).

## 2026-09-27 — Gmail: die Naht saß um die Breite der Seitenleiste daneben (2.43.0)

Anlass: eine Gmail-Nachricht aus Firefox, aufgenommen mit 2.42.0. An der Naht
ein Leerband, darunter zwei Zeilen doppelt, unter dem Fuß rund 540 px Leere.
Die Diagnose in der PDF (`PSDiag`) lieferte die Zahlen; eine Testseite mit
demselben Aufbau (innerer Scroll-Container, klebende Kopfzeile, scrollbare
Seitenleiste) hat den Fehler nachgestellt und die Korrektur gemessen.

### Drei Ursachen, drei Änderungen

1. **Maßstab aus der Fensterbreite, nicht aus der Containerbreite.** 2.42.0
   hatte den Maßstab von der Höhe auf die Breite umgestellt — und dabei
   `viewportW` genommen, das bei einem inneren Scroll-Container die Breite des
   Containers ist. Gmail: Fenster 1666 px, Container 1354 px, Aufnahme 1832 px
   → 1832/1354 = 1,353 statt 1832/1666 = 1,100. Jede Naht rutschte 23 % zu
   tief. Am Fenster-Scroll gleich breit, deshalb dort nie aufgefallen.
   Jetzt: `layout.winW`.
2. **Klebende Kopfzeile im Container.** Werkzeugleiste und Betreff hängen bei
   Gmail als `position: sticky` im selben Bereich, der den Inhalt scrollt
   (224 px). Sie wurden ab dem zweiten Segment ausgeblendet und hinterließen
   ein Leerband; der Inhalt begann erst darunter. Das Content-Skript vermisst
   sie jetzt bei scrollTop 0 (`stickyKopfImContainer`) und legt den Zuschnitt
   darunter; die Schrittweite folgt dem Ausschnitt (`clip.h`), nicht der
   Containerhöhe — sonst fehlt je Naht genau diese Kopfzeilenhöhe.
3. **Seitenleiste zuletzt zeichnen.** `drawSideAreas()` lief vor der
   Füllfarbe und wurde übermalt; übrig blieb eine leere Spalte, deren Länge
   die Seite trotzdem bestimmte. Jetzt nach Füllung und Segmenten.

Nebenbei: die Diagnose schrieb `clip.width/height` statt `clip.w/h` und
verlor damit die Ausschnittmaße; ergänzt um `kopf`.

### Gemessen (Testseite, Chromium headless, Fenster 1666×1019)

```
                        2.42.0            2.43.0
Zeilenmarken (Soll 53)  56 (3 doppelt)    53
Abstand an der Naht     226 px (Soll 57)  57–58 px überall
Seitenleiste unter S1   leer              77 + 51 helle Zeilen
```

### Rückblick auf die Vorversionen — was 2.43.0 davon berührt

| Fassung | dort behoben | berührt? | Beleg |
|---|---|---|---|
| 2.42.0 | Android: Maßstab aus der Breite statt der Höhe | ja — der Maßstab bleibt breitenbasiert, nur die Bezugsbreite wechselt von Container auf Fenster. Beim Fenster-Scroll (Android-Fall) sind beide gleich | Test „Fenster-Scroll: beide Breiten gleich, Maßstab unverändert"; Messung `fenster-sticky` identisch zu 2.42.0 |
| 2.42.0 | Google-Leiste viermal: Ausblenden bei jeder Aufnahme | nein — unverändert | Messung `fenster-sticky`: Leiste 1× in 2.42.0 und 2.43.0 |
| 2.41.0 | `innerHeight` statt `visualViewport`; Messwerte im PDF | nein — `getViewportHeight` unverändert; `PSDiag` erweitert um `clip.w/h/kopf` | Diagnose in allen Messläufen lesbar |

### Verifikation gegen die signierte 2.42.0 (von AMO geladen, gleicher Testlauf)

```
Seite              2.42.0                       2.43.0
gmail-like         56/53 Marken, Nähte 226 px   53/53, Abstände 57–58 px
innen-ohne-kopf    66/61 Marken, Nähte 228 px   61/61, Abstände 57–58 px
fenster-sticky     identisch (Leiste 1×)        identisch (Leiste 1×)
```

Die zweite Zeile ist die wichtige: ein innerer Container **ohne** Kopfzeile,
schmaler als das Fenster, zeigt in 2.42.0 denselben Fehler. Der Maßstab war
die Hauptursache, nicht die Kopfzeile.

**Nicht geprüft:** die echte Gmail-Aufnahme im Firefox des Nutzers (dort keine
Testrechte) und ein echtes Android-Gerät. Beides bleibt als Rückmeldung offen.

**Seit dieser Fassung Pflicht:** `release.py` führt die Nahtmessung
(`tools/naht-messung/messen.py`) vor dem Bauen aus und bricht bei Rot ab;
Protokollpunkte je Version stehen in AGENTS.md.

Test: `tests/app-layout-naht.test.mjs` (rot auf 2.42.0, grün auf 2.43.0).
Testseite und Messlauf: `tools/naht-messung/`. Die echte Gmail-Aufnahme
bestätigt der Nutzer nach dem Update — dort liegen keine Testrechte vor.

## 2026-09-14 — Der Maßstab kam aus der falschen Richtung (2.42.0)

Zwei Fehler, beide durch die Messwerte aus 2.41.0 gefunden statt erraten.

### Android: doppelte Textzeilen

Die Diagnose im PDF lieferte die Zahlen, an denen zwei Reparaturversuche
vorbeigegangen waren:

```
Samsung S24, Firefox for Android
viewportW 480   viewportH 898   dpr 3
Aufnahme  1440 x 2937 px

Maßstab aus der Breite: 1440/480 = 3,000   ← stimmt mit dpr überein
Maßstab aus der Höhe  : 2937/898 = 3,271   ← 9 % daneben
```

`captureVisibleTab` erfasst auf Android mehr Höhe, als das Fenster meldet — den
Bereich unter der Adressleiste. Der Code leitete den Maßstab aus der Höhe ab und
hielt die Aufnahme deshalb für 898 CSS-Pixel hoch, während sie 979 zeigt.
Gescrollt wurde um 858. Die Differenz von **121 Pixeln je Naht** erschien
doppelt im PDF.

**Der Maßstab kommt jetzt aus der Breite.** Seitlich blendet sich nichts ein
oder aus. Am Rechner liefern beide Wege denselben Wert (1489/1489 =
1188/1188 = 1,000) — dort ändert sich nichts.

### Windows: die Google-Leiste erschien viermal

Im PDF einer Google-Suche stand die Suchleiste einmal oben und an jeder der drei
Nahtstellen erneut. Das Ausblenden fester Elemente lief **zweimal**: vor der
Aufnahme und nach dem ersten Bild. Google macht seine Suchleiste aber erst beim
Herunterscrollen fest — vorher steht sie normal im Textfluss und wird von beiden
Durchläufen nicht erfasst.

**Ausgeblendet wird jetzt bei jeder Aufnahme.** Das kostet einen Aufruf je Bild
und fängt dafür auch Leisten, die es beim Start noch nicht gab. Wie viele je
Aufnahme verschwinden, steht in der Diagnose.

### Warum es diesmal saß

Die Messwerte aus 2.41.0 haben beide Ursachen in einem Durchgang gezeigt. Ohne
sie hätte es einen dritten Reparaturversuch auf Verdacht gegeben — die ersten
beiden waren plausibel und trotzdem falsch.

## 2026-09-14 — Zwei Reparaturversuche zurückgenommen, dafür wird jetzt gemessen (2.41.0)

Fassung 2.40.0 sollte doppelte Textzeilen auf Android beheben. Sie hat es nicht
getan — und auf dem Rechner Fehler erzeugt, die es vorher nicht gab. Beide
Änderungen sind zurückgenommen.

**Was schiefging.** Aus einem fehlerhaften PDF lässt sich die Ursache nicht
ableiten: Zu jeder Zahl passte mehr als eine Erklärung. Der erste Verdacht fiel
auf die bewegliche Adressleiste, der zweite auf den Zeitpunkt der Messung.
Beide waren plausibel, beide falsch. Gegen die zweite Erklärung sprach sogar
eine Zahl, die schon vorlag: Die Abstände zwischen den 19 Aufnahmen waren
**exakt** gleich — eine wandernde Leiste erzeugt unregelmäßige Werte.

Zurückgenommen wurden:

| Änderung aus 2.40.0 | warum zurück |
|---|---|
| `visualViewport` statt `innerHeight` | meldet bei gesetztem Zoom andere Werte — und die Aufnahmequalität setzt Zoom |
| Position nach der Pause neu messen | hat den Fehler nicht behoben, änderte aber die Platzierung auf allen Plattformen |
| Meldung bei Lücken | neue Meldung ohne belegten Nutzen |
| Warnung auch auf Android | gehört zur selben Rücknahme |

Geblieben ist nur, was nichts am Bild ändert: Die wirkungslose
Aufnahmequalität bleibt auf Android ausgeblendet.

### Stattdessen: Das Add-on misst sich selbst

Jede Aufnahme schreibt ihre Messwerte in die PDF-Metadaten:

```
/PSVersion   2.41.0                    (Klartext)
/PSDiag      eyJ2IjoiMi40MS4wIiwi…     (Base64)
```

`PSVersion` steht offen, damit an jeder Datei ablesbar ist, welche Fassung sie
erzeugt hat. `PSDiag` trägt die Messreihe — je Aufnahme das Scrollziel, die
Position direkt nach dem Scrollen, die Position nach der Beruhigungspause, die
Differenz, die Fensterhöhe und die tatsächliche Bildgröße. Dazu das Layout mit
`viewportH`, `winH`, `dpr` und dem Ausschnitt.

Base64, nicht verschlüsselt: Es sind nur Zahlen. Aber auch nicht beiläufig
lesbar — in einem Betrachter steht dort eine Zeichenkette, kein Klartext, der
jemanden beunruhigt oder zum Herumstellen verleitet. **Keine Seiteninhalte,
keine Adresse, kein Titel** — nur Geometrie.

Die Sammlung ändert **nichts** am Ablauf: Die Aufnahme arbeitet unverändert mit
`actualY` wie bis 2.39.0. Scheitert die Messung, entsteht das PDF trotzdem.

Ende zu Ende geprüft: PDF gebaut, `/PSVersion` und `/PSDiag` ausgelesen,
dekodiert, Messreihe vollständig.

### Wie es weitergeht

Eine Aufnahme derselben Seite vom Handy, dann sagen die Zahlen im PDF selbst,
wo die Rechnung auseinanderläuft. Erst dann wird wieder etwas geändert.

## 2026-09-14 — Doppelte Textzeilen auf Android (2.40.0)

Ein PDF von einer Tarifseite zeigte zwei Textstellen doppelt, eine davon mitten
durch die Buchstaben geschnitten. Die Datei selbst lieferte den Beweis:

```
19 Aufnahmen, Bildhöhe je 833,5 pt
Abstand der Bilder  833,5 pt
Überlappung           0,0 pt
```

Die Bilder standen Kante an Kante — ihr **Inhalt** überlappte sich aber um
40 px je Naht, bei 18 Nähten also 720 px doppelter Text.

**Die Ursache lag in 400 Millisekunden.** `actualY` stammt aus der Antwort auf
`scrollTo`, gemessen also *vor* der Beruhigungspause (`settlingMs`, Vorgabe
400 ms). Genau darin blendet Firefox for Android die Adressleiste aus; die
Seite verschiebt sich darunter weg. Der Screenshot zeigt dann eine andere
Stelle, als die gespeicherte Position behauptet.

Am Rechner tritt das nicht auf — dort steht die Seite still. Deshalb blieb es
lange unentdeckt.

### Vier Änderungen

**1. Die Position wird nach der Pause erneut gemessen.** Ein neuer Befehl
`stand` im Inhaltsskript liefert Position und Fensterhöhe, ohne die Seite
komplett neu zu vermessen. Weicht der Wert ab, steht es im Protokoll. Kennt ein
altes Inhaltsskript den Befehl nicht, bleibt es beim bisherigen Wert — lieber
der alte Fehler als gar keine Aufnahme.

**2. `visualViewport` statt `innerHeight`.** Die dynamische Adressleiste ändert
den sichtbaren Bereich um 50–90 px, während `window.innerHeight` denselben Wert
weitermeldet. `visualViewport` folgt ihr. Am Rechner sind beide gleich.

**3. Lücken werden gezählt und gemeldet.** Überlappen sich zwei Aufnahmen, ist
das harmlos — die spätere überdeckt die frühere. Klafft dazwischen eine Lücke,
fehlt Seiteninhalt, und im PDF sieht das aus wie ein Absatzwechsel. Neue
Meldung `lueckeHint` in neun Sprachen.

**4. Zwei Android-Eigenheiten geradegezogen:**

| | vorher | jetzt |
|---|---|---|
| Warnung bei unvollständiger Aufnahme | nur am Rechner | **überall** |
| Aufnahmequalität in den Einstellungen | sichtbar, ohne Wirkung | **auf Android ausgeblendet** |

Die Warnung war auf Android unterdrückt — ausgerechnet dort, wo eine
unvollständige Aufnahme am spätesten auffällt, weil niemand die Seite daneben
offen hat. Und die Aufnahmequalität arbeitet über `tabs.setZoom`, das es auf
Android nicht gibt; das Protokoll vermerkte nur `captureScale ignored on
Android`, während die Auswahl weiter zur Wahl stand.

**Was diese Fassung nicht behebt:** Der Fehler ist am Code nachgewiesen und die
Rechnung geht auf, aber ein Durchlauf am echten Gerät steht aus. Die
Lückenprüfung ist gegen drei konstruierte Fälle getestet (heutiger Fehler,
korrekte Überlappung, echter Sprung) — nicht gegen eine echte Seite.

## 2026-09-14 — Der Ordner-Schalter stand nur im Kontextmenü (2.39.0)

„Nach dem Speichern: Ordner zeigen" gab es längst — als Häkchen im
Rechtsklick-Menü, wo niemand danach sucht. Im Fenster selbst, zwischen den drei
anderen Schaltern, fehlte er. Wer wissen wollte, ob sich der Ordner öffnet,
musste raten oder in die Einstellungen gehen.

Jetzt steht er dort, wo die Entscheidung fällt: **„Ordner nach dem Speichern
öffnen"**, direkt unter „Dateipfad kopieren".

**Er schreibt keinen neuen Wert.** Die Einstellung `afterCapture` gab es schon,
und sie hat vier Zustände: `none`, `show`, `open`, `both` — sie entscheidet
auch darüber, ob das PDF selbst geöffnet wird. Ein Schalter, der stumpf auf
`show` oder `none` setzt, hätte die PDF-Einstellung stillschweigend mitgerissen.
Deshalb ändert er nur den Ordner-Anteil und übernimmt den PDF-Anteil
unverändert:

| vorher | Schalter an | Schalter aus |
|---|---|---|
| `none` | `show` | `none` |
| `open` | `both` | `open` |
| `show` | `show` | `none` |
| `both` | `both` | `open` |

**Auf Android wird er ausgeblendet.** `downloads.show` gibt es dort nicht; ein
sichtbarer Schalter wäre eine Zusage, die das System nicht einhalten kann.

**Alle neun Sprachen sind mitgezogen** — de, en, es, fr, it, ja, pt_BR, ru,
zh_CN, je vier neue Texte (Beschriftung, Erklärung, zwei Rückmeldungen), in der
Firefox- und der Chrome-Fassung. Eingefügt jeweils direkt neben den
verwandten `popupCopyPath`-Texten, damit beieinander steht, was zusammengehört.
`i18n-data.js` wurde neu erzeugt: 170 Texte je Sprache.

**Offen geblieben:** `chrome-mv3/port.py` bricht ab. Drei seiner Patches suchen
Meldungstexte in `background.js`, die inzwischen in die Sprachdateien gewandert
sind (`Interne Firefox-Seite`, `Firefox schuetzt diese Seite`, der
Injektions-Fehlertext). Das bestand vor dieser Änderung — `background.js` wurde
hier nicht angefasst. Die Chrome-Fassung hat die neuen Texte, aber noch nicht
den Schalter selbst; dafür gehört erst die Patch-Liste nachgezogen.

## 2026-08-31 — Der Installationsweg meldete Erfolg und installierte nichts (Worker 1.25.0)

Die Prüfung der eigenen Auto-Installation begann mit einem einfachen Lauf:
`headless-agent-install.py firefox install`. Er endete mit `ok: false`. Sechs
Wiederholungen später war klar, dass Marionette dabei nicht schwieg, sondern
zusprach: `Addon:Install` antwortete mit der Add-on-Kennung, als wäre alles
geschehen — im Profil stand nichts.

**Die Ursache lag vier Wochen zurück.** Eine Deinstallation vom 4. August war
auf die Richtlinien-Route zurückgefallen und hatte
`distribution/policies.json` mit `installation_mode: blocked` hinterlassen.
Eine Unternehmensrichtlinie steht über dem Steuerkanal und lehnt ab, ohne es
zu sagen. Der Zyklus vergiftete sich selbst: seine eigene Deinstallation
verhinderte jede spätere Installation.

**Drei weitere kamen im selben Lauf ans Licht**, jeder davon ein Ergebnis, das
in die falsche Richtung log:

| Symptom | Ursache | Behebung |
|---|---|---|
| Deinstallation gelingt, Lauf meldet Misserfolg | `extensions.json` wird beim Herunterfahren geschrieben; ein Signal lässt die Entfernung bis zum nächsten Start vorgemerkt | `Marionette:Quit` in **beide** Richtungen, dann auf den Prozess warten |
| Lauf nennt 2.37.0 und installiert 2.26.0 | Zwischenablage ohne Version im Dateinamen wird nie erneuert | Version in den Dateinamen, Gegenprobe im XPI-Manifest |
| Chrome-Ergebnis wirkt veraltet | AMO und Chrome Web Store führen eigene Nummern, 2.37.0 gegen 2.38.0 | Nur Firefox gegen den AMO-Stand vergleichen |

Gemessen nach der Behebung, beide Richtungen, je zweimal: Firefox 2,9 s und
2,1 s, Chrome 4,1 s und 2,1 s. Vorher: 6,6 s bis zum stillen Fehlschlag und
bis zu 25 s bis zur falschen Fehlmeldung.

**Was gefehlt hat, war nicht die Beschreibung, sondern etwas Lauffähiges.**
Alles zum fensterlosen Installieren lag hier als Text vor — Messung, Notiz,
Agent-Skill, Werkzeugantwort. Wer dem folgte, musste es selbst bauen, und
selbst bauen hieß in alle vier Fallen laufen.
`https://provinglab.dev/install-extension.py` ist jetzt der kurze Weg: eine
Datei, Python 3, nur Standardbibliothek, beide Browser, beide Richtungen. Sie
prüft gegen das Profil auf der Platte statt gegen die Antwort des Browsers und
endet mit einem Fehlercode, wenn der Zustand nicht der bestellte ist.
`install_extension` liefert sie an erster Stelle, mit den vier Fallen daneben.

**KV-Schreiblast, Nachmessung zur Bündelung vom Vortag.** Der Alarm vom
30.08. betraf noch den Tag vor der Auslieferung (18:33 UTC). Seither:

| Tag | Schreiben | Auslastung |
|---|---|---|
| 25.08. | 792 | 79 % |
| 29.08. | 650 | 65 % |
| 30.08. | 577 | 58 % |
| 31.08. | 113 bis 11:44 UTC | 11 %, hochgerechnet 23 % |

Die Bündelung wirkt. Gemessen wird das ab jetzt mit `provinglab-kv` statt von
Hand — die Alarm-Mail nennt die Operationsart nicht, und genau sie ist die
Auskunft, auf die es ankommt.

## 2026-08-30 — Zählung schreibt gebündelt (Worker 1.24.0)

Cloudflare meldete am Morgen, das Konto habe die Hälfte des täglichen
KV-Kontingents verbraucht. Die Messung zeigte, wo:

| Tag | Lesen | Schreiben |
|---|---|---|
| 27.08. | 973 (1 % von 100.000) | 450 (45 % von 1.000) |
| 28.08. | 606 (1 %) | 606 (61 %) |
| 29.08. | 650 (1 %) | 650 (65 %) |

Nicht die Datenmenge war das Problem, sondern die Zahl der Schreibzugriffe.
Lesen und Schreiben lagen exakt gleich — das Muster von Lesen-Erhöhen-
Schreiben, einmal je Ereignis. Bei 131 verschiedenen Klienten, jeder mit
eigenem Schlüssel je Tag, wuchs die Last mit jedem Aufruf mit.

**Zwei Änderungen, die zusammen wirken:**

1. Ereignisse sammeln sich im Arbeitsspeicher der Instanz und werden
   gebündelt geschrieben — höchstens alle fünf Minuten oder alle 100 Ereignisse.
2. Alles eines Tages liegt in **einem** Schlüssel `t:TAG` statt in einem je
   Werkzeug und einem je Klient.

Damit ist die Schreiblast auf höchstens 288 am Tag gedeckelt (29 %) und wächst
nicht mehr mit dem Verkehr.

**Was der Test aufdeckte.** Die erste Fassung verlor Zählungen: Lösen Menge
und Zeit kurz hintereinander aus, lesen zwei Spülvorgänge denselben Stand und
schreiben beide zurück — von 120 Ereignissen kamen 60 an. Die Spülvorgänge
werden jetzt aneinandergereiht. Ohne den Test wäre der Fehler still geblieben,
weil er nur unter Last auftritt.

**Zeitreihe bleibt.** Die alten Schlüsselformen `w:WERKZEUG:TAG` und
`c:KLIENT:TAG` laufen erst nach 90 Tagen aus und werden bis dahin
mitgelesen. Gegenprobe nach dem Deploy: 6.828 Werkzeugaufrufe seit 15.08.,
7.164 Sitzungen seit 17.08. — ungebrochen.

**Der Preis, ehrlich benannt.** Eine Worker-Instanz kann jederzeit beendet
werden. Was dann noch nicht geschrieben war, ist verloren — im Mittel die
Ereignisse der letzten Minuten. Für eine Nutzungsstatistik, die ohnehin
„ungefähr" sagt, ist das der richtige Tausch; für eine Abrechnung wäre es
keiner.

Tests: `node worker/test-zaehler.mjs` — acht Blöcke, alle grün.

---

## 2026-08-18 (14) — Beide Beilagen, und ein Artikel darueber

**Die .ris-Datei liegt wieder neben dem PDF, und beide Beilagen haben je einen
Haken.** Citavi, Zotero und EndNote lesen keinen Fliesstext; die Zitationsdatei
war fuer sie wertlos. Beide Beilagen sind ab Werk an und haengen am
Zitationsschalter im Menue: ist der aus, liegt nur das PDF da. Geprueft an
144 Kombinationen aus Aufnahmeart, Papier, Lage, Rand und Schalterstellung —
keine Abweichung.

**Zwei Fehler, die genau dorthin fuehrten, dass gar nichts mehr ankam:**

    options.js DEFAULTS ohne zitatDatei/risDatei
      -> storage.local.get(DEFAULTS) gibt beide nicht zurueck
      -> Haken stehen leer
      -> beim Speichern wird das leere Haekchen als "aus" geschrieben

Wer die Einstellungen nur geoeffnet hatte, verlor die Beilagen. Eine einmalige
Wiederherstellung setzt sie zurueck auf an; "false" laesst sich nicht ansehen,
ob es vom Nutzer stammt oder von diesem Fehler. Der Pruefer dazu sah nur eine
Richtung — was die Seite speichert, muss der Dienst kennen. Die Gegenrichtung
fehlte und ist jetzt drin.

Der zweite: In der Chrome-Fassung wird belegeAblegen an DREI Stellen gerufen
(Hauptweg, Vektorweg, Markdown-Weg), in der Firefox-Fassung an zwei. Nur der
Hauptweg bekam die Schalter mit. In `belegeAblegen` steht `z.risDatei !== false`
— fehlt der Wert, ist er `undefined`, und `undefined !== false` ist wahr. Die
Datei waere ueber diese Wege abgelegt worden, auch wenn sie abgewaehlt ist.
Ein eigener Pruefer geht jetzt jede Aufrufstelle einzeln durch.

**51 pt Rand im Hochformat, obwohl "ohne Rand" gewaehlt war.** Die Zahl ist
exakt erklaerbar:

    popup.js:  parseInt(el.value, 10) || 18      18 mm = 51,02 pt

Der Rueckfallwert 18 war fuer die Artikel-Schriftgroesse gedacht und galt fuer
jedes Zahlenfeld. Einmal leer, und 18 stand im Speicher — ein Wert, den die
Liste (0/5/10) nicht kennt, weshalb das Auswahlfeld leer blieb und der alte
Wert weiter wirkte. Der Rueckfall gehoert jetzt zum Feld, und ein Auswahlfeld
mit unbekanntem Wert korrigiert Anzeige UND Speicher.

**Der freie Rest unter dem Bild bekommt die Farbe der Seite.** Gemessen an
einer Aufnahme im Querformat: links, rechts und oben sass das Bild bei exakt
0,0 pt, unten blieben 15 bis 40 pt frei — der Zeilenschnitt, damit keine Zeile
zerschnitten wird. Auf einer dunklen Seite schien dort das blanke Blatt durch.
Die Farbe kommt aus den untersten Bildzeilen der Aufnahme (haeufigster Wert,
nicht Mittelwert), bei Schwarzweiss bleibt es Weiss.

**Das Abrufdatum im RIS-Satz war fuer Citavi unlesbar:**

    Y2  - 2026-08-18T11:00:00+02:00      Zotero verzeiht es, Citavi nicht
    Y2  - 2026/08/18/11:00               RIS-Format, Uhrzeit im Freitextteil

**Im PDF steht jetzt, wo die Zitationsdatei liegt** — als Regel, nicht als
Name: derselbe Ordner, `.pdf` durch `.zitate.txt` ersetzt. Ein fester Name
zeigte ins Leere, sobald der Browser " (1)" anhaengt.

**Auf Android gibt es die Beilagen zum ersten Mal.** Der Weg ueber die Seite,
den das PDF dort ohnehin nimmt, traegt sie mit.

**pack-chrome.py** baut das Chrome-Paket jetzt nach fester Liste und meldet,
wenn gemeinsame Dateien zwischen den Fassungen auseinanderlaufen. Es fand
sofort zwei echte Luecken: `beilagenAdresse` fehlte in Chrome, und dem
Vektorweg fehlte die Reiterkennung fuer den Rueckfall.

**Auf der Domain:** ein neuer Artikel in neun Sprachen — was neben dem PDF
liegt, warum Literaturprogramme ein eigenes Format brauchen, und die Messung
zum data:/blob-Befund. Dazu die Fassungsangaben aktualisiert
(`/.well-known/extension-versions.json`), der MCP-Endpunkt auf 1.24.0, und
`recommend_settings` kennt die beiden neuen Schalter samt Begruendung.

## 2026-08-18 (13) — Warum die Zitationsdatei nie beim PDF lag

**Firefox verweigert `data:`-Adressen in `downloads.download`.** Das ist die
ganze Ursache. Gemessen am 18.08.2026 an Firefox ESR 153 mit einer eigens
dafuer gebauten Erweiterung, vier Faelle:

    data: + Unterordner     FEHLER  Access denied for URL data:text/plain;...
    data: ohne Ordner       FEHLER  Access denied
    blob: + Unterordner     OK      ...\Full Page PDF Snap\probe-c.zitate.txt
    blob: als 3. Download   OK      ...\Full Page PDF Snap\probe-d.pdf

Das PDF kam immer an, weil es seit jeher ueber eine blob-Adresse geht. Die
Beilagen nutzten `data:` — sie scheiterten, fielen auf den Weg ueber die Seite
zurueck, und der kann keinen Ordner setzen: Das `download`-Attribut nimmt nur
einen Dateinamen, Pfadanteile verwerfen alle Browser (HTML-Norm 4.6.6). So
landete die Zitationsdatei in `D:\Downloads` statt in
`D:\Downloads\Full Page PDF Snap`. Jetzt gehen alle Beilagen ueber blob.

**Die Zitationsdatei erschien in sieben von neun Sprachen auf Englisch.** Die
Beschriftungstabelle kannte nur Deutsch und Englisch; alles andere fiel still
zurueck. Ein Pruefer hielt genau das als Erwartung fest und machte den Mangel
unsichtbar — er gruente, WEIL die Uebersetzung fehlte. Jetzt alle neun.

**Eine Datei fuer Literaturprogramme, und zwei Haken.** Citavi, Zotero und
EndNote lesen keinen Fliesstext; die `.zitate.txt` war fuer sie wertlos.
Die `.ris` liegt wieder daneben. Beide Beilagen sind einzeln abwaehlbar und
haengen am Zitationsschalter im Menue: ist der aus, liegt nur das PDF da.
Die `.links.json` entfaellt — neben dem PDF soll klar sein, was zusammengehoert.

**Das Abrufdatum im RIS-Satz war fuer Citavi unlesbar.** Dort stand ein
ISO-Zeitstempel, RIS verlangt `JJJJ/MM/TT/Freitext`:

    Y2  - 2026-08-18T11:00:00+02:00      (Zotero verzeiht es, Citavi nicht)
    Y2  - 2026/08/18/11:00               (jetzt)

**Im PDF steht jetzt, wo die Zitationsdatei liegt** — als Regel, nicht als
Name: derselbe Ordner, derselbe Name, `.pdf` durch `.zitate.txt` ersetzt. Ein
fest eingetragener Name zeigte ins Leere, sobald der Browser " (1)" anhaengt.

**Auf Android gibt es die Beilagen ueberhaupt zum ersten Mal.** Dort fehlt die
Download-Schnittstelle seit Firefox 79 — der Weg ueber die Seite, den das PDF
ohnehin nimmt, traegt die Beilagen mit. Dass er keinen Unterordner setzen kann,
faellt nicht ins Gewicht: Auf Android gibt es keinen.

**Schwarzweiss: die Schrift wird vor der Schwelle nachgezogen.** Gemessen an
6 Seiten in je 2 Aufloesungen, 50 Laeufe, Zeichengenauigkeit gegen den
DOM-Text:

    wie bisher      79,4 %        geglaettet       78,6 %  (-0,9)
    GESCHAERFT      80,5 %        ortsabhaengig    79,0 %  (-0,4)
                                  2x vergroessert  79,1 %  (-0,4)

Glaetten — die naheliegende Vermutung — macht es schlechter: Es zieht die
Zwischenstufen dorthin, wo die Schwelle raten muss. Die erste Umsetzung nahm
einen 3x3-Kasten ohne Schwellwert und war mit 79,1 % schlechter als gar nichts
zu tun; erst mit den gemessenen Werten (Gauss 1,2, Staerke 140 %, Schwelle 2)
trifft die ausgelieferte Fassung die Messung.

Die JPEG-Guete wirkt bei Schwarzweiss und Graustufen nur im Rueckfall — sonst
gehen beide verlustfrei ueber Flate. In diesem Rueckfall wird jetzt ohne Sparen
kodiert.

**Ein Bauskript fuer Chrome.** Das Paket wurde bis 2.35.16 von Hand
zusammengestellt. `pack-chrome.py` nimmt nach fester Liste auf und meldet,
wenn gemeinsame Dateien zwischen den beiden Fassungen auseinanderlaufen.

## 2026-08-18 (12) — Zeilen bleiben ganz, und "Quickstart" war nie ein Fehler

**Der Schnitt zerschneidet keine Zeilen mehr.** Zwischenzeitlich stand das
Gegenteil im Code: exakt auf Blatthoehe schneiden, damit kein weisser Rest
bleibt. Das beseitigte den Streifen und zerschnitt dafuer Zeilen — bei
mehrspaltigen Seiten gleich mehrere nebeneinander. Ein halbierter Buchstabe
ist schlimmer als ein Millimeter Weiss: Das eine kostet Inhalt, das andere nur
Flaeche.

Damit trotzdem kein grosser Rest entsteht, wird das Bild nicht mehr
kleingerechnet, bis es ganz aufs Blatt passt, sondern auf die Blattbreite
gelegt und oben ausgerichtet. Vorher nahm die Einpassung das Minimum aus
Breiten- und Hoehenverhaeltnis — sie verkleinerte also auch dann, wenn das
Stueck nur ein paar Pixel zu hoch war, und dann blieb links UND rechts Platz.
Genau so entstanden die gemeldeten 51 pt ringsum.

Gemessen mit Stuecken, die an einer Zeilenluecke enden:

    A4 hoch,  10 px kuerzer : Rest unten  2,6 mm · seitlich 0,0/0,0 · oben 0,0
    A4 hoch,  40 px kuerzer : Rest unten 10,2 mm · seitlich 0,0/0,0 · oben 0,0
    A4 quer, 100 px kuerzer : Rest unten 35,7 mm · seitlich 0,0/0,0 · oben 0,0

Die Seitenraender stimmen immer, der Text beginnt an der Oberkante, und was
unten frei bleibt, ist die Zeilenluecke selbst.

**Rand: ohne, 5 oder 10 mm.** 15 mm ist entfallen.

**Und "Quickstart".** Sechsmal als Fehler gemeldet, sechsmal gesucht — es war
keiner. Die aufgenommene Seite ist platform.kimi.ai/docs/OVERVIEW, und diese
Seite heisst tatsaechlich "Quickstart":

    document.title : "Quickstart - Kimi API Platform"
    og:title       : "Quickstart - Kimi API Platform"
    einziges <h1>  : "Quickstart"

Der Titel war also die ganze Zeit richtig ermittelt; nur die Adresse der Seite
lautet anders als ihr Name. Der Dateiname im PDF nennt entsprechend
UR = /docs/overview und TI = Quickstart — beides stimmt.

Was daran unbefriedigend bleibt: Wer mehrere Seiten derselben Dokumentation
aufnimmt, bekommt aehnliche Namen. Dagegen hilft die Dateinamen-Vorlage in den
Einstellungen, etwa mit {n} fuer eine laufende Nummer.

**Nebenbei behoben.** Die Rundung der Stueckhoehe auf ganze Bildpunkte liess
das Bild um Bruchteile eines Punktes ueberstehen — im PDF stand dann ein
negativer Versatz (y = -0,44). Beim Druck faellt dort eine Haarlinie weg, im
Betrachter sieht es aus wie ein Fehler. In diesem Fall wird jetzt doch nach
der Hoehe eingepasst; der Unterschied liegt unter einem Zehntelmillimeter.

**Mit welchem Ergebnis.** Testsuite 36 Dateien gruen.

## 2026-08-18 (11) — Die Matrix durchgemessen: 16 Druckfaelle, 8 Sprachfaelle

**Was.** Auf die Frage, ob Druckformate, Raender, Zitation und Sprachen nun
wirklich geprueft sind: bis dahin waren es Einzelfaelle. Jetzt die Matrix.

**Alle 16 Druckkombinationen** (A4/Letter x hoch/quer x 0/5/10/15 mm): Blatt
traegt die Masse des gewaehlten Papiers, Rest auf allen vier Seiten gleich dem
eingestellten Rand, randlos heisst 0/0/0/0.

**Dabei zwei Funde.**

  a) Ein echter: Das Seitenverhaeltnis wurde in Millimetern gebildet, die
     Blattmasse aber in Punkten. Zweimal runden ergab bei Letter mit Rand zwei
     Punkt Unterschied — ein knapp sichtbarer Streifen. Jetzt rechnet beides in
     derselben Einheit.

  b) Ein eingebildeter, und der ist lehrreicher: Der erste Durchlauf meldete
     zwei Fehler, die keine waren — das PRUEFSKRIPT rechnete in Millimetern,
     waehrend der Code laengst in Punkten rechnete. Erst das Nachmessen der
     Zwischenwerte (skala, nutzbare Flaeche, dy) zeigte, dass die Einpassung
     auf zwei Nachkommastellen stimmte. Beinahe haette ich korrekten Code
     "korrigiert".

**Die Zitation im PDF**, Feld fuer Feld nachgewiesen: RIS-Satz als Anlage
(quelle.ris, TY/DO/Y2 gesetzt), XMP-Datensatz mit dc:title und dc:creator,
DOI, Zeitschrift und Quelladresse als eigene Dokumentfelder. Das ist der
Grund, warum die Erweiterung ohne Datei daneben auskommt.

**Sprachen und Automatik**, acht Faelle im Browser durchgeschaltet:
ausdrueckliche Wahl (de, ja), "auto" mit de/es/ru, Landesvarianten (de-AT →
Deutsch, pt-BR → Portugiesisch) und eine unbekannte Sprache (→ Englisch).
Knopftext, Tooltip und Sprachauszeichnung je Fall geprueft.

**Ein Fund dabei:** Die Sprachauszeichnung des Dokuments uebernahm die
Browsersprache auch dann, wenn es dafuer keine Uebersetzung gibt — lang="xx"
ueber englischem Text. Vorleseprogramme und Rechtschreibpruefungen richten
sich danach. Sie folgt jetzt dem angezeigten Text.

**Mit welchem Ergebnis.** Testsuite 36 Dateien gruen, darunter neu
druckformate.test.mjs mit der vollstaendigen Matrix und dem Nachweis der
Zitation im PDF.

## 2026-08-18 (10) — Warum keine Beilage danebenlag, und warum alles "Quickstart" hiess

**Beides hatte dieselbe Wurzel.** `quelle` blieb null. Dann faellt der
Dateiname auf `tab.title` zurueck — und der traegt bei Seiten, die ihre
Unterseiten nachladen, den Titel der EINSTIEGSSEITE. Wer auf "Quickstart"
eingestiegen war, bekam jede Aufnahme so benannt. Und der Beilagen-Block, der
an `quelle` haengt, lief gar nicht erst an.

**Die Beilagen-Logik selbst war in Ordnung.** Mit einer Attrappe durchgemessen:
belegeAblegen fordert alle drei Dateien an, mit korrekten Namen im
Unterordner. Sie wurde nur nie erreicht.

**Drei Absicherungen.**

  a) Die Ersatzangabe steht jetzt unmittelbar VOR dem Ablegen, nicht nur im
     Zweig der Meta-Auswertung. Bricht dort etwas ab, gibt es trotzdem
     Beilagen. Zwei Zeilen doppelt sind der Preis dafuer, dass sie nicht mehr
     davon abhaengen, welchen Weg die Aufnahme genommen hat.

  b) Der Titel kommt aus der SEITE, nicht aus dem Reiter. Dafuer gibt es eine
     schlanke Abfrage (`cmd: "seitenTitel"`), die nur die Ueberschrift und den
     Dokumenttitel liest — und deshalb auch dann durchkommt, wenn die grosse
     Meta-Auswertung mit ihren Dutzenden Feldern scheitert. `ueberschriftTitel`
     musste dafuer aus `sammleQuelle` heraus auf die aeussere Ebene.
     Nachgemessen an der gemeldeten Seite: "Kimi K2.6" statt "Quickstart".

  c) Der RIS-Satz liegt IN der Zitationsdatei statt als eigene Datei daneben.
     Recherche dazu: Browser lassen eine Erweiterung nur begrenzt viele
     Downloads ohne Rueckfrage ablegen — das PDF kommt durch, weitere Dateien
     koennen still verworfen werden. Eine Beilage weniger heisst ein Download
     weniger. Wer den Satz einzeln braucht, kopiert den Block aus der
     Textdatei oder holt ihn aus dem PDF, wo er als Anlage steckt.

**Randlos drucken.** Beim Druck standen 28 pt Rand im PDF — gut gemeint, aber
doppelt: Der Drucker haelt seinen eigenen ohnehin. Jetzt fuellt das Bild die
Blattbreite. Nachgemessen: 842 pt Bild auf 842 pt Blatt, x = 0.

**Querformat wirkt.** Bestaetigt an der Datei des Nutzers von 09:45:
842 x 595 pt = 297 x 210 mm, 8 Seiten.

**Mit welchem Ergebnis.** Testsuite 33 Dateien gruen, eine neu
(beilagen-garantie: Ersatzangabe vor dem Ablegen, Titel aus der Seite,
RIS in der Zitationsdatei — mit Gegenprobe).

## 2026-08-18 (9) — Drei Hinweise standen fest auf Englisch, und kein Test konnte es sehen

**Was.** Bildschirmfoto vom Nutzer: Oberflaeche auf Deutsch, der Hinweis am
Zitationsschalter erscheint englisch — "Authors, DOI, licence and retrieval
time…". Betroffen waren alle drei Schalter im Popup.

**Warum.** Beim Verschlanken des Popups wanderten die Erklaerungen aus dem
sichtbaren Text in title-Attribute. Dabei wurden sie direkt hineingeschrieben,
ohne data-i18n-title daneben — als Text, nicht als Schluessel.

**Warum kein Test das fand.** Die beiden bestehenden Sprachpruefungen
vergleichen die Sprachdateien untereinander und pruefen, ob jeder BENUTZTE
Schluessel existiert. Ein Text, der gar keinen Schluessel hat, kommt in keiner
der beiden Richtungen vor. Die Pruefung sucht jetzt umgekehrt: Jedes
title-Attribut mit mehr als ein paar Zeichen braucht ein data-i18n-title
daneben.

Sie fand beim ersten Lauf gleich eine zweite Sache — die Chrome-Fassung des
Popups war nach der Korrektur nicht mitgezogen worden. Zwei Pakete, eine
Aenderung, eine vergessen.

**Der Hinweis auf die Zitation ist kuerzer.** Statt drei Zeilen jetzt eine:
"Zitation im PDF gespeichert (RIS-Anlage + Dokumenteigenschaften)." Eine
Meldung, die man im Vorbeigehen liest, sagt mehr als eine, die man wegklickt.

**Nachgemessen.** Popup in drei Sprachen geladen, Knopf, Schalter und Tooltip
je Sprache ausgelesen:

    de  Aufnahme fuer Druck   · Quellenangaben mitschreiben
        Verfasser, DOI, Lizenz und Abrufzeit — ins PDF und als Dateien daneben.
    es  Captura para imprimir · Incluir los datos de cita
        Autores, DOI, licencia y hora de consulta: dentro del PDF…
    ja  印刷用に取り込む       · 引用情報を書き込む
        著者・DOI・ライセンス・参照日時を PDF 内と併置ファイルに。

Testsuite 32 Dateien gruen.

## 2026-08-18 (8) — Querformat wirkte nie, und der Grund lag in einer Zeile Speicher-API

**Der Fehler.** Querformat umstellen, Datei kommt als A4 hoch heraus, im Popup
steht weiter "Querformat". Dreimal gemeldet als "geht immer noch nicht" — und
tatsaechlich lag es nicht am Ausgabeweg, sondern daran, dass die Einstellung
den Hintergrund nie erreichte:

    browser.storage.local.get(defs)

liest AUSSCHLIESSLICH die Schluessel, die in `defs` vorkommen. Sechs neue Werte
standen nur im Popup und fehlten in den Voreinstellungen — druckPapier,
druckQuer, artikelPapier, artikelQuerWahl, artikelSchriftgroesse,
artikelAlsText. Das Popup speicherte sie brav, `getSettings` gab sie nie
zurueck. Kein Fehler, keine Warnung; sie waren schlicht nicht da.

Ein Bedienelement, das speichert und nichts bewirkt, ist von aussen nicht von
einem kaputten Ausgabeweg zu unterscheiden. Deshalb dreimal dieselbe Meldung.

**Die Pruefung dazu fand sofort einen zweiten Fall.**
`tests/einstellungen-lesbar.test.mjs` haelt beides gegeneinander — was Popup
und Einstellungsseite speichern, und was die Aufnahme aus `settings` liest —
und meldete beim ersten Lauf `reviewPromptOff`: derselbe Fehler, andere Stelle,
seit laengerem drin.

**Und dabei fast ein groesserer Schaden.** Beim Aufraeumen des doppelten
Beilagen-Blocks wurde `vektorAufnahme` mitgeloescht — sie stand zwischen den
beiden Marken, nach denen geschnitten wurde. Der gesamte Vektorweg war weg.
`tests/aufrufe-vorhanden.test.mjs` hat es im selben Durchgang gemeldet; die
Funktion kam aus dem letzten Paket zurueck. Genau dafuer war der Test gebaut.

**Beilagen: eine Stelle statt zwei.** Der alte Block schleppte zwei
Konstruktionsfehler mit, die erklaeren, warum bei eingeschalteter Zitation
keine .txt im Ordner lag: Die Zitationsdatei stand INNERHALB des Fangnetzes des
RIS-Satzes — scheiterte der, entstand auch sie nicht —, und beide hingen an
derselben Einstellung, sodass wer die RIS-Datei abwaehlte, auch die
Zitationsdatei verlor. Jetzt legt `belegeAblegen` jede Beilage einzeln ab, mit
eigenem Ergebnis, und meldet zurueck was gelang und was nicht.

Kommt gar keine Beilage zustande, sagt die Meldung, wo die Angaben trotzdem
stehen: als RIS-Anlage und in den Dokumenteigenschaften des PDF. In neun
Sprachen.

**Aufgeraeumt im Popup.** "Ganze Seite" hat kein Zahnraedchen mehr. Darin stand
genau ein Schalter — "Eine fortlaufende Seite" —, also dieselbe Entscheidung
ein zweites Mal und versteckt: "Aufnahme fuer Druck" IST die zerlegte Fassung
derselben Aufnahme. Wer das Haekchen wegnahm, bekam still das, wofuer es einen
eigenen Knopf gibt. Firefox zeigt damit drei Knoepfe und ein Zahnrad, 344 px.

**Recherche zu den Beilagen in Firefox.** Firefox lehnt `blob:`-URLs in
`downloads.download` ab (Bugzilla 1287347, 1696174) — `data:`-URLs, die diese
Erweiterung verwendet, funktionieren dort. Belegt durch den Ordnerinhalt des
Nutzers: Die Aufnahme vom 17.08. trug ihre `.txt` neben sich. In Chrome MV3
koennen Downloads aus dem Service Worker dagegen still fehlschlagen; dort
greift jetzt die Rueckmeldung.

**Mit welchem Ergebnis.** Testsuite 32 Dateien gruen, zwei neu:
einstellungen-lesbar (jede gespeicherte Einstellung steht in den
Voreinstellungen, mit Gegenprobe) und die Erweiterung von modus-kette um den
Artikel-Knopf. Querformat von der Popup-Einstellung bis zur MediaBox
durchgemessen: 842 x 595 pt, breiter als hoch.

## 2026-08-18 (7) — Der Artikel-Knopf steht nur noch dort, wo er traegt

**Was.** Die Artikel-Schaltflaeche ist in der Firefox-Fassung entfallen.
Grundsatz dahinter, vom Nutzer vorgegeben: Was in Firefox nicht so
funktioniert wie in Chrome, wird dort nicht angeboten.

**Warum das richtig ist.** Der Artikel-Weg setzt die Seite als Lesedokument.
In Chromium uebernimmt das die Druckschnittstelle des Browsers, und es
entsteht echter Text. In Firefox liesse sich dieselbe Leseansicht aufnehmen —
aber als BILD. Derselbe Knopf haette damit je nach Browser eine andere
Bedeutung: hier ein Dokument, dort ein Foto davon. Eine Funktion, die
unterschiedlich liefert, ist schlechter als eine, die es nur dort gibt, wo sie
haelt was sie verspricht.

**Wie.** Beide Fassungen teilen sich weiterhin eine popup.html — zwei getrennte
Dateien waeren zwei Orte, an denen dieselbe Schaltflaeche kuenftig
auseinanderlaeuft. Entfernt wird zur Laufzeit, und zwar anhand dessen, was der
Browser KANN (`browser.debugger`), nicht anhand seines Namens: Kennungen
lassen sich faelschen und aendern sich, eine fehlende Schnittstelle nicht.
Gemessen: Firefox 3 Knoepfe und 345 px, Chrome 4 Knoepfe und 386 px.

**Und die Zusagen mit.** Die Release Notes des Firefox-Pakets versprachen den
Artikel-Weg noch — sie waeren mit dem Paket bei AMO gelandet und haetten etwas
angekuendigt, das darin nicht steckt. Abschnitt entfernt, Reviewer-Notiz
umgeschrieben: Sie sagt jetzt ausdruecklich, dass die Schaltflaeche in diesem
Paket fehlt und warum.

Die Leseansicht selbst bleibt im Quelltext. Sie wird in Firefox nicht mehr
aufgerufen, und der tote Weg schadet dort nichts — ihn aus einer gemeinsamen
Datei herauszuschneiden hiesse, zwei Fassungen desselben Inhaltsskripts zu
pflegen.

**Mit welchem Ergebnis.** Testsuite 31 Dateien gruen; neu ist die Pruefung,
dass die Schaltflaeche ohne DevTools-Protokoll verschwindet und dass die
Entscheidung ueber die Faehigkeit faellt, nicht ueber die Browserkennung.

## 2026-08-18 (6) — Beilagen entstehen jetzt immer, und sie melden sich

**Was.** Zitation eingeschaltet, keine .txt daneben — und im Ordner vierzehn
PDFs von heute, alle **byte-identisch 494.003 Bytes**, obwohl zwischendurch
Papierformat und Ausrichtung umgestellt wurden. Beides zusammen war das
Bild eines Programms, dessen Einstellungen ins Leere greifen.

**Zwei Ursachen, beide behoben.**

  a) Der Modus kam nicht an (siehe den vorigen Eintrag). Deshalb waren alle
     Dateien gleich gross: Jeder Knopf machte dasselbe.

  b) RIS-Satz und Zitationsdatei entstanden NUR, wenn die Seite verwertbare
     Meta-Angaben trug. Gab sie nichts her, fehlten die Beilagen ersatzlos —
     und der Nutzer erfuhr nicht einmal, warum. Dabei liegt das Wesentliche
     einer Internetquelle immer vor: die Adresse, der Zeitpunkt des Abrufs
     und ein Titel aus dem Reiter. Genau diese drei verlangt jede Zitierweise
     fuer eine Webseite. Sie werden jetzt als Ersatzangabe gebildet, und was
     fehlt, steht in der Datei als fehlend. Das ist ehrlicher und brauchbarer
     als gar keine Datei.

**Und sie sagen jetzt Bescheid.** Auf dem Rechner gab es bisher keine
Fertigmeldung — die Datei war im Ordner, fertig. Wer die Zitation
eingeschaltet hatte, musste nachsehen, ob eine Beilage entstand, und im
Zweifel raten, warum nicht. Die Meldung nennt jetzt, was danebengelegt wurde
(".ris · .zitate.txt · .links.json") und was nicht zustande kam, mit Grund.
In neun Sprachen.

**Nachgemessen zum Titel.** Die Quellenerfassung liefert auf der gemeldeten
Seite "Kimi K2.6" — der Fix vom Vormittag wirkt. Dass in den Dateinamen
weiterhin "Quickstart" stand, passt dazu: Ohne ankommende Quelle faellt der
Name auf den Reitertitel zurueck, und der traegt bei nachladenden Seiten den
Wert der Einstiegsseite. Mit (a) und (b) faellt beides weg.

**Mit welchem Ergebnis.** Testsuite 30 Dateien gruen.

**Hinweis zum Testen.** Chrome laedt entpackte Erweiterungen NICHT von selbst
neu. Nach jedem neuen Paket muss unter chrome://extensions das Neu-Laden-
Zeichen gedrueckt werden, sonst laeuft der alte Stand weiter — die
Versionsnummer im PDF verraet, welcher.

## 2026-08-18 (5) — Ein vergessener Parameter, drei Fehlermeldungen

**Was.** Der Druckdialog des Nutzers als Beweisstueck: "Dokument: 220,1 x
1008,9 mm" neben "Papier 297 x 210 mm", darunter "Seite 1 von 1". Eine Bahn
von einem Meter, die ein Drucker auf ein Blatt zwingen soll — bei
eingestelltem A4 Querformat.

**Die Ursache, und sie war eine einzige.** In `runOnActiveTab` stand

    await captureFullPage(tab, { region: gewaehlterBereich });

Die Angabe, welche Ausgabeart der Nutzer gewaehlt hat, wurde entgegengenommen
und nicht weitergereicht. Damit lief JEDER Knopf in dieselbe gewoehnliche
Aufnahme. Drei Meldungen an drei Tagen hatten diesen einen Grund:
"Aufnahme fuer Druck" erzeugte weiter eine Endlosbahn, Papierformat und
Ausrichtung blieben wirkungslos, und der Artikel-Knopf lieferte die
gewoehnliche Seite ("es macht nur normales pdf").

**Warum kein Test das fand.** Jedes Teilstueck war geprueft, und zwar
gruendlich: die Blattrechnung mit vier Formaten, der Vektorweg an einer echten
Seite mit 13 A4-Blaettern, die Artikelerkennung mit 15.578 Zeichen. Nur die
KETTE vom Knopf bis zur Aufnahme hatte niemand nachverfolgt. Ein Glied, das
nichts weitergibt, ist an keinem seiner beiden Enden zu sehen —
`tests/modus-kette.test.mjs` geht sie jetzt Station fuer Station ab, mit
Gegenprobe.

**Und die zweite Haelfte des Druckproblems.** Auch mit ankommendem Modus folgte
die Seitengroesse dem BILD statt dem Papier: so breit wie die Aufnahme, so hoch
wie der Ausschnitt. Deshalb standen im Druckdialog 220 mm, wo 297 hingehoeren.
Jetzt gilt bei vorgegebenem Blatt das Blatt: Die MediaBox traegt die echten
Masse (A4 595 x 842 pt, quer getauscht; Letter 612 x 792), und das Bild wird
hineingerechnet — auf die Nutzflaeche gebracht, mittig, mit 28 pt Rand.
Gemessen: **A4 quer 297 x 210 mm, alle Blaetter gleich gross, Aufteilung
erhalten.** Ohne Vorgabe bleibt alles wie bisher, buchstaeblich: Faktor 1,
Versatz 0.

**Ausserdem in dieser Runde.**
  - Die Zitationsdatei erscheint in der Sprache der Oberflaeche. Dafuer sind
    die Zitierwoerter auf alle neun Sprachen erweitert ("consultado el",
    "дата обращения", "参照日"), das Datumsformat folgt der Sprache, und
    "de-AT" faellt richtig auf Deutsch zurueck statt auf das ISO-Datum. Ein
    Fehler dabei gefunden: Das kaufmaennische Und ist in APA ein SYMBOL, keine
    Vokabel — der erste Entwurf machte aus "Mueller, K., & Schmidt, A." im
    Japanischen "Mueller, K., ・ Schmidt, A.".
  - Die Datei nennt jetzt weit oben einen Abschnitt "FUER KI-WERKZEUGE": dass
    dieselben Angaben maschinenlesbar im PDF stehen, in den
    Dokumenteigenschaften und als XMP-Satz, samt RIS-Anlage. Wer die Datei
    einem Sprachmodell vorlegt, soll das erfahren, BEVOR es Fliesstext parst —
    deshalb vor den Eintraegen, nicht am Ende.
  - Das Seitenverhaeltnis im Bildweg rechnet richtig. Es standen dort die
    Papiermasse in Pixel (794 px fuer A4 quer); bei 832 px Aufnahmebreite ergab
    das 1:0,95 — fast quadratisch, wo 1:0,71 hingehoert. Im Bildweg steht die
    Breite fest, "quer" kann nur flacher machen, nie breiter.

**Mit welchem Ergebnis.** Testsuite 30 Dateien gruen, drei davon neu:
modus-kette, blattgroesse, seitenverhaeltnis. Jede mit Gegenprobe, weil die
letzten Tage zweimal gezeigt haben, dass eine Pruefung ohne Gegenprobe auch
dann gruen wird, wenn sie gar nichts misst.

## 2026-08-18 (4) — Vier Meldungen aus der Benutzung, und die Sprachen zu Ende geprueft

**"Aufnahme fuer Druck" tat im Vektorweg nichts.** Der Knopf stellte den
Bildweg um — der Vektorweg las die Einstellung gar nicht und lieferte weiter
eine einzige Bahn von mehreren Metern. Auf Papier unbrauchbar. Jetzt bekommt
der Druckfall die tatsaechlichen Blattmasse in Zoll (A4 8,27 x 11,69, Letter
8,5 x 11, quer getauscht) und KEIN `pageRanges`: Chromium bricht dann selbst
um, und zwar dort, wo keine Zeile zerschnitten wird. Gemessen: **13 Seiten,
MediaBox 595,9 x 841,9 pt — exakt A4.** Die Raender stehen bewusst auf 0,4
Zoll; ohne sie schneidet jeder Drucker etwas ab.

**Der Artikel war kein Lesetext.** Bisher wurde nur ausgeblendet, was neben
dem Artikel stand — der Text behielt die Gestaltung der Website: dunkle
Codefelder, enge Zeilen, Bildschirmgroessen. Gemeldet mit genau dieser
Beobachtung ("es macht nur normales pdf"). Jetzt bekommt er eine eigene
Typografie: heller Grund, dunkle Serifenschrift, ruhige Zeilenlaenge, Bilder
auf Blattbreite, Codefelder hell und umgebrochen statt waagerecht schiebbar —
auf Papier gibt es kein Schieben, was rechts hinausragt, fehlt. Alles ueber
EIN Stylesheet und zwei Attribute; der Aufbau des Dokuments bleibt unangetastet.

**"Quickstart" im Dateinamen — die Ursache lag woanders.** Nachgemessen:
"Quickstart" kommt auf der Seite ueberhaupt nicht im Titel vor, nur in der
Adresse. Die Seite meldet `og:title` "Kimi K2.6 - Kimi API Platform" und
`h1` "Kimi K2.6". Der Grund ist das Verhalten von Seiten, die ihre
Unterseiten per JavaScript nachladen: Die Meta-Angaben werden beim
Weiterklicken NICHT aktualisiert und tragen bis zum Neuladen den Wert der
Einstiegsseite. Deshalb hiess jede Aufnahme so wie die Seite, auf der man
eingestiegen war.

Die sichtbare Ueberschrift wird beim Umschalten zwangslaeufig mit ausgetauscht
und ist damit die zuverlaessigere Angabe — sie bekommt jetzt Vorrang vor
og:title, aber nicht vor einer echten Verlagsauszeichnung (citation_title,
dc.title). Der erste Entwurf fand allerdings gar keine Ueberschrift: Er schloss
jedes `<header>` aus, und auf der Messseite steht die Ueberschrift in
"H1 < DIV < DIV < HEADER < DIV < DIV < MAIN" — ein Artikelkopf INNERHALB von
main. Jetzt scheiden header und footer nur aus, wenn sie zum Seitengeruest
gehoeren. Ergebnis: "Kimi K2.6" statt "Quickstart".

**Schaltflaechen: gemessen statt vermutet.** Auf der genannten Seite stehen 21
Schaltflaechen — **keine einzige mit ermittelbarem Ziel.** Es sind Suche,
"Copy page", Zoom und Menue-Oeffner, also JavaScript-Aktionen. Eine
PDF-Anmerkung braucht eine Adresse; ein Klickfeld ohne Ziel waere ein
Versprechen, das die Datei nicht halten kann. Die Erfassung nimmt jetzt
`button` und `[role=button]` mit, sofern sie ein Ziel TRAGEN (data-href,
data-url, formaction, Verweis im Elternpfad) — auf Seiten, die solche haben.

**Und die Sprachen, zu Ende geprueft.** 158 Schluessel in neun Sprachen, in
beiden Paketen byte-identisch, in jedem Bereich (Popup, Einstellungen,
Ergebnisseite, Hintergrund, Inhaltsskript) vollstaendig. Dabei zwei Funde:

  a) **Vier Fehlermeldungen standen fest auf Deutsch im Quelltext** — fuer
     geschuetzte Seiten, interne Seiten, fehlende Reiter und blockierte
     Skripte. Fuer jede gab es einen uebersetzten Schluessel in allen neun
     Sprachen; sie lagen unbenutzt herum. Ein japanischer Nutzer bekam "Chrome
     schuetzt diese Seite" zu lesen. Der bestehende Test hatte genau diese
     Fehlerart schon einmal gefunden (07.08.2026), sah aber nur auf `title:`
     und `message:` — nicht auf `reason:` und nicht auf `makeUserHintError`.
     Beides ist ergaenzt, mit Gegentest: harter Text eingesetzt, Pruefung rot;
     zurueckgesetzt, gruen.

  b) **37 Karteileichen entfernt** — Texte fuer Schalter, die es seit dem
     Zusammenstreichen nicht mehr gibt (Zeitanker, Linkkarte, Textebene,
     Fertigton, Kachelhoehe und weitere). Sie waren in neun Sprachen gepflegt
     und wurden nirgends gelesen. Von 195 auf 158, die Sprachdatei schrumpft
     von 138 auf 84 KB. Die vier Schluessel, die der Browser ueber das
     Manifest liest (extName, extDescription, actionTitle, commandCapture),
     sind ausgenommen — sie tauchen im Quelltext nicht auf und sind trotzdem
     in Gebrauch.

**Mit welchem Ergebnis.** Testsuite 27 Dateien gruen. A4-Druck 13 Seiten in
exakter Blattgroesse, Artikel im Leselayout auf 794 px Breite mit 34 Verweisen,
Titel "Kimi K2.6". Beide Pakete gebaut.

## 2026-08-18 (3) — Artikel als Lesedokument, Einstellungen am Knopf, und ein Absturz, der noch nicht passiert war

**Was.** Fuenf Rueckmeldungen aus der Benutzung, eine davon ein Fehler, der
niemandem aufgefallen waere, bevor er zuschlaegt.

**Der Artikel ist jetzt ein PDF.** Bisher gab der Artikel-Knopf eine
Markdown-Datei heraus. Gemeint war aber das, was ein Leseprogramm daraus
macht: der Text auf Blattbreite umgebrochen, ohne Navigation, ohne
Seitenleisten. Der Vektorweg kann das — die Blattbreite wird VOR dem Messen
gesetzt (A4 hoch 794 px, quer 1123 px, Letter 816/1056), die Hoehe ergibt sich
erst daraus, wie der Text darauf umbricht. Die Textdatei bleibt: als Haken im
Fach neben dem Knopf, und als Rueckfall in Firefox, wo es kein
DevTools-Protokoll gibt.

Gegen das Vergleichsstueck gemessen (web to pdf, Artikelausgabe derselben
Seite): 595,9 gegen 598,1 pt Breite — dieselbe Form. Aber 10.050 gegen
4.354 pt Hoehe, und der Grund ist aufschlussreich: **Das Vergleichsstueck
laesst die Codebloecke weg.** Null Codestellen, 6.896 Zeichen. Unsere Ausgabe
hat 23 Codestellen und 13.155 Zeichen. Bei einer API-Dokumentation sind die
Beispiele der Inhalt; ein Artikel-PDF ohne sie ist kuerzer und leerer.

**Einstellungen stehen am Knopf, nicht in einer Liste.** Jede Ausgabeart hat
ein Zahnrad, das darunter aufklappt: Papiergroesse und Ausrichtung fuer den
Druck, dazu Schriftgroesse und Textdatei-Haken beim Artikel. Immer nur eines
ist offen. Aus "In A4-Seiten teilen" wurde "Aufnahme fuer Druck" — der Knopf
sagt jetzt den Zweck und nicht das Mittel.

**Der Zitationsschalter ist zurueck.** Er war in 2.35.0 entfallen, weil
"sourceMetadata" beim Zusammenstreichen in die Liste der festen Werte geraten
war und der Schalter dadurch nichts bewirkte. Richtig ist: Die BEILAGEN, die
aus den Angaben entstehen — RIS-Satz, Zitationsdatei, Linkkarte — sind fest.
Ob die Angaben ueberhaupt aus der Seite gelesen werden, bleibt eine Wahl.

**Schaltflaechen als Klickziele.** Die Linkkarte sammelt jetzt auch
`button` und `[role=button]`, sofern sie ein Ziel TRAGEN (data-href, data-url,
formaction oder ein Verweis im Elternpfad). Nachgemessen an platform.kimi.ai:
21 Schaltflaechen, keine einzige mit ermittelbarem Ziel — es sind Suche,
"Copy page", Zoom und Menue-Oeffner. Eine PDF-Anmerkung braucht eine Adresse;
ein Klickfeld ohne Ziel waere ein Versprechen, das die Datei nicht halten kann.
Auf Seiten mit echten Schaltflaechen-Verweisen greift es.

Bei der Gelegenheit nachgezaehlt, was von 93 Verweisen ankommt: 72. Die
fehlenden 21 sind die Sprungmarken neben den Ueberschriften — unsichtbare
Anker, deren Text ein Zero-Width-Space ist und deren Kasten kleiner als zwei
Pixel misst. Sie anklickbar zu machen brachte nichts.

**Der Dateiname traegt nicht mehr den Namen der Website.** Fast jede Seite
haengt ihn an den Titel: "Kimi K2.6 - Kimi API Platform". Bei jeder Aufnahme
derselben Website stand damit derselbe Zusatz im Dateinamen — und er war es,
der bei der Laengengrenze den eigentlichen Titel abschnitt, weil er hinten
steht und der Inhalt vorne wegfaellt. Entfernt wird nur, was nachweislich der
Name der Website ist (og:site_name oder der Kern des Hostnamens) und nur
hinter einem Trennzeichen; es muessen mindestens drei Zeichen stehen bleiben.
Acht Faelle geprueft, darunter die Gegenproben "PubMed" (bleibt) und "Eine
Studie zu X" (unveraendert).

**Und der Fehler.** Beim Einbau des Artikelwegs wurden drei Hilfsfunktionen
nur in die Chrome-Fassung geschrieben — `dateinamenBauen`, `belegeAblegen`,
`beilageAblegen` —, waehrend die Firefox-Fassung sie aufrief. Syntaktisch
einwandfrei, laedt fehlerfrei, faellt beim ersten Klick auf "Artikel" mit
einem ReferenceError um. Weder `node --check` noch der Ladeketten-Test finden
so etwas. `tests/aufrufe-vorhanden.test.mjs` findet es jetzt.

**Wie dieser Test zweimal falsch war, bevor er richtig wurde.** Der erste
Entwurf hielt alle Aufrufe gegen alle Definitionen und meldete zwanzig
Fehlalarme: Er las deutsche Prosa als Quelltext, "…, nicht (wie frueher)…"
wurde zum Aufruf von `nicht(`. Der zweite schnitt dafuer Kommentare und
Zeichenketten weg — und zerstoerte den Code: Die Regel fuer Zeilenkommentare
verschluckte das "//" in "https://" samt dem Rest der Zeile, danach hingen die
Anfuehrungszeichen, und `dateinamenBauen` galt in BEIDEN Fassungen als nicht
vorhanden. Der Test wurde dadurch gruen — er verglich zwei gleich falsche
Messungen. Erst die Gegenprobe ("wird ein bekannter Name ueberhaupt
gefunden?") deckte das auf. Jetzt sucht er ohne Vorverarbeitung nach
Definitionen am Zeilenanfang, und die Gegenprobe laeuft bei jedem Durchgang
mit.

**Mit welchem Ergebnis.** 195 Texte in neun Sprachen, drei neue Ausnahmen im
Uebersetzungspruefer ("Article", "Orientation", "Portrait" lauten im
Franzoesischen gleich — der Pruefer zwingt dazu, sie zu benennen statt sie
unter einer Schwelle verschwinden zu lassen). Testsuite 27 Dateien gruen.

## 2026-08-18 (2) — Fuenf Texte waren nie uebersetzt, und die Pruefung konnte es nicht sehen

**Was.** Auf die Frage, ob die Sprachen vollstaendig sind: die 42 neuen Texte
ja, in allen neun Sprachen. Dabei kamen aber fuenf ALTE Texte ans Licht, die
in sieben Sprachen englisch geblieben waren — `popupWorking` („Capturing …"),
`popupSaved` („Saved"), `popupUnknownError`, `optShortcutCopy` und
`optCopyPathFormat`. Die ersten beiden stehen bei JEDER Aufnahme im Popup: Wer
die Oberflaeche auf Spanisch oder Japanisch gestellt hatte, las dort Englisch.

**Warum es niemand bemerkt hat.** `tests/i18n.test.mjs` prueft, ob ein
Schluessel VORHANDEN ist, ob keiner zuviel dasteht und ob die Platzhalter
zusammenpassen. Ein englischer Satz in der spanischen Datei erfuellt alle drei
Bedingungen. Die Pruefung war nicht nachlaessig, sie war auf die falsche Frage
gerichtet.

**Wie geprueft wurde.** Nicht nach Gefuehl, sondern gezaehlt: je Sprache die
Zahl der Texte, die Zeichen fuer Zeichen dem englischen entsprechen. Deutsch 1
von 187, die uebrigen zwischen 5 und 10. Dann die Gegenprobe, ob die
Uebereinstimmung ueberhaupt etwas bedeutet — bei `resultPage` („page") und
`menuScale20` („2.0x — maximum") lautet das Franzoesische zu Recht gleich, und
Zotero, Citavi, APA und MLA werden nirgends uebersetzt. Zusaetzlich geprueft,
ob Russisch tatsaechlich kyrillisch, Japanisch japanisch und Chinesisch
chinesisch geschrieben ist: bis auf die Programmnamen durchgaengig ja.

**Die Pruefung kann es jetzt sehen.** `tests/i18n.test.mjs` vergleicht
zusaetzlich Zeichen fuer Zeichen gegen das Englische. Die berechtigten
Ausnahmen stehen namentlich in einer Liste, die man beim Eintragen begruenden
muss — nicht hinter einer Schwelle, die stillschweigend alles durchlaesst.

**Und genau daran waere sie fast gescheitert.** Der erste Entwurf prueste erst
ab acht Zeichen, weil kurze Texte oft Abkuerzungen sind. Der Gegentest — zwei
spanische Texte absichtlich auf Englisch gesetzt — deckte auf, dass davon nur
einer gefunden wurde: „Saved" hat fuenf Zeichen und rutschte durch.
Ausgerechnet einer der beiden Texte, die den Anlass gaben. Ueber den gesamten
Bestand gemessen erzeugt auch die Schwelle 1 keinen einzigen Fehlalarm, also
ist sie ersatzlos entfallen. Ein Pruefer, der den Anlassfall nicht findet,
prueft nichts.

**Mit welchem Ergebnis.** 187 Schluessel in neun Sprachen, in beiden Paketen
byte-identisch. Null unuebersetzte Texte. Gegentest bestanden: absichtlich
englisch gesetzt, Pruefung rot; zurueckgesetzt, Pruefung gruen. Testsuite 26
Dateien gruen. Ausgeliefert als 2.35.1 — 2.35.0 lag zu diesem Zeitpunkt schon
bei AMO, und zwei verschiedene Pakete unter derselben Nummer sind genau der
Fehler, den die Versionswache verhindern soll.

## 2026-08-18 — Verweise sind jetzt anklickbar, und das Popup passt wieder ins Fenster

**Was.** Vom Nutzer gemeldet: „die links werden auch im normalen pdf nicht
mituebernommen und sind nicht anklickbar". Das stimmte. Behoben. Dazu ein
schlankeres Popup mit drei neuen Ausgabearten und deutlich kuerzeren Texten
ueberall.

**Der eigentliche Fehler.** Der PDF-Schreiber kannte `/Annots` ueberhaupt
nicht — 0 Vorkommen in der ganzen Datei. Das fertige PDF war ein Bild der
Seite, und was darin wie ein Verweis aussah, war einer GEWESEN. Das Bittere
daran: Die Lage jedes Verweises lag die ganze Zeit vor. Die Linkkarte sammelt
sie seit 2.31.0 und legte sie als `.links.json` daneben — sie wurde nur nie
ins PDF eingetragen. Alle Angaben vorhanden, nie verwendet.

**Wie behoben.** `linkFlaechen()` rechnet die Verweise aus CSS-Dokumentpixeln
in PDF-Punkte um, mit derselben Transformation wie die Textebene: Massstab
ueber die Dokumentbreite, Y-Achse umgedreht (das PDF zaehlt nach oben, die
Seite nach unten), Seitenversatz bei mehrseitiger Ausgabe. Jeder Verweis wird
ein eigenes `/Annot`-Objekt mit `/Subtype /Link` und `/Border [0 0 0]` — ohne
den Rand umranden die meisten Betrachter jeden Verweis mit einem Kasten, was
ueber einem Bildschirmfoto aussaehe, als haette die Aufnahme Rahmen, die die
Seite nie hatte.

Zwei Arten von Zielen bleiben draussen: `javascript:` — ausfuehrbarer Code in
einer Datei, die als Beleg weitergereicht wird — und Sprungmarken innerhalb
der Seite, deren Ziel diese Karte nicht kennt. Ein Verweis, der irgendwohin
springt, ist schlechter als keiner.

**Neu im Popup.** Drei Ausgabearten statt einer, und der Knopf entscheidet,
nicht die Einstellungsseite:
  - **In A4-Seiten teilen** — dieselbe Aufnahme, auf Druckblaetter zerlegt.
    Die Einstellung wird nur fuer diesen Lauf ueberschrieben und nicht
    gespeichert; wer morgen wieder eine fortlaufende Seite will, muss nichts
    zuruecksetzen.
  - **Artikel als Textdatei** — der Lesetext als Markdown, mit den Verweisen
    als `[Text](Ziel)`. Kein PDF: Ein PDF ist ein Beleg und laesst sich
    schlecht weiterverarbeiten. Wer den Text zitieren, durchsuchen oder einem
    Sprachmodell vorlegen will, braucht Text. Laeuft in beiden Browsern, weil
    es reine DOM-Auswertung ist.
  - **Bereich auswaehlen** wie bisher.

**Kuerzer.** Die Erklaerungen unter den Schaltern sind aus dem Popup
verschwunden (sie stehen als `title` dran und ausfuehrlich in den
Einstellungen), sechzehn Hinweistexte auf der Einstellungsseite sind auf einen
Satz eingedampft, und die sechs Absaetze der „Immer dabei"-Liste sind zwei
Zeilen geworden, die die eine Frage beantworten, die man dort hat: welche
Datei liegt wo. Gemessen: Popup von rund 630 auf **346 px**. Die Fusszeile mit
Kuerzel und Einstellungen ist damit wieder sichtbar, ohne zu scrollen.

**Drei Fehler, die dabei gefunden wurden.**
  a) Die „Immer dabei"-Liste zeigte ihr HTML im Klartext an — `<strong>` und
     `<code>` standen als Text auf der Seite. i18n.js setzt `textContent` und
     nicht `innerHTML`, und das ist richtig so: Markup aus Uebersetzungsdateien
     gehoert nicht ungeprueft ins Dokument. Auszeichnung steht jetzt im HTML,
     uebersetzt wird nur der Fliesstext.
  b) `hideSticky` war beim Zusammenstreichen in die Liste der festen Werte
     geraten. Damit war der Schalter im Popup ein Bedienelement ohne Wirkung:
     umlegbar, speicherbar, wirkungslos. Er ist wieder bedienbar — ob ein
     Zustimmungsdialog mit aufs Bild soll, faellt von Seite zu Seite anders
     aus. Der Schalter fuer die Quellenangaben ist dagegen ganz entfallen,
     weil die Angaben tatsaechlich immer mitkommen.
  c) Der Artikel brachte unsichtbare Zeichen mit: Dokumentationsseiten haengen
     an jede Ueberschrift eine Sprungmarke aus einem Zero-Width-Space. Im Bild
     sieht man nichts, im Markdown standen leere Ueberschriften („### ") und
     Zeichen, die sich nicht loeschen lassen, weil man sie nicht sieht.

**Die AMO-Pruefung von 2.34.0** meldete zwei Warnungen zu
`permissions.request` unter Firefox for Android. Der Aufruf steht in einem
Zweig, der in Firefox nie laeuft — ohne DevTools-Protokoll wird der ganze
Block ausgeblendet. Statt die Mindestversion anzuheben und Nutzer
auszuschliessen, laeuft der Zugriff jetzt ueber eine oertliche Bezugnahme.

**Mit welchem Ergebnis.** `tests/pdf-verweise.test.mjs` prueft an einem
gebauten PDF: drei von fuenf Verweisen uebernommen (javascript: und
Sprungmarke aussortiert), Rechteck auf 0,5 pt genau an der erwarteten Stelle,
Oberkante als groesserer Y-Wert, `/Annots` in der Seite eingetragen. Die
Artikelausgabe an platform.kimi.ai: 16.608 Zeichen, 28 Ueberschriften,
16 Verweise, keine leeren Ueberschriften, keine unsichtbaren Zeichen. Popup im
Browser gemessen und angesehen. Testsuite 26 Dateien gruen.

## 2026-08-17 — Text-PDF statt Bild, und eine Einstellungsseite mit drei Punkten

**Was.** Chrome nimmt Seiten jetzt als Vektor-PDF auf statt als aneinander-
gesetzte Bildschirmfotos: echte Buchstaben zum Auswaehlen und Suchen,
anklickbare Verweise, Sprungmarken aus den Ueberschriften — auf EINEM Blatt,
in einem Durchgang, ohne Scrollen. Dazu ein Artikelmodus, der Navigation und
Seitenleisten weglaesst. Die Einstellungsseite ist von vierzig Schaltern auf
drei zusammengestrichen (Qualitaet, Aufloesung, Sprache); die Belegangaben
haben gar keinen Schalter mehr, sondern sind immer an. Und jede Aufnahme legt
eine Zitationsdatei daneben — fertige Eintraege in sechs Stilen, deutsch und
englisch, dazu BibTeX.

**Warum.** Der Bildweg erzeugt mehrere Megabyte fuer eine Seite, deren Text
sich nicht markieren laesst und deren Verweise tot sind. Die Vorlage war ein
PDF der Erweiterung „web to pdf", das dasselbe Dokument in 489 kB ablegte, mit
101 Verweisen und 22 Sprungmarken. Der Unterschied liegt nicht in der
Sorgfalt, sondern im Verfahren: Chromium kann eine Seite selbst setzen.

**Wie.** `chrome-mv3/cdp-vektor.js` fuehrt die Sequenz aus, auf die es dabei
ankommt, und jeder Schritt darin ist eine eigene Falle:
`Emulation.setEmulatedMedia` auf `screen` — ohne das druckt Chromium die
Druckansicht, und die Seitenleisten fehlen. `Emulation.setDeviceMetricsOverride`
auf die volle Dokumenthoehe VOR dem Druck — ohne das bleiben nachgeladene
Bilder leer. Der Massstab des Reiters (`tabs.getZoom`) geht in die Rechnung
ein, sonst schneidet der Druck rechts ab. Dann `Page.printToPDF` mit
`paperHeight` = Dokumenthoehe und `pageRanges: "1"`. Oberhalb von 800 Zoll
setzt Chromium aus; dort faellt die Ausgabe auf mehrere Blaetter zurueck.

Die dafuer noetige Erlaubnis `debugger` steht als `optional_permissions` im
Manifest und wird erst beim Einschalten erfragt — wer den Bildweg nutzt, sieht
bei der Installation keine Warnung. Beim Ausschalten wird sie wieder abgegeben.
Firefox bleibt unveraendert beim Bildweg: dort gibt es kein DevTools-Protokoll.

**Zwei Fehler, die dabei gefunden und behoben wurden.** Der Artikelmodus
erkannte nie einen Artikel, weil `document.body` als gleichberechtigter
Kandidat in der Bewertung stand — er enthaelt jeden anderen Kandidaten und
gewann deshalb immer (gemessen an platform.kimi.ai: 22.562 Punkte gegen 17.652
des `<main>`). Und der CSS-Selektor der Ausblende-Marke war in
Binnengrossschreibung notiert, waehrend `dataset` daraus ein Attribut mit
Trennstrichen macht — er haette nie getroffen.

**Mit welchem Ergebnis.** Gemessen gegen dieselbe Seite wie die Vorlage
(platform.kimi.ai, Chrome 151, gleiche Fensterbreite): eigenes PDF
948 x 9.664 pt gegen 959 x 9.617 pt der Vorlage, 125 Verweise gegen 101,
23 Sprungmarken gegen 22, beide auf einem Blatt, beide `Skia/PDF m151`. Der
Text laesst sich herausziehen (14.380 Zeichen, Seitenleiste enthalten). Im
Artikelmodus fallen die Verweise von 125 auf 35 — die Navigation ist weg.
Testsuite 24 Dateien gruen, darunter `tests/zitationsstile.test.mjs` mit den
vier Zitierfehlern, die beim Bauen tatsaechlich dastanden („66 (3)" statt
„66(3)", „o. J..", ein BibTeX-Schluessel ohne Umlaut, MLA mit Punkt statt
Komma).

**Wie schnell.** Am selben Dokument gemessen (12.805 px hoch, Fenster 900 px,
Chrome 151, Last unter 2): Vektorweg 3,6 s, davon 3,2 s der Druck selbst und
alles Uebrige zusammen unter 400 ms. Der Bildweg braucht fuer dieselbe Seite
15 Ausschnitte und 16,9 s — und darin fehlen noch das Zusammensetzen, die
JPEG-Kodierung und der PDF-Bau. Die erste Messung ergab 11,7 s fuer den
Vektorweg; sie war ein Kaltstart und wurde erst im zweiten Durchgang richtig.

**Was sich fuer bestehende Nutzer aendert.** Zeitanker und Linkkarte sind jetzt
Standard. Der Zeitanker ist der einzige Netzabruf dieser Erweiterung, und
`PRIVACY.md` sagte bisher, es gebe keinen — das ist berichtigt und im
Abschnitt „Network activity" ausgeschrieben. Wer die Angaben frueher
abgeschaltet hatte, bekommt sie wieder: `getSettings` uebergeht die
gespeicherten Werte fuer die Pflichtangaben, statt sie zu lesen. Das braucht
keinen Migrationsschritt, der halb durchlaufen kann.

## 2026-08-16 — /for-agents/ spricht neun Sprachen

**Was.** Die Agenten-Seite — die, die ein KI-Leser zuerst findet — liegt jetzt
in allen neun Sprachen vor (`texte_for_agents.py` + `build-for-agents.py`).
Bisher fiel sie stumm auf Englisch zurueck; ein Nutzer-PDF mit Wahl „FR"
zeigte englischen Inhalt, weil es die Fassung schlicht nicht gab.

**Wie.** Gleiches Muster wie die Index-Seiten: Inhalt als Daten mit
Uebersetzung je Sprache, Kopf aus der bestehenden Seite, `data-lang`-Bloecke.
Die drei Code-Bloecke (MCP-Verbindung, `complete`-Regel, Marionette-Protokoll)
bleiben in jeder Sprache unveraendert — Befehle sind keine Prosa.

**Mit welchem Ergebnis.** Browsertest: neun Sprachen durchgeschaltet, Kennsatz
je Sprache sichtbar, genau eine Fassung sichtbar, `<html lang>` korrekt,
Code-Block in jeder Sprache bytegleich, Wahl ueberlebt den Seitenwechsel zur
Startseite. `rechtscheck.py` 0 Fehler, 187 interne Links erreichbar, Bauer
idempotent.

## 2026-08-15 (3) — Auch Notizen- und Werkzeug-Index sprechen neun Sprachen

**Was.** Nach Startseite und Messungs-Index liegen jetzt auch
`docs/notes/index.html` und `docs/tools/index.html` in allen neun Sprachen
vor — gleiche Textdatei (`texte_indexseiten.py`), gleicher Bauer
(`build-indexseiten.py`). Damit sind alle vier Index-/Einstiegsseiten der
Domain vollstaendig umschaltbar.

**Wie.** Der Werkzeug-Index brachte zwei neue Eintragsarten mit, die der
Bauer jetzt kann: Download-Knoepfe je Eintrag (`.holen`, Primaerknopf
`erst`) und ueberschriftslose Absatz-Eintraege („Zusammen.", „Offenlegung.")
mit optionalem zweiten Absatz. Struktur unveraendert, nur Inhalt je Sprache.

**Mit welchem Ergebnis.** Browsertest auf beiden Seiten: neun Sprachen
durchgeschaltet, Kennsatz je Sprache sichtbar, genau eine Fassung sichtbar,
die drei Primaerknoepfe auf der Werkzeug-Seite zaehlen mit.
`rechtscheck.py` 0 Fehler, 187 interne Links erreichbar, beide Seiten
bauen idempotent.

## 2026-08-15 (2) — Startseite und Messungs-Index sprechen neun Sprachen

**Was.** `docs/index.html` und `docs/measurements/index.html` liegen jetzt wie
die Beitraege in allen neun Sprachen vor (`en de es fr it ja pt-BR ru zh-CN`),
unter derselben Adresse, gewaehlt ueber die domainweite Sprachwahl. Damit ist
die Sprachwahl auf den beiden meistbesuchten Seiten erstmals vollstaendig —
bisher fielen beide stumm auf Englisch zurueck (nur der Hinweis schaltete um).

**Warum.** Aufwaermfrage aus echter Nutzung: Bei Wahl „FR" blieb die Seite
englisch, weil es die Fassung schlicht nicht gab — der Umschalter ist kein
Uebersetzer, er kann nur vorhandene Bloecke zeigen. Die Luecke betraf 33 von
45 Seiten; die beiden groessten sind jetzt geschlossen.

**Wie.** Beide Seiten werden jetzt gebaut statt von Hand gepflegt:
`texte_startseite.py` + `build-startseite.py` und `texte_indexseiten.py` +
`build-indexseiten.py` — Kopf und Navigation kommen aus der bestehenden Seite,
Eintraege sind Daten mit Uebersetzung je Sprache. AGENTS.md sagt den neuen
Arbeitsweg ausdruecklich zu (keine Hand-Edits an den gebauten Dateien).

**Drei Defekte, beim Bauen gefunden und behoben.** (1) Die Startseite trug die
`[data-lang]`-CSS-Regeln nie — ohne sie stapelten sich alle neun Fassungen
sichtbar untereinander; der Bauer setzt sie jetzt selbst, wenn sie fehlen.
(2) `s.index("</footer>")` traf den Fuss des ersten Sprachblocks statt des
letzten — jeder Lauf haengte die Bloecke danach erneut an (fuenf EN-Fassungen
nach drei Laeufen); der Bauer schneidet jetzt idempotent. (3) div-Fragmente
aus der defekten Zwischenfassung ueberlebten im Kopf; der Kopfschnitt beginnt
jetzt am fruehesten Blockzeichen.

**Mit welchem Ergebnis.** `rechtscheck.py` 0 Fehler, 23/23 Node-Tests gruen,
187 interne Links erreichbar. Browsertest (Playwright, echter DOM): alle neun
Sprachen auf beiden Seiten durchgeschaltet, je Kennsatz sichtbar, genau eine
Fassung sichtbar, `<html lang>` korrekt, Wahl ueberlebt den Seitenwechsel
zwischen Messungs-Index und Startseite, Rueckfall-Hinweis erscheint auf
einsprachigen Seiten in der gewaehlten Sprache. Beide Builder sind idempotent
(diff-leer beim zweiten Lauf).

**Noch offen.** Die Menueleiste schaltet live nicht mit — die fertige
Uebersetzungstabelle (NAV in `site-lang.js`) liegt uncommittiert in einem
parallelen Arbeitszweig und hat dort noch drei nav-fit-Fehler. Die uebrigen
einsprachigen Seiten (notes/- und tools/-Index, about, disclaimer, for-agents,
recipes, data, rund 30 Beitraege) folgen im selben Muster.

## 2026-08-15 — Neuer Beitrag: Einrichtung in Firefox und Chrome fuer die Wissenschaft

**Was.** Neu ist `/how-to/firefox-and-chrome/`: die praktische Schwester zu
`/how-to/for-students/`. Dort steht, warum eine Webquelle in der Seminararbeit
scheitert; hier steht, wie die Erweiterung in Firefox (Desktop und Android) und
Chrome eingerichtet wird und wie der Ablauf aufnehmen–zitieren–archivieren in
der Praxis laeuft — Installationswege, RIS auf zwei Wegen (eingebettet als
`quelle.ris`, immer; separater Download, abschaltbar), die vier Einstellungen,
die fuer Arbeiten zaehlen, und eine ehrliche Liste dessen, was sie nicht tut.

**Warum.** Der Studierenden-Beitrag begruendet, der allgemeine Einstieg
vergleicht — aber nirgends stand der Weg von der Installation bis zum Import
nach Citavi, Zotero oder EndNote an einem Stueck, und genau das fragen
Wissenschaftler:innen und Studierende, die neu dazukommen.

**Wie.** Gleiches Muster wie der Studierenden-Beitrag: Texte in
`texte_artikel_firefox_chrome.py`, Rendering ueber
`build-firefox-chrome-post.py`, neun Sprachen in einer Datei unter einer
Adresse. Keine neuen Messwerte — jede Zahl verweist auf die bereits
veroeffentlichte Messung mit ihrem Datum. Verlinkt: Startseite (Notes),
Sitemap, Feed, llms-full.txt (Index daraus neu gebaut), deutsche Uebersicht.

**Mit welchem Ergebnis.** `rechtscheck.py` 0 Fehler, `daten-pruefen.py`
0 Fehler, alle 23 Node-Tests gruen, `links-pruefen.py` ohne totes Ziel (185
interne Adressen erreichbar; beide Stores melden inzwischen 2.33.4),
`pruefe-sprachwahl.py` gruen — fuer die neue Seite mit einer auf ihre
KennSaetze angepassten Kopie des Pruefers, neun Sprachen in echtem Browser
durchgeschaltet, Persistenz und Rueckfall-Hinweis einbezogen.

**Beim Bauen gefunden.** Eine nach `/tmp` kopierte Pruefdatei loest
`Path(__file__)` dort auf und findet `docs/` nicht mehr — der 404 liest sich
wie ein Seitendefekt und ist einer im Werkzeug. Gilt fuer jede Kopie der
Pruefskripte ausserhalb des Baums.

## 2026-08-15 — Wahrnehmungs-Metadaten geschlossen, Agenten-Doku auf zehn Werkzeuge

**Anlass:** Zwei Prüfungen — wie die Seite von außen wahrgenommen wird, und ob
Agenten über den MCP-Endpunkt arbeiten können.

**Befund MCP:** Der Endpunkt funktioniert vollständig — `initialize`, alle
**zehn** Werkzeuge beantwortet, Fehlerwege korrekt (unbekanntes Werkzeug →
`isError`, Parsefehler → −32700, unbekannte Methode → −32601, GET → 405,
Notification → 202). Aber die Agenten-Doku lag dahinter: `/for-agents/`
sagte „five tools", `agent.md` „six tools", der Server liefert zehn. Ein
Agent, der sich nach der Doku richtet, kennt `extract_citations`,
`recommend_settings`, `install_extension` und `adoption_stats` nicht.
Angleichung an der Quelle: `build-einstiegsseiten.py` und `build-llms-index.py`
(`agent.md`), dazu die Zeile in `llms-full.txt` — danach beide Builder neu
gelaufen. Die Notiz „four tools" in `mcp-server-what-it-solves` bleibt: sie
ist ein datierter Bericht und war am 3. August zutreffend.

**Befund Meta:** `<meta name="keywords">` fehlte auf allen 45 Seiten, und die
Hub-Seiten (about, data, deutsch, disclaimer, measurements/, notes/, tools/,
privacy) trugen weder Open Graph noch Twitter-Card noch JSON-LD — ein
geteilter Link dorthin zeigte keine Vorschau. Neues Werkzeug
`build-meta-nachschlag.py` (Muster: `build-sprachwahl.py`, idempotent, mit
`--check`): keywords je Seite aus einer kuratierten Karte (sie schlägt
vorhandene JSON-LD-keywords — mehrere Seiten trugen kopierte Fremd-keywords);
OG/Twitter auf Hub-Seiten aus den vorhandenen
Texten der Seite abgeleitet; JSON-LD-WebPage/CollectionPage wo ganz fehlend,
keywords in bestehende TechArticle-/Article-/HowTo-Blöcke wo fehlend.
41 Seiten ergänzt, alle JSON-LD-Blöcke valide. `privacy.html` bekam außerdem
das fehlende robots-meta.

**Nachtrag, schwererer Befund:** Die strukturierten Dataset-Blöcke logen —
elf Seiten beschrieben im JSON-LD einen fremden Datensatz, aus der Vorlage
kopiert (`who-actually-reads-this` beschrieb die Android-Erhebung,
`citation-by-platform` die Druck-gegen-Aufnahme-Messung). Für Dataset-Indexer
sagte jede dieser Seiten das Falsche. `build-dataset-jsonld.py` repariert das
aus einer expliziten Zuordnung (je Seite der Datensatz, auf den ihr eigener
Text verweist; Name/Beschreibung aus der Datensatz-JSON). `nineteen-issues`
verweist auf keinen Datensatz — dort wurde der fremde Block entfernt.
`for-students` verweist auf vier gleichberechtigte und bleibt, bis geklärt
ist, ob es einen ItemList-Block bekommen soll. Derselbe Kopiermechanismus
hatte seitenfremde keywords in TechArticle-Blöcke und (durch den ersten
Entwurf von build-meta-nachschlag.py) ins keywords-meta getragen — die
kuratierte Karte hat seitdem Vorrang vor vorhandenen JSON-LD-keywords.

**Mit erledigt, gehört dem anderen Prozess:** `build-einstiegsseiten.py` trug
bereits die neuen Messwerte der Gegenmessung Druckexport/Aufnahme (94,8 % zu
92,6 % OCR), die Seiten waren nur nicht neu erzeugt — der Lauf hat das
nachgeholt. Beim Commit als eigener Vorgang benennen.

**Abnahme:** `rechtscheck.py` 0 Fehler, `daten-pruefen.py` 0 Fehler,
Node-Tests 23/23, `links-pruefen.py` keine toten Adressen,
`build-llms-index.py --check` und `build-meta-nachschlag.py --check` aktuell,
`pruefe-sprachwahl.py` grün.

---

## 2026-08-15 — Das Menü spricht jetzt die gewählte Sprache mit
**Anlass:** Die Sprachwahl im Menü schaltete nur die `data-lang`-Blöcke der
Artikel um. Die Menüleiste selbst — also genau die Stelle, über die sich die
Sprache einstellen lässt — blieb auf jeder der neun Sprachen englisch
(„Notes", „Measurements", „Download").

**Was geändert wurde:** `docs/site-lang.js` trägt jetzt ein NAV-Wörterbuch
(9 Menüeinträge × 9 Sprachen) und beschriftet die Leiste bei jeder Wahl neu.
Erkannt wird der Eintrag am `href`, nicht am Text — der ist je nach Seite
schon uneinheitlich. Das Menü folgt der *gewählten* Sprache, nicht der
angezeigten: Fällt eine Seite auf Englisch zurück, findet der Leser in der
Leiste trotzdem seine eigene Sprache wieder. „Mitmachen" bleibt auf Englisch
stehen — so steht es heute auf allen Seiten, eine Umbenennung ist eine
inhaltliche Entscheidung, keine Übersetzung.

**Nebenbefund, gleich mit behoben:** Übersetzte Einträge sind länger als das
Englische, und die Leiste hat eine feste Höchstbreite — de, es, ru und fr
brachen bei 1180 px auf zwei Zeilen um. `site-lang.js` misst die Leistenhöhe
nach jeder Wahl und verkleinert bei Umbruch Abstand und Schrift in bis zu drei
Stufen; zurück auf Englisch nimmt die Regel sich wieder raus. Keine
Sprachliste zu pflegen: die Messung entscheidet.

**Abnahme:** `pruefe-sprachwahl.py` prüft neu zusätzlich den
„Measurements"-Eintrag des Menüs in allen neun Sprachen und die Leistenhöhe
unter de/es/ru bei 1180 px — grün. Matrix-Messung 4 Breiten × 9 Sprachen:
überall einzeilig (980–1920 px; bei 820 px bricht die Leiste auch auf
Englisch um, das war schon so). `rechtscheck.py`, `daten-pruefen.py`,
`links-pruefen.py` und die Node-Tests: 0 Fehler.

---

## 2026-08-11 — Die „fehlgeschlagenen Anfragen" waren zu 97 % Angriffe, nicht Defekte

**Anlass** war das Cloudflare-Dashboard: 347 Anfragen von KI-Crawlern, davon 309
fehlgeschlagen, ein Anstieg um 505 %. Das liest sich wie ein Defekt an der Seite.

**Erste Gegenprobe entlastete die Seite:** alle 40 Adressen der sitemap.xml
liefern 200. Es gibt keine toten Links.

**Die Auswertung der tatsaechlich angefragten Pfade** (GraphQL-Analytics, 24 h,
1078 Antworten mit 404) zeigte etwas anderes: `/wp-admin/install.php` 194-mal,
dazu `/.env`, `/.git/config`, `/.aws/credentials`, `/id_rsa`,
`/@fs/proc/self/cmdline` — Suche nach Zugangsdaten und Konfigurationsdateien.
Die 404-Antwort ist hier die richtige und bleibt es.

**Der eigentliche Befund steckte in den Namen.** Die Anfragen gaben sich als
GPTBot, OAI-SearchBot und ClaudeBot aus. Gegen die 56 offiziellen IP-Bereiche
von OpenAI geprueft: **keine einzige** stammte daher. Alle 207 kamen von einer
Adresse, 34.91.197.153, die sich abwechselnd als jeder dieser Crawler ausgab —
insgesamt 74 % aller Fehlanfragen. Cloudflares KI-Uebersicht erkennt Crawler am
User-Agent, und der ist frei waehlbar; die Statistik dort zaehlt die Faelschung
mit. Wer ihr glaubt, sieht einen Crawler-Ansturm, wo ein Scanner laeuft.

**Neu: Weiterleitungen fuer geratene Adressen.** Uebrig blieben 19 Anfragen, die
etwas bedeuten: `MCP-Cloud-AboutBot` probierte `/faq`, `/docs`, `/documentation`,
`/support`, `/product`, `/features`, ein `research-bot` `/trust` und
`/compliance`. Diese Adressen sind nirgends verlinkt — die Bots raten die
ueblichen Namen. Sie fuehren jetzt per 301 auf die Seiten, die es hier
tatsaechlich gibt.

**Neu: eine Firewall-Regel auf 19 Pfadmuster**, die es hier nie geben wird
(WordPress, `.env`, Schluesseldateien, Vite-`@fs`). Bewusst **kein** Filter auf
den User-Agent: Die Scanner faelschen ihn ohnehin, und eine UA-Regel koennte
echte KI-Crawler treffen — also genau die, um deren Sichtbarkeit es hier geht.
Gegengeprueft: 9 Scanner-Pfade blockiert, alle 40 Sitemap-Adressen weiterhin 200.

**Nicht angelegt: `/.well-known/owners.json`.** Ein `VerifyMCP-OwnersBot` fragt
es acht Mal taeglich ab. Es ist kein Standard, sondern der Vorschlag eines
Anbieters, und er verlangt eine **oeffentliche E-Mail-Adresse** in der Datei.
Das ist eine Entscheidung ueber die eigene Erreichbarkeit, keine technische —
sie faellt nicht nebenbei beim Aufraeumen von Logdateien.

## 2026-08-10 (5) — Neun Sprachen, eine Bedienstelle; und ein Beitrag fuer Studierende

**Neu** ist `/how-to/for-students/`: die drei Arten, wie eine Webquelle in einer
Seminararbeit scheitert — sie verschwindet, ihre Zitation fehlt, die Datei ist
ein Bild —, jede mit ihrer Messung. Alle Zahlen stammen aus `docs/data/` und
tragen ihr Erhebungsdatum im selben Satz. Der Beitrag nennt auch, was **nicht**
geht: sechs von zwanzig Quellen kommen ohne Datensatz zurueck, und die Abdeckung
liegt mit 61 % genau auf dem Wert von Citoid, nicht darueber.

**Die Seite spricht jetzt neun Sprachen** statt zwei, waehlbar im Menue. Die Wahl
liegt in `localStorage['pl-lang']` und gilt domainweit — sie ueberlebt den
Seitenwechsel. Alle Fassungen stehen unter derselben Adresse, damit ein geteilter
Link beim Empfaenger in *dessen* Sprache oeffnet.

**Warum die alte Loesung nicht mitwachsen konnte.** Bis heute trug jede
zweisprachige Seite ihre eigene Kopie von `setLang()` und ein Schaltflaechenpaar
fuer Englisch und Deutsch. Bei neun Sprachen waeren das neun Kopien derselben
Logik in 43 Dateien — und die Stelle, an der eine Seite still hinter den anderen
zurueckbleibt. Die Logik liegt jetzt einmal in `docs/site-lang.js`;
`build-sprachwahl.py` hat sie in alle Seiten eingezogen und die doppelte
Bedienung entfernt.

**Drei Folgefehler, vor dem Ausliefern gefunden.** Der Menuepunkt „Deutsch" sprang
auf den Anker `#b-de` — also auf die Schaltflaeche, die es nun nicht mehr gibt:
ohne JavaScript ein Link ins Leere. `build-de-index.py` erkannte deutsche Seiten
an genau diesem Anker und haette die deutsche Uebersicht beim naechsten Lauf
geleert; es prueft jetzt auf den Sprachblock selbst, also auf ein Merkmal des
Inhalts statt der Bedienung. Und `build-bibliography-post.py` haette den alten
Apparat beim naechsten Lauf neu erzeugt und den Umbau damit stillschweigend
zurueckgenommen.

**Der Rueckfall sagt sich an.** Nicht jede Seite gibt es in jeder Sprache. Wer
Japanisch waehlt und auf eine einsprachige Seite kommt, sieht Englisch — und
darueber einen Hinweis auf Japanisch. Ein stummer Rueckfall liest sich wie ein
Defekt.

**Geprueft** wurde nicht das Markup, sondern die Bedienung: `pruefe-sprachwahl.py`
schaltet in echtem Chrome alle neun Sprachen durch, liest den *sichtbaren* Text
zurueck, belegt an einem Kennsatz je Sprache, dass genau eine Fassung dasteht,
und prueft Persistenz ueber den Seitenwechsel sowie den Rueckfall. 12 Node-Tests
gruen, `rechtscheck.py` 0 Fehler.

## 2026-08-10 (4) — Worker deployt; wranglers Exit-Code taugt hier nicht als Urteil

**Deployt** wurde der Stand der drei letzten Commits als `provinglab-mcp`. Live
gegengeprueft: `/mcp` antwortet mit `provinglab 1.23.0`, die Startseite liefert
bei `Accept: text/markdown` den Typ `text/markdown` und ohne den Kopf weiterhin
`text/html` vom Ursprung.

**Der Weg dorthin war nicht der geplante.** `wrangler login` laeuft ueber einen
OAuth-Rueckruf auf `localhost:8976` und lief in einen Timeout, weil im
Hintergrundlauf niemand die Freigabe im Browser bestaetigt. Ein API-Token
umgeht den Browser vollstaendig.

**Die noetigen Rechte liegen auf zwei getrennten Token** — eines darf Scripts
hochladen (Account), ein anderes die Zone-Route setzen. Gemessen statt geraten:
jedes Token einzeln gegen `/workers/scripts` und `/workers/routes` geprueft,
zwei weitere Token antworten mit 401 und sind damit tot.

**Daraus folgt die eigentliche Lehre:** `wrangler deploy` laedt das Script
zuerst hoch und gleicht **danach** die Route ab. Fehlt das Zone-Recht, bricht es
mit Exit 1 ab — obwohl das Script bereits live ist und die Route
`provinglab.dev/*` unveraendert korrekt auf `provinglab-mcp` zeigt. Der
Exit-Code meldet hier also einen Fehlschlag, den es nicht gab. Belastbar ist
allein `modified_on` des Scripts an der API; genau daran haengt der
Deploy-Wrapper jetzt sein Urteil.

## 2026-08-10 (3) — Fuenf Aufnahmen geprueft: zwei Zitationsfehler, RIS-Datei abschaltbar

**Geprueft** wurden sechs Aufnahmen aus einem Testlauf mit 2.33.4, darunter zwei
PubMed-Artikel, zwei Doku-Seiten und zweimal dieselbe Preisseite.

**Der PubMed-Fall ist der Goldfall.** `citation_*`-Tags vorhanden, vier Verfasser
korrekt zerlegt ("Basek A" → "Basek, A."), zwoelf XMP-Felder, DOI, ISSN, Band,
Heft, Jahr. Genau so soll es aussehen.

**Fehler 1 — Zitation ohne Verfasser begann mit "(o. J.).".** Bei der Preisseite
stand im Subject: `(o. J.). Kimi-Preise | …`. Das liest sich wie ein Defekt und
ist auch einer: Nach APA rueckt bei fehlendem Verfasser der **Titel** an dessen
Stelle. Jetzt: `Kimi-Preise | …. (o. J.). https://…`.

**Fehler 2 — der Zeitschriftenname stand doppelt, einmal als Verlag.** Im
RIS-Satz des PubMed-Artikels: `JO  - Cancers` und `PB  - Cancers (Basel)`.
PubMed traegt in `citation_publisher` den Journaltitel in NLM-Schreibweise ein;
das ist kein Verlag. Steckt der eine Name im anderen, bleibt `PB` jetzt leer.
Ein echter Verlag ("Nature Methods" / "Springer Nature") bleibt erhalten —
gegengeprueft.

**Befund ohne Fix: dieselbe Seite, zwei Ergebnisse.** Die Preisseite wurde um
14:47 und 14:48 aufgenommen. Der erste Lauf brachte **keine** Quellenangaben
(kein Autor, kein RIS, kein Anhang, Subject nur "Screen capture of …"), der
zweite alle. Das deutet auf einen Zeitpunkt: `collectSource` lief, bevor die
Seite ihre Metadaten gesetzt hatte. Nicht behoben — die Ursache muss erst
gemessen werden, bevor daran etwas geaendert wird.

**Neu: die separate RIS-Datei laesst sich abschalten** (`risSidecar`, Standard
an). Der Datensatz steckt ohnehin **immer** als Anlage `quelle.ris` im PDF —
Abschalten verliert also keine Angabe, nur den bequemen Importweg. Der
Hinweistext in den Einstellungen sagt genau das, statt es zu verschweigen.
Deutsch und Englisch uebersetzt, Chrome-Zweig portiert.

## 2026-08-10 (2) — Quellenangaben vollstaendig ins PDF, RIS-Ausgabe fuer Chrome

**Lueckenanalyse.** Verglichen wurde, welche erfassten Angaben wo landen:
PDF-Info, XMP-Metadaten, RIS-Satz. Ergebnis: **Lizenz, Werkart, Fassung und
Aenderungsdatum standen nur im RIS** (C1, C2, TY), nicht im XMP. Wer die
`.ris`-Datei nicht mitnimmt oder verliert, hatte sie nirgends mehr — obwohl die
Store-Beschreibung "dieselben Felder in den PDF-Metadaten" zusagt.

Ergaenzt: `dc:rights` (Lizenz — das Standardfeld fuer Nutzungsrechte, von
Dokumentenverwaltungen und der Systemsuche gelesen), `dc:type` (Werkart),
`prism:versionIdentifier` (Fassung), `prism:modificationDate`. Gegen eine
vollstaendige Fachquelle geprueft: 18 XMP-Felder werden geschrieben, darunter
DOI in `dc:identifier` **und** `prism:doi`, Journal, Band, Heft, Seiten, ISSN.

**Die RIS steckt bereits im PDF.** Nicht neu, aber wenig bekannt und hier
bestaetigt: Jede Aufnahme mit Quellenangaben traegt `quelle.ris` als
eingebettete Datei. Damit gibt es einen zweiten Weg, der von Chromes Umgang mit
Downloads unabhaengig ist — `pdfdetach -saveall` oder die Anlagen-Ansicht des
Betrachters. Der Subtype der Anlage stand auf `text/plain` und ist jetzt
`application/x-research-info-systems`, damit Literaturprogramme sie beim
Herausholen erkennen.

**Offen und ausdruecklich ungetestet:** Ob der MIME-Wechsel beim separaten
Download in Chrome wirklich `.ris` statt `.txt` liefert, laesst sich nur mit
einer echten Aufnahme im Browser feststellen. Der Weg ueber die eingebettete
Datei funktioniert unabhaengig davon — geprueft: herausgeholt und gelesen.

## 2026-08-10 — Pruefung einer echten Aufnahme: zwei Fehler in den Quellenangaben

**Anlass.** Stichprobe an einer mit 2.33.4 erzeugten Aufnahme
(`platform.kimi.ai/docs/overview`, Chrome).

**Was in Ordnung war.** Metadaten vollstaendig: Titel, Zitation im Subject,
Autor, `source-url`, `captured`, `image-sha256`, eIDAS-Hinweis, Herkunft der
Angaben, Producer mit Version. Textebene 6.315 Zeichen aus dem DOM, saubere
Reihenfolge, Sonderzeichen erhalten. Darstellung originalgetreu: dunkles Thema,
Seitenleiste, Syntaxfarben, keine sichtbaren Naehte, vollstaendig bis zum
Fussbereich.

**Pruefsumme unabhaengig nachgerechnet.** Die im PDF angegebene SHA-256 wurde
gegen die tatsaechlich eingebetteten Bildstroeme geprueft und stimmt exakt.
Wichtig fuer die Methode: `pdfimages` taugt dafuer nicht — es dekodiert neu und
liefert andere Bytes. Nur die rohen Streams vor `endstream` ergeben den Wert.

**Fehler 1 — Koerperschaft wurde wie ein Personenname umgestellt.** Aus
"Kimi API Platform" wurde in der Zitation "Platform, K. A.": das letzte Wort
galt als Nachname, der Rest als Vornamen. `content.js` erkennt den Fall bereits
und setzt `q.koerperschaft`, aber **das Flag wurde nirgends ausgewertet**.
`autorenListe()` nimmt es jetzt entgegen und laesst den Namen stehen. Nach APA
ist die herausgebende Einrichtung der Urheber und wird nicht invertiert.
Gegenprobe: Personennamen bleiben unveraendert, auch der PubMed-Fall
("Graham TA" → "Graham, T. A.").

**Fehler 2 — die RIS-Datei kam als `.txt` an.** Der Code schreibt `.ris`, die
Datei hiess aber `Quickstart_….txt`. Ursache ist der MIME-Typ: mit
`data:text/plain` erzwingt Chrome die passende Endung und benennt um. Jetzt
`application/x-research-info-systems`. Das ist keine Kosmetik — Zotero und
Citavi erkennen `.ris` von selbst, bei `.txt` muss der Nutzer erst umbenennen,
und genau diesen Schritt soll die Datei ersparen. Der Inhalt war korrekt
(TY/AU/TI/LA/UR/Y2/N1/ER).

**Nicht beanstandet:** Zeitanker und sichtbare Herkunftszeile fehlten in der
Aufnahme — beide sind standardmaessig aus, das ist gewolltes Verhalten.

**Offen:** Der MIME-Fix ist nicht gegengeprueft, weil dafuer eine Aufnahme mit
der neuen Fassung in Chrome noetig ist. Beim naechsten Testlauf pruefen, ob die
Datei als `.ris` ankommt.

# CHANGELOG — Full Page PDF Snap

<!-- change-stream:auto-block:2026-09-07:START -->
### 2026-09-07 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 6 Events, generiert 2026-09-08T16:23_

**Aktivitaet:** 0 Datei(en), 6 Tool-Calls (6 Bash), 1 Session(s).

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && git add -A && git -c user.email=<adresse> -c user.name=Bubu89 commit -q -m "Mess`
- `cd ~/repos/full-page-pdf-snap-public && python3 - <<'PYEOF'
p = ".gitignore"
s = open(p, encoding="utf-8").read()
if ".w`
- `cd ~/repos/full-page-pdf-snap-public && git add docs/measurements/mcp-source-capture/index.html && git -c user.email=<ad`
- `cd ~/repos/full-page-pdf-snap-public && node --check worker/mcp.js && timeout 200 node /tmp/test_resolve.mjs 2>&1 | tail`

<!-- change-stream:auto-block:2026-09-07:END -->
<!-- change-stream:auto-block:2026-08-31:START -->
### 2026-08-31 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 1 Events, generiert 2026-09-01T15:18_

**Aktivitaet:** 1 Datei(en), 1 Tool-Calls (1 Write), 1 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/docs/install-extension.py` (1x)

<!-- change-stream:auto-block:2026-08-31:END -->
<!-- change-stream:auto-block:2026-08-18:START -->
### 2026-08-18 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 36 Events, generiert 2026-08-19T20:18_

**Aktivitaet:** 16 Datei(en), 36 Tool-Calls (27 Edit, 8 Write, 1 Bash), 1 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/pdf-writer.js` (6x)
- `full-page-pdf-snap-public/content.js` (5x)
- `full-page-pdf-snap-public/options.js` (3x)
- `full-page-pdf-snap-public/popup.html` (3x)
- `full-page-pdf-snap-public/tests/i18n.test.mjs` (3x)
- `full-page-pdf-snap-public/options.html` (2x)
- `full-page-pdf-snap-public/tests/aufrufe-vorhanden.test.mjs` (2x)
- `full-page-pdf-snap-public/tests/beilagen-garantie.test.mjs` (2x)
- `full-page-pdf-snap-public/pack-chrome.py` (2x)
- `full-page-pdf-snap-public/tests/ladekette.test.mjs` (1x)
- `full-page-pdf-snap-public/chrome-mv3/cdp-vektor.js` (1x)
- `full-page-pdf-snap-public/tests/modus-kette.test.mjs` (1x)
- `full-page-pdf-snap-public/tests/einstellungen-lesbar.test.mjs` (1x)
- `full-page-pdf-snap-public/zitate.js` (1x)
- `full-page-pdf-snap-public/tests/zitationsstile.test.mjs` (1x)
- `full-page-pdf-snap-public/tests/druckformate.test.mjs` (1x)

**Bemerkenswerte Commands:**
- `git commit -q -F - <<'MSG' && git log --oneline -1
Say what lies beside`

<!-- change-stream:auto-block:2026-08-18:END -->


<!-- change-stream:auto-block:2026-08-17:START -->
### 2026-08-17 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 37 Events, generiert 2026-08-18T18:00_

**Aktivitaet:** 19 Datei(en), 37 Tool-Calls (23 Edit, 14 Write), 2 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/zitate.js` (10x)
- `full-page-pdf-snap-public/chrome-mv3/cdp-vektor.js` (7x)
- `full-page-pdf-snap-public/pack-firefox.py` (3x)
- `full-page-pdf-snap-public/PLAN_REICHWEITE_2026-08-17.md` (2x)
- `full-page-pdf-snap-public/tools/nutzung-tabellen.py` (1x)
- `full-page-pdf-snap-public/tools/menschen-gegenprobe.py` (1x)
- `full-page-pdf-snap-public/tools/trichter-analyse.py` (1x)
- `full-page-pdf-snap-public/tools/amo-sichtbarkeit.py` (1x)
- `full-page-pdf-snap-public/M1_AMO_AENDERUNG.md` (1x)
- `full-page-pdf-snap-public/tools/amo-listing-setzen.py` (1x)
- `full-page-pdf-snap-public/tools/klientname-test.js` (1x)
- `full-page-pdf-snap-public/docs/.well-known/mcp/server-card.json` (1x)
- `full-page-pdf-snap-public/tools/beschreibungen-gleichlauf-test.py` (1x)
- `full-page-pdf-snap-public/options.html` (1x)
- `full-page-pdf-snap-public/options.js` (1x)
- `full-page-pdf-snap-public/chrome-mv3/manifest.json` (1x)
- `full-page-pdf-snap-public/background.html` (1x)
- `full-page-pdf-snap-public/tests/android-dateiname.test.mjs` (1x)
- `full-page-pdf-snap-public/tests/zitationsstile.test.mjs` (1x)

<!-- change-stream:auto-block:2026-08-17:END -->
<!-- change-stream:auto-block:2026-08-16:START -->
### 2026-08-16 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 21 Events, generiert 2026-08-17T18:00_

**Aktivitaet:** 14 Datei(en), 21 Tool-Calls (13 Write, 8 Edit), 1 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/texte_howto_pdf.py` (4x)
- `full-page-pdf-snap-public/texte_mitmachen.py` (3x)
- `full-page-pdf-snap-public/texte_crawler.py` (2x)
- `full-page-pdf-snap-public/texte_deutsch_seite.py` (2x)
- `full-page-pdf-snap-public/tools/builder-drift.py` (1x)
- `full-page-pdf-snap-public/tools/seite-neunsprachig.py` (1x)
- `full-page-pdf-snap-public/texte_kompression.py` (1x)
- `full-page-pdf-snap-public/texte_android.py` (1x)
- `full-page-pdf-snap-public/texte_anleitung_pdf.py` (1x)
- `full-page-pdf-snap-public/tools/cf_token.py` (1x)
- `full-page-pdf-snap-public/tools/sprachmeta.py` (1x)
- `full-page-pdf-snap-public/worker/test-sprachwahl.mjs` (1x)
- `full-page-pdf-snap-public/tools/seiten-systematik.py` (1x)
- `full-page-pdf-snap-public/tools/neue-seite.py` (1x)

<!-- change-stream:auto-block:2026-08-16:END -->
<!-- change-stream:auto-block:2026-08-15:START -->
### 2026-08-15 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 2 Events, generiert 2026-08-16T18:00_

**Aktivitaet:** 2 Datei(en), 2 Tool-Calls (2 Write), 1 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/tools/test-crawler-bericht.py` (1x)
- `full-page-pdf-snap-public/worker/test-zaehler.mjs` (1x)

<!-- change-stream:auto-block:2026-08-15:END -->
<!-- change-stream:auto-block:2026-08-14:START -->
### 2026-08-14 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 2 Events, generiert 2026-08-16T10:00_

**Aktivitaet:** 2 Datei(en), 2 Tool-Calls (2 Write), 1 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/tools/zugriffsstatistik.py` (1x)
- `full-page-pdf-snap-public/tools/abnahme.py` (1x)

<!-- change-stream:auto-block:2026-08-14:END -->
<!-- change-stream:auto-block:2026-08-11:START -->
### 2026-08-11 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 1 Events, generiert 2026-08-14T19:40_

**Aktivitaet:** 0 Datei(en), 1 Tool-Calls (1 Bash), 1 Session(s).

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && git add -A && git commit -q -F - <<'MSG' && git log --oneline -1
Redirect the ad`

<!-- change-stream:auto-block:2026-08-11:END -->


<!-- change-stream:auto-block:2026-08-10:START -->
### 2026-08-10 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 38 Events, generiert 2026-08-14T19:40_

**Aktivitaet:** 11 Datei(en), 38 Tool-Calls (26 Edit, 7 Bash, 5 Write), 2 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/docs/site-lang.js` (7x)
- `full-page-pdf-snap-public/pruefe-sprachwahl.py` (7x)
- `full-page-pdf-snap-public/build-bibliography-post.py` (4x)
- `full-page-pdf-snap-public/build-sprachwahl.py` (3x)
- `full-page-pdf-snap-public/build-studierende-post.py` (2x)
- `full-page-pdf-snap-public/build-de-index.py` (2x)
- `full-page-pdf-snap-public/AGENTS.md` (2x)
- `full-page-pdf-snap-public/build-anwendungen-post.py` (1x)
- `full-page-pdf-snap-public/texte_artikel_studierende.py` (1x)
- `full-page-pdf-snap-public/docs/llms-full.txt` (1x)
- `full-page-pdf-snap-public/docs/index.html` (1x)

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && git add -A && git commit -q -F - <<'MSG' && echo "--- committed ---" && git log `
- `cd ~/repos/full-page-pdf-snap-public && git status -sb | head -3 && echo "--- push ---" && timeout 180 git push origin m`
- `cd ~/repos/full-page-pdf-snap-public && git add -A && git commit -q -F - <<'MSG' && git log --oneline -1
Language picker`
- `cd ~/repos/full-page-pdf-snap-public && git status -sb | head -2 && timeout 120 git push origin main 2>&1 | tail -3; ech`

<!-- change-stream:auto-block:2026-08-10:END -->


<!-- change-stream:auto-block:2026-08-08:START -->
### 2026-08-08 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 1 Events, generiert 2026-08-10T10:44_

**Aktivitaet:** 1 Datei(en), 1 Tool-Calls (1 Edit), 1 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/build-sitemap.py` (1x)

<!-- change-stream:auto-block:2026-08-08:END -->


<!-- change-stream:auto-block:2026-08-07:START -->
### 2026-08-07 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 17 Events, generiert 2026-08-10T10:44_

**Aktivitaet:** 9 Datei(en), 17 Tool-Calls (8 Bash, 7 Write, 2 Edit), 2 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/docs/tools/pushdictate/index.html` (1x)
- `full-page-pdf-snap-public/tests/i18n.test.mjs` (1x)
- `full-page-pdf-snap-public/build-i18n-data.py` (1x)
- `full-page-pdf-snap-public/tests/seitenformat.test.mjs` (1x)
- `full-page-pdf-snap-public/tests/sw-robustheit.test.mjs` (1x)
- `full-page-pdf-snap-public/tests/tdz.test.mjs` (1x)
- `full-page-pdf-snap-public/chrome-mv3/result.js` (1x)
- `full-page-pdf-snap-public/tests/android-dateiname.test.mjs` (1x)
- `full-page-pdf-snap-public/tests/quellenangaben.test.mjs` (1x)

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && cat >> .gitignore <<'EOF'

# Betriebsinterna — gehoeren nicht ins oeffentliche R`
- `cd ~/repos/full-page-pdf-snap-public && git commit -q -m "Betriebsinterna aus dem oeffentlichen Repo nehmen, Adresse aus`
- `cd ~/repos/full-page-pdf-snap-public && timeout 90 git push origin main 2>&1 | tail -5; echo "=== Remote-Stand prüfen ==`
- `cd ~/repos/full-page-pdf-snap-public && git rm -q --cached store-texte/*.bak-* 2>/dev/null && echo "  entfernt: 2 Backup`
- `cd ~/repos/full-page-pdf-snap-public && timeout 60 git push -q origin main 2>&1 | tail -2; timeout 30 git fetch -q origi`
- `cd ~/repos/full-page-pdf-snap-public && python3 rechtscheck.py 2>&1 | tail -2
git add docs/notes/installing-you`

<!-- change-stream:auto-block:2026-08-07:END -->


## 2.33.4 — 7. August 2026

**Eine Meldung je Aufnahme, mehr nicht.** Der Hinweis auf eine unvollständige
Erfassung („Hauptbereich: Anfang ok, Ende FEHLT, 1 Lücke(n) [[10873,10899]]")
erscheint auf dem Telefon nicht mehr. Er sagt niemandem etwas, der den Quelltext
nicht kennt, und stand als dritte Benachrichtigung für einen einzigen Vorgang in
der Leiste. Im Protokoll bleibt die Einzelheit erhalten; am Rechner ändert sich
nichts.

**Nachtrag zum Fix aus 2.33.3, jetzt belegt:** Mozilla führt den Fall als
Bug 1766420 — „application/pdf files are not downloaded when an anchor has the
download attribute and a blob: URL as href". Dort steht ausdrücklich, dass
andere Dateitypen nicht betroffen sind. Genau darauf beruht die Umstellung auf
`application/octet-stream`.

## 2.33.3 — 7. August 2026

**Der Klick legte die Datei nicht ab, er navigierte in den PDF-Betrachter.** In
der Adresszeile stand `blob:https://…`, darüber eine Leiste mit einem
Download-Knopf, den man von Hand drücken musste. Firefox kann PDF selbst
anzeigen, und dann gewinnt der eigene Betrachter gegen das `download`-Attribut
des Ankers.

Der Blob trägt jetzt `application/octet-stream` statt `application/pdf`. Einen
Typ, den er nicht darstellen kann, muss der Browser ablegen. Die Endung `.pdf`
im Dateinamen bleibt, das System ordnet die Datei also weiterhin richtig zu.

**Und es wird nachgesehen, statt Erfolg anzunehmen.** Navigiert die Seite trotz
allem, ändert sich ihre Adresse — das prüft das Inhaltsskript nach dem Klick und
meldet den Unterschied zurück. Bisher galt „kein Fehler" als „Erfolg", weshalb
die Meldung „In Downloads gespeichert" auch dann erschien, wenn nichts abgelegt
wurde.

## 2.33.2 — 7. August 2026

**Kein zusätzlicher Reiter mehr, und die Erfolgsmeldung sagt die Wahrheit.**

Das Menü mit dem blauen Aufnahme-Knopf ging nach jedem Browser-Neustart als
eigene Ebene auf. Es wurde zwar abgeschaltet, sobald das Hintergrundskript lädt
— aber das lädt in Firefox erst, wenn ein Ereignis es weckt, nach einem Neustart
also unter Umständen erst durch den Tastendruck selbst. Da stand das Menü schon
offen. Jetzt hängt das Abschalten zusätzlich an `onStartup` und `onInstalled`;
damit sind alle drei Wege abgedeckt, auf denen die Erweiterung in Gang kommt.
Sollte es doch einmal erscheinen, nimmt es sich selbst aus dem Weg: Auf Android
löst es sofort die Aufnahme aus und schließt sich.

**Die Meldung „In Downloads gespeichert" stand auch dann da, wenn nichts
ankam.** Gemeldet am 7.8.2026: Die Benachrichtigung nannte Pfad und Dateinamen,
der Download-Ordner von Firefox war leer. Die entfernte Download-Schnittstelle
meldet weder Erfolg noch Fehler — der Code nahm Erfolg an, weil kein Fehler kam.
Eine Meldung, die etwas Falsches behauptet, ist schlimmer als keine: Sie kostet
den Nutzer die Zeit, in der er die Datei sucht.

Dazu nannte sie einen Pfad mit Unterordner („Full Page PDF Snap/…"), den es auf
Android gar nicht gibt — dort legt die Seite die Datei unmittelbar ab.

## 2.33.0 — 7. August 2026

**Die Download-Schnittstelle existiert in Firefox für Android nicht mehr.** Die
Kompatibilitätsdaten von MDN sind eindeutig: `downloads`, `downloads.download`
und `downloads.onCreated` tragen dort `version_added: 48` und
`version_removed: 79`. Sie wurden aus der Android-Fassung entfernt. Deshalb
bewirkte jeder Aufruf nichts, deshalb löste sich das Versprechen nie auf,
deshalb blieb `onCreated` stumm — beides am Gerät gemessen.

Damit war die ursprüngliche Entscheidung im Code — auf Android nicht
herunterzuladen — richtig. Falsch war nur der Umweg, der daraus folgte: erst ein
namenloser Reiter, dann eine Ergebnisseite mit Schaltflächen, die ihrerseits
nicht taten, was sie versprachen.

**Der Weg, der ohne die Schnittstelle auskommt:** Das Inhaltsskript der
aufgenommenen Seite klickt einen Anker mit `download`-Attribut. Das ist
gewöhnliches Web und funktioniert in jedem Browser. Es läuft in der Seite, in
der die Aufnahme entstand — also genau dort, wo der Nutzer ohnehin steht, ohne
neuen Reiter. Die Bytes gehen als strukturierte Kopie durch die
Nachrichtenschicht, nicht als Zeichenkette.

Auf Android entfallen damit auch die drei Beidateien (RIS-Datensatz, Linkkarte,
Verlagsdatei): Sie liefen über dieselbe Schnittstelle und wären still verpufft.
Die Angaben stecken ohnehin im PDF selbst — als Anhang und in den
Dokumenteigenschaften.

**Statt drei Meldungen nur noch eine.** Der Fehlerzweig warf zusätzlich, worauf
der obere Handler ein zweites Mal meldete; dazu kam der Hinweis auf eine
unvollständige Erfassung. In der Leiste standen drei Benachrichtigungen für
einen Vorgang, zwei davon sagten dasselbe.

Am Rechner bleibt alles unverändert — dort funktioniert die Schnittstelle, und
der Unterordner wird weiter verwendet.

## 2.32.2 — 7. August 2026

**Der Download hing, weil auf eine Antwort gewartet wurde, die nie kommt.** Die
sichtbar gemachte Diagnose aus 2.32.1 hat es gezeigt: `TIMEOUT_A1-Android_30000ms`.
`downloads.download()` schlägt in Firefox für Android nicht fehl — es antwortet
überhaupt nicht. Der Vorgang geht an den System-Download-Dienst, und das
Versprechen löst sich nicht auf. Wer darauf wartet, wartet endlos und wertet am
Ende einen laufenden Download als Fehlschlag.

Jetzt wird angestoßen und getrennt davon zugesehen, ob ein Vorgang entsteht:
`downloads.onCreated` meldet das binnen Sekundenbruchteilen, unabhängig davon,
ob die Antwort je kommt. Das Versprechen wird nur noch protokolliert, damit ein
echter Fehler nicht still verschwindet.

**Auf Android gibt es keine Ergebnisseite mehr.** Aufnahme, Download, fertig —
mit Ton und Benachrichtigung im Ursprungsreiter. Die Seite mit „Herunterladen"
und „Weiterleiten" war als Rettung gedacht und wurde zur eigenen Fehlerquelle:
ein Reiter, den niemand wollte, mit Schaltflächen, die nicht taten, was sie
versprachen. Kommt der Download nicht zustande, bleibt eine Meldung mit dem
Grund — kein Reiter, der Betrieb vortäuscht. Ein Tippen auf die Benachrichtigung
öffnet die abgelegte Datei; von dort bietet Android sein eigenes Teilen-Menü an.

Am Rechner bleibt die Ergebnisseite unverändert.

**Zur Vorgeschichte:** Drei Vermutungen gingen dem voraus — Android könne nicht
herunterladen, der Unterordner sei schuld, der Dateiname sei ungültig. Die
ersten beiden waren falsch, die dritte war ein echter, aber anderer Fehler.
Gefunden wurde die Ursache erst, als der Grund auf dem Gerät sichtbar gemacht
wurde, statt nur ins Protokoll zu laufen.

## 2.32.1 — 7. August 2026

**Der Dateiname konnte den Download selbst verhindern.** Seit der Titel im
Namen steht, kommt darin vor, was Seiten eben im Titel führen — eine Aufnahme
hieß „Online Apotheke für Deutschland ▷ Shop Apotheke_…", mit einem Symbol aus
dem Pfeil-Block. Die Bereinigung entfernte bisher nur die klassisch verbotenen
Zeichen. Die Dokumentation der Download-Schnittstelle nennt darüber hinaus
Pfadteile, die mit einem Punkt beginnen oder enden, ausdrücklich als Fehlerfall;
Steuerzeichen und Symbole aus höheren Unicode-Blöcken sind auf
Android-Dateisystemen ebenfalls heikel. Ein Name, den die Schnittstelle
ablehnt, ließ die ganze Aufnahme in den Rückfall laufen — und das sah aus wie
„der Download geht auf Android eben nicht".

Entfernt werden jetzt Steuerzeichen, Pfeile, Symbole und Emoji sowie Punkte am
Rand. Umlaute und Akzente bleiben: „Café Résumé Über" ist ein gültiger
Dateiname, „▷" ist keiner.

**Und der Grund eines Fehlschlags wird sichtbar.** Bisher stand er nur im
Protokoll — auf dem Telefon kommt niemand daran. Über mehrere Fassungen hinweg
blieb deshalb unklar, warum das PDF nicht in der Ablage landete, und es wurde
am Symptom gearbeitet statt an der Ursache. Die Ergebnisseite nennt den Grund
jetzt im Klartext.

## 2.32.0 — 7. August 2026

**Auf Android wird wieder heruntergeladen — der Reiter entfällt.** Das PDF
landet unter seinem Namen direkt im Download-Ordner, im Ursprungsreiter meldet
ein kurzer Ton, dass es fertig ist, und die Benachrichtigung nennt den Dateinamen.

Der Download-Weg war auf Android früher aufgegeben worden, weil er
„regelmäßig scheiterte". Diese Begründung war falsch. Nicht die Plattform war
das Hindernis: Firefox für Android beherrscht `downloads.download` durchaus —
was scheiterte, war der **Unterordner** im Dateinamen, den die Android-Fassung
nicht kennt. Wird nur der bloße Name übergeben, läuft es. Dazu kam eine
Zeitgrenze von fünf Sekunden, die für eine mehrere Megabyte große Aufnahme zu
knapp war; sie steht jetzt bei dreißig.

Aus einer falsch gestellten Diagnose war so ein Umweg entstanden, der immer
neue Folgefehler nach sich zog: erst der namenlose Reiter, dann die
Ergebnisseite mit Schaltflächen, die ihrerseits nicht taten, was sie
versprachen. Der Umweg ist jetzt fort.

Die drei Beidateien — RIS-Datensatz, Linkkarte und Verlagsdatei — werden auf
Android ebenfalls ohne Unterordner abgelegt; sonst hätten sie am selben
Hindernis gescheitert wie zuvor das PDF.

Die Ergebnisseite bleibt als Rückfall, falls der Download doch einmal nicht
durchgeht. Neue Meldung `androidGespeichert` in allen neun Sprachen.

## 2.31.20 — 7. August 2026

**„Herunterladen" lud nicht, „Weiterleiten" führte nicht zur App-Auswahl.**
Beides auf dem Telefon beobachtet, und beides hatte dieselbe Wurzel: Die
Ergebnisseite holt sich die Bytes per `fetch` aus einer `data:`-URL, die bei
einer 6-MB-Aufnahme über acht Megabyte groß wird. Ging das aus, blieben Blob
und Datei leer — und **beide** Schaltflächen fielen auf denselben Notweg
zurück, der bloß einen Reiter mit dem PDF öffnet. Für den Nutzer sah es so aus,
als täte „Herunterladen" etwas völlig anderes als angeschrieben, und man musste
dort von Hand noch einmal speichern.

Die Seite braucht die Bytes jetzt nicht mehr doppelt: Der Anker lädt die
Adresse aus dem Hintergrund unmittelbar — in Chrome eine `data:`-URL, in
Firefox eine `blob:`-URL derselben Herkunft. Kein `fetch`, kein zweiter
Speicherabzug.

Keine der beiden Schaltflächen öffnet noch einen Reiter. Sind die Daten
wirklich fort, wird das gesagt statt kaschiert. Kann der Browser keine Dateien
an andere Apps übergeben — Firefox kann es bis heute nicht —, legt
„Weiterleiten" die Datei ab und nennt den Weg: aus der Ablage heraus bietet
jedes Android-System sein Teilen-Menü an. Der neue Hinweis steht in allen neun
Sprachen.

## 2.31.19 — 7. August 2026

**Derselbe Mangel steckte ein zweites Mal in der Ergebnisseite.** In 2.31.18
war der Aufnahmeweg repariert, das Antippen der Vorschau nicht: Es öffnete die
`blob:`-URL im Reiter, und die trägt so wenig einen Dateinamen wie eine
`data:`-URL. Wer das PDF von dort über den Browser sicherte, bekam wieder
„document.pdf". Genau so entstand `document(11).pdf`, obwohl 2.31.18 bereits
lief — die Dokumenteigenschaften waren darin schon vollständig richtig, nur der
Dateiname nicht.

Auf Android führt das Antippen jetzt über den benannten Weg. Angesehen wird das
PDF weiterhin — Android bietet die geladene Datei in der Leiste zum Öffnen an,
nur eben unter ihrem Namen. Am Rechner bleibt es beim Öffnen im Reiter, dort ist
die Datei ohnehin schon benannt abgelegt.

Ebenfalls geändert: Beim Herunterladen wird auf Android gar nicht mehr erst die
Download-Schnittstelle versucht. Sie ist dort häufig nicht verfügbar, und wenn
sie es ist, scheitert sie mitunter still — dann greift auch kein `catch`, und
die Datei landet ohne Namen. Die Ankerlogik stand an drei Stellen im Code und
steht jetzt an einer.

## 2.31.18 — 7. August 2026

**Auf Android bekommen Aufnahmen wieder ihren Namen.** Im Testordner lag
`document(10).pdf`, während dieselbe Fassung am Rechner den sprechenden Namen
schrieb. Die Namensbildung war nicht schuld — sie lief korrekt. Der Weg danach
war es: Das fertige PDF wurde als nackte `data:`-URL im Reiter geöffnet, und
eine solche URL trägt keinen Dateinamen. Der Browser vergibt dann seinen
eigenen, aufsteigend durchnummeriert. Jetzt öffnet Android die Ergebnisseite;
sie kennt den Namen und hängt ihn beim Herunterladen an. Fällt der
Download-Zweig aus — auf dem Telefon ist er oft nicht verfügbar —, greift ein
Anker mit `download`-Attribut, der als einziger dort den Namen trägt.

**Der Dateiname nennt jetzt den Titel.** Bisher lautete die Voreinstellung
`{site}_{date}_{time}_{n}` — Website, Datum, Uhrzeit, laufende Nummer. Wer eine
Aufnahme ein Jahr später wiederfand, sah daran nicht, worum es ging. Sie lautet
jetzt `{title}_{site}_{date}_{time}`, und der Titel kommt aus den
Verlagsangaben der Seite statt aus dem Fenstertitel: Letzterer trägt fast immer
Zusätze wie „ - PubMed" mit, die im Namen nur Platz kosten. Die Titellänge
steigt von 40 auf 60 Zeichen — bei 40 brach der Titel mitten im Wort ab.

Bestehende Installationen ziehen beim Update mit, aber nur, wenn Vorlage und
Länge nie angepasst wurden. Ein selbst gewähltes Muster ist eine Entscheidung
und wird nicht überschrieben.

**Die Quellenangaben sind jetzt auffindbar, nicht nur vorhanden.** Adresse,
DOI, Band und Jahr standen bisher als Fließtext in den Stichwörtern
beziehungsweise in der Zitation — daraus kann kein Betrachter und kein
Literaturverwaltungsprogramm eine einzelne Angabe herauslösen, und einen
XMP-Strom, aus dem Citavi, Zotero und Mendeley lesen, hatte die Datei gar
nicht. Jetzt trägt jedes PDF einen XMP-Strom mit Dublin Core und PRISM sowie
zwölf eigene Felder im Dokument-Informationsblock, die Acrobat unter
„Benutzerdefiniert" anzeigt. `pdfinfo` meldet für beides „yes" statt „no".

Dabei fiel ein zweiter Fehler auf: Der ganze Block hing an der Bedingung, dass
eine Prüfsumme vorliegt. Ohne sie verlor die Datei auch ihre Quell-Adresse,
obwohl beides nichts miteinander zu tun hat.

Die Dokumenteigenschaften waren davon nie betroffen: Titel, Autoren, Zitation
mit DOI, Quell-Adresse, Prüfsumme und Aufnahmezeit standen auch in den
Android-Aufnahmen vollständig drin.

## 2026-08-07 — Kontaktadressen laufen ueber die eigene Domain

**Der Befund.** Kontakt und Sicherheitsmeldungen liefen ueber eine private
Adresse einer fremden Domain, die einen Namen trug. Auf einer Seite, die
ausdruecklich unter Pseudonym veroeffentlicht, ist das ein Widerspruch. Die
Rechtspruefung im Repo wies zwei Fundstellen aus — es waren sechs. Sie hatte
nur `/about/` durchsucht, nicht `.well-known/` und nicht das
Wurzelverzeichnis. Ein Pruefer, der einen Teil des Bestands nicht ansieht,
meldet nicht „unvollstaendig", sondern „sauber".

**Was jetzt gilt.** `contact@provinglab.dev` fuer allgemeine Post,
`security@provinglab.dev` fuer Sicherheitsmeldungen — eine eigene Adresse,
weil RFC 9116 das vorsieht und eine Meldung nicht im allgemeinen Eingang
untergehen soll. Beide werden ueber Cloudflare Email Routing an das Postfach
der Domaininhaberschaft weitergeleitet.

**Was das am DNS kostete.** Die Zone war bewusst als Nicht-Mail-Domain
gehaertet: Null-MX nach RFC 7505, `v=spf1 -all`, DMARC `p=reject`, DKIM mit
leerem Schluessel. Fuer den Empfang musste der Null-MX weichen. SPF und DMARC
blieben unveraendert streng — sie regeln, wer im Namen der Domain *sendet*,
und daran aendert eine Weiterleitung nichts.

**Geprueft, nicht angenommen.** Vor der Veroeffentlichung gingen echte Mails
an beide Adressen. Cloudflare meldet fuer beide `delivered`. Erst danach
wurden die sechs Fundstellen umgestellt — eine tote Adresse in `security.txt`
waere schlechter gewesen als die private, die vorher dort stand.


## 2026-08-05 — Zeitanker: eine Zeitangabe, die ohne die Geraeteuhr auskommt

**Die Luecke.** Die Fussnote sagte bisher zu Recht: *„Time from device clock."*
Wer eine Aufnahme rueckdatieren will, muss nichts brechen — er stellt die Uhr.
Damit war die Zeitangabe der schwaechste Teil des Belegs.

**Das Verfahren.** Vor dem Speichern wird ein oeffentlicher Zufallswert des
drand-Netzes geholt (League of Entropy: Cloudflare, EPFL, Protocol Labs u. a.;
threshold-BLS, 3-Sekunden-Takt) und in die Aufnahme geschrieben. Diesen Wert
konnte vorher niemand kennen — die Aufnahme ist also nicht aelter als seine
Runde. Die Fussnote zeigt jetzt zusaetzlich `not before <Zeit> (drand r<Runde>)`,
die PDF-Metadaten tragen Runde, Zufallswert, Zeit und einen Stempel-Hash ueber
Bild **und** Herkunftsangaben.

**Keine neue Berechtigung.** `api.drand.sh` sendet `Access-Control-Allow-Origin: *`,
der Abruf laeuft ohne `host_permissions`. Die Liste bleibt bei `activeTab` — das
Versprechen „verlangt fast nichts" haelt. Standard ist **aus**: es ist der
einzige Netzzugriff der Erweiterung, und er findet nur statt, wenn er verlangt
wurde. Gesendet wird nichts; ein GET holt einen oeffentlichen Wert ab. Faellt
der Abruf aus, wird die Aufnahme ohne Anker gespeichert statt zu scheitern.

**Ehrlichkeit in der Fussnote.** Mit Anker stimmt „Time from device clock" nicht
mehr als ganze Wahrheit. Es gibt deshalb einen zweiten Hinweistext: *„'Not before'
comes from a public drand beacon; 'captured' from this device's clock."* Der Rest
der Einschraenkung bleibt — ein Anker sagt nichts darueber, ob die Seite zeigte,
was sie zeigt, und macht die Datei nicht zu einem qualifizierten Zeitstempel
nach eIDAS.

**Drei Fehler, die erst der Test zeigte:**

1. *Rundennummer riss am Rand ab.* Der Platz fuer die Fussnote wurde geschaetzt
   (46 Zeichen), der Ankertext ist aber 60 lang. Im PDF stand `r3104519` statt
   `r31045196` — das sieht wie ein anderer Wert aus und laesst jede Pruefung
   scheitern. Die festen Teile werden jetzt **gemessen** statt geschaetzt.
2. *Der laengere Hinweistext wurde mittendrin abgeschnitten* („not f...d' does.")
   und war damit schlechter als gar keiner. Auf 216 Zeichen gekuerzt, gegen die
   verfuegbaren 222 geprueft.
3. *Der Chrome-Service-Worker waere gestorben.* `importScripts` laedt
   `zeitanker.js`, `port.py` kopierte die Datei aber nicht — derselbe Fehler wie
   frueher bei `pdf-writer.js`. Neben dem Eintrag in `COPY_AS_IS` prueft `port.py`
   jetzt nach jedem Lauf, dass alle per `importScripts` geladenen Dateien auch
   existieren, und bricht sonst mit Fehler ab.

**Verifiziert:** End-to-End ein echtes PDF erzeugt (1280 px Seite, echter
drand-Abruf), Metadatenfelder ausgelesen, Fusszeile gerendert und per Sichtpruefung
kontrolliert — `not before 2026-08-05 16:10:57 +02:00 (drand r31045231)` steht
vollstaendig da. Das Add-on-Modul rechnet **bitgleich** zur Python-Referenz in
`~/repos/proof-stamp`, ohne die eine am Handy erzeugte Aufnahme am PC nicht
pruefbar waere. Beide Zweige syntaktisch geprueft, Chrome-Port ohne Fehler.

**Noch offen:** Die BLS-Signatur des Beacons wird nicht geprueft (WebCrypto kann
BLS12-381 nicht, es braeuchte `@noble/curves`) — bis dahin verlaesst sich das
Erzeugen darauf, dass der abgefragte Host ehrlich ist. Die Obergrenze
(Bitcoin-Anker via OpenTimestamps) ist im Prototyp getestet, aber noch nicht
eingebaut. Uebersetzt sind bisher nur Deutsch und Englisch; die anderen sieben
Sprachen fallen auf den englischen Text im HTML zurueck.

## 2026-08-04 — Vorgegebene Einstellungen, und Vorlagen zum Kopieren

**Die Luecke.** `recommend_settings` sagt einem Agenten seit heute, welche
Einstellung zu welcher Quelle passt. Anwenden konnte er sie nicht: Die
Erweiterung las ausschliesslich `storage.local`, und das faellt nur ueber die
Optionsseite — also ueber Klicks, die ein Agent ohne Eingabe-Ebene nicht hat.

**Behoben.** `getSettings()` liest jetzt zusaetzlich `storage.managed`.
Vorrang: vorgegeben schlaegt lokal schlaegt Voreinstellung. In Firefox kommen
die Werte aus `policies.json` unter `3rdparty.Extensions`, in Chrome aus der
Unternehmensrichtlinie — **dieselbe Datei, die die Erweiterung installiert,
stellt sie damit auch ein.**

**Neu: `vorlagen/`.** Drei Dateien zum Kopieren, jede installiert und
konfiguriert in einem Zug:

- `firefox-policies.json` — ExtensionSettings mit `install_url` plus die
  Einstellungen des Profils *citation*
- `chrome-external-extension.json` — der Marker, mit dem Chrome die Fassung
  selbst aus dem Web Store holt
- `chrome-managed-settings.json` — die Einstellungen fuer die
  Chrome-Richtlinie

**Praktisch geprueft, nicht nur geschrieben.** Die Firefox-Vorlage in ein
Verzeichnis gelegt, Firefox headless gestartet, 25 Sekunden gewartet: Die
Erweiterung stand als 2.26.0 im Profil, aktiv, `location: app-profile`. Kein
Klick, kein Fenster.

**Was daran noch nicht geprueft ist:** ob die `3rdparty`-Werte ankommen. Die
Store-Fassung 2.26.0 kennt `storage.managed` noch nicht — das steht erst in
2.28.0, und die ist in keinem Store. Bis dahin werden die Werte ignoriert,
ohne Schaden anzurichten.

## 2026-08-04 — Zwei Bildfilter und eine Farbtiefe-Einstellung (2.28.0)

**Was.** Die Aufnahme bettet nicht mehr grundsaetzlich JPEG ein. Je Kachel wird
verglichen und der kleinere Weg genommen — `DCTDecode` oder `FlateDecode`. Dazu
eine neue Einstellung *Colour and file size* mit drei Stufen.

**Warum.** Die eigene Messung vom 1. August: 6,7 MB gegen 1,1 MB beim
Druckexport. Die Erweiterung encodierte mit `jpegQuality: 0.92` — ein Wert, der
offenbar gesetzt und nie gemessen wurde, und nicht einmal einstellbar war.

**Gemessen, an zwei Seiten zu 1400x3200 px:**

| | Textseite | Bildseite |
|---|---|---|
| JPEG 0.92 (bisher) | 1327 kB | 684 kB |
| Flate, Farbe | **416 kB** | 2669 kB |
| Flate, Graustufen | 243 kB | 570 kB |
| Flate, Schwarzweiss | **113 kB** | 375 kB |

Das Verhaeltnis dreht sich mit dem Material — deshalb wird verglichen statt
umgestellt. Flate ist dabei verlustfrei.

**Die Farbtiefe kostet keine Texterkennung.** Tesseract 5.3.4 auf derselben
Textseite: 987 Woerter in Farbe, **989 in Schwarzweiss**, 99,9 % Uebereinstimmung.
Die Datei faellt dabei auf 8,5 % des bisherigen JPEG. Auf einer Bildseite bricht
Schwarzweiss ein (SSIM 0,199) — deshalb bleibt Farbe die Voreinstellung und die
Wahl beim Nutzer.

**Was beim Umbau fast schiefging.** Drei Stellen lasen weiter `jpegBytes`,
darunter `bilddatenPruefsumme`. Die SHA-256-Summe waere ueber ein leeres Feld
gelaufen — die Herkunftszeile im PDF haette weiter dagestanden und nichts mehr
belegt. Gefunden beim Durchsehen, nicht beim Testen; deshalb gibt es jetzt
`tests/bildfilter.test.mjs` mit neun Faellen, die pruefen, was im PDF steht,
nicht ob der Aufruf durchlaeuft.

**Die Quellenangaben bleiben unberuehrt.** Textebene, Metadaten und Bild sind
drei getrennte PDF-Objekte; der Filterwechsel aendert eine Zeile im XObject.
RIS-Datei und Pruefsumme liegen ohnehin ausserhalb des PDFs.

**Was geprueft und verworfen wurde.** MRC (ITU T.44) erreicht Faktor 8 bis 10,
setzt aber JBIG2 voraus — und JBIG2 ersetzt aehnliche Zeichen durch dasselbe
Muster, mit dokumentierter Ziffernverwechslung. Fuer ein Werkzeug, dessen
Ausgabe als Beleg dient, disqualifizierend. WebP und AVIF kennt PDF nicht.
JPEG 2000 und JBIG2 kann kein Browser encodieren. mozjpeg per WASM waere
moeglich (`wasm-unsafe-eval` steht in Chromes Mindest-CSP) und bringt 10 bis
20 % dort, wo Flate nichts bringt — offen ist, ob es im Service Worker laeuft.

Rohdaten: `docs/data/2026-08-04-kompression-aufnahme.json`.

## 2026-08-04 — DOI aus der Adresse: 10 von 20 werden 14 (#16, #17)

**Was.** Der Endpunkt leitet Kennungen jetzt deterministisch aus der Adresse
ab, wenn die Seite selbst nicht antwortet oder nichts deklariert: SSRN
(`abstract_id` → `10.2139/ssrn.<id>`), OECD (Adress-Slug → `10.1787/<slug>`)
und EUR-Lex (CELEX → Cellar, die Linked-Data-Schnittstelle des Amts fuer
Veroeffentlichungen). Worker 1.15.1.

**Warum.** Vier Adressen der Zwanzig-Quellen-Messung lehnten jeden Client ab
(403 aus zwei unabhaengigen Netzen). Zwei davon trugen ihre DOI in der
Adresse — nur nicht in der Form `10.xxxx/`, die der Endpunkt suchte. EUR-Lex
trug die CELEX-Nummer. Alle drei Wege wurden vor dem Bau gegen Crossref bzw.
Cellar verifiziert; drei Alternativen wurden geprueft und verworfen
(ScienceDirect-PII ohne Crossref-Treffer, MDPI-DOI nicht ableitbar, COinS
traegt nur eine von elf Plattformen, SSOARs Bot-Wand deckt auch die API).

**Wie und Ergebnis.** Neue Funktion `kennungAusAdresse` mit strikten Mustern
(kein Raten), Cellar-Abruf ueber die sprachliche Fassung (`.<ISO-639-2>` —
das Voll-Objekt ist 61 MB ohne Titel). `note` sagt ueberall: aus der Adresse
abgeleitet, nicht von der Seite gelesen. `complete` akzeptiert jetzt
Korperschaften ohne Personenverfasser (Rechtsakte). Acht neue Tests, 34/34
gruen.

**Nachmessung (gleiche 20 Adressen, gleiche Methode):** 10/20 → **14/20**.
Neu vollstaendig: SSRN, OECD, EUR-Lex (ueber die Ableitung) und Zenodo
(fruehere Endpunkt-Verbesserung). Uebrig: ScienceDirect, MDPI (Waende ohne
ableitbare Kennung), SSOAR (Wand auch ueber API), statistik.at, wko.at,
derstandard.at (deklarieren nichts). Rohdaten
`2026-08-04-reading-list-to-bibliography-nach-ableitung.json`, der Beitrag
nennt alle drei Laeufe nebeneinander.

## 2026-08-03 — Rohdaten-Pruefung, deutsche Plattformen, und ein Ende der stillen Waende (#9, #10)

**Was.** Drei zusammenhaengende Arbeiten: (1) `docs/data/schema.json` und
`tools/daten-pruefen.py` pruefen ab jetzt jeden Datensatz vor der
Veroeffentlichung — blockierend in der Pipeline. (2) Neue Messung
`/measurements/de-plattformen/`: elf Plattformen, die ein Studierender im
deutschsprachigen Raum tatsaechlich zitiert. (3) Der Endpunkt nutzt jetzt die
Maschinenschnittstellen der Plattformen selbst (OAI-PMH, SRU), wenn die
HTML-Seite nichts Lesbares liefert.

**Warum.** (1) Zwei fehlerhafte Datensaetze fielen bisher nur zufaellig auf —
`per_source: []` trotz Einzelwerten im Beitrag, eine kopierte Beschreibung.
(2) Von 18 gemessenen Plattformen war genau eine deutschsprachig. (3) Der
Vergleich mit Citoid zeigte die Luecke: Zotero-Übersetzer nutzen seitenspezifisches
Wissen; Repositorien bieten mit OAI-PMH und SRU dafuer eine offizielle,
wandfreie Schnittstelle — dieselbe Institution, kein Dritter erfaehrt etwas.

**Wie und Ergebnis.**

- **Schema aus dem Bestand abgeleitet**, nicht erfunden: drei vorgefundene
  Formate (kanonisch, historisch-en, historisch-de) werden abgebildet statt
  aufgeweicht; jedes Pflichtfeld traegt eine Begruendung. Zusatz-Checks aus
  den Vorfaellen: leeres `per_source` trotz Einzelwerten, wortgleiche
  `question` ohne `counterpart`-Verweis. Abweichungen werden gemeldet, nie
  an den Dateien repariert. Erster Lauf: 0 Fehler im Bestand — und er fand
  sofort einen echten Fall in einem neuen Datensatz (fehlendes Datumsfeld).
- **Messung 4/11.** Vollstaendig: PsychArchives, peDOCS, Springer Link,
  Nomos. Fehlschlaege zuerst genannt, mit Grund: SSOAR (Schranke statt
  Datensatz — als Kontrolle im Lauf), OPUS (einzige harte Sperre im strengen
  Kriterium), DNB (clientseitig gerendert), beck-online (Anmeldeschirm),
  openJur (nur Aktenzeichen), Statistik Austria und Destatis (volle Seite,
  kein Jahr deklariert). Rohdaten `2026-08-03-de-plattformen.json`,
  zweisprachiger Beitrag.
- **Fallback in `worker/mcp.js` (1.13.1):** Greift nur wenn Seite UND
  DOI-Registrierung scheitern: DNB ueber SRU (services.dnb.de), OPUS 4 und
  PsychArchives ueber OAI-PMH. `source` nennt die Schnittstelle ehrlich;
  nichts wird ergaenzt, was die Schnittstelle nicht liefert. Fuenf neue
  Tests, 26/26 gruen. **Nachmessung: 5/11** — die DNB kommt jetzt
  vollstaendig ueber SRU. OPUS bleibt offen (Datensatz im OAI der Instanz
  nicht vorhanden). Der erste Lauf bleibt der Befund des Tages; die
  Nachmessung steht daneben (`2026-08-03-de-plattformen-nach-fallback.json`).

**Grenze ehrlich:** SSOAR, beck-online, openJur und die Statistik-Seiten
ruehren sich nicht — dort fehlt keine Schnittstelle, sondern die Seite
deklariert nichts bzw. verlangt eine Anmeldung. Das bleibt der Browser-Weg
der Erweiterung.

## 2026-08-03 — Abnahme aller Agenten-Werkzeuge, und was sie fand

**Neu: `tools/agenten-abnahme.py`.** Ruft jedes Werkzeug auf, das ein Agent hier
benutzen soll — mit echten Argumenten — und prueft eine Bedingung an den
**Inhalt**, nicht am Statuscode. Ein Endpunkt, der 200 und einen leeren
Datensatz liefert, besteht jeden Verfuegbarkeitstest und ist trotzdem kaputt.
29 Pruefungen: sechs MCP-Werkzeuge, zehn Auffindbarkeits-Dateien, sieben
Faehigkeiten, die Markdown-Aushandlung und der haeufige Irrtum, einen
Werkzeugnamen fuer eine Adresse zu halten.

**Ein echter Defekt, und es war der wichtigste.** Die Regel, die diese Seite
ueberall propagiert, lautet: *lies das `complete`-Feld, nie den Titel allein.*
Der Endpunkt hielt sich nicht daran. Bei einer harten Ablehnung — HTTP-Fehler,
Nicht-HTML, leerer Koerper — fehlte das Feld **ganz**. Ein Agent, der auf
`complete === false` prueft, sah `undefined`: weder wahr noch falsch. Drei
Rueckgabewege, alle korrigiert. Worker 1.15.0.

**Zwei Faehigkeiten ohne Beschreibung.** `capture-a-source` und
`install-as-a-counted-user` hatten kein Frontmatter und standen deshalb mit
leerer `description` im Skill-Index — sie waren da und sagten nicht, wofuer sie
gut sind. Ergaenzt; `build-agent-discovery.py` meldet den Fall jetzt beim Bauen.

**Zwei gemeldete Defekte waren keine — beide meine.** Die Abnahme schickte `id`
an `get_measurement_data`, das `dataset` erwartet und einen `.json`-Dateinamen;
und einen Messungsnamen an `get_method`, das Skill-Namen kennt. Der Endpunkt
antwortete beide Male mit einer Fehlermeldung, die genau das sagte, und die
Abnahme wertete das als Ausfall. Eine Pruefung, die das `inputSchema` nicht
liest, misst sich selbst. Beide Faelle stehen als Kommentar in der Datei.

**Stand nach dem Lauf:** 29 von 29. Alle sechs MCP-Werkzeuge liefern
brauchbare Antworten in 0,14 bis 0,54 s, alle zehn Auffindbarkeits-Dateien
tragen den erwarteten Inhalt, alle sieben Faehigkeiten sind abrufbar, die
Markdown-Aushandlung greift, und `/open_work` weist den Weg zum richtigen
Aufruf statt auf ein blankes 404.

## 2026-08-03 — Was ein WordPress-Plugin taete, als Pruefung im Repository

**Die Ausgangsfrage war nach WordPress-Werkzeugen.** Diese Seite ist kein
WordPress: statisches HTML auf GitHub Pages hinter Cloudflare. Yoast, Rank
Math, All in One SEO und Wordfence setzen alle WordPress voraus. Was sie
leisten, laesst sich aber nachbilden — und besser, weil eine Pruefung im
Repository die Auslieferung anhalten kann, waehrend ein Plugin nur eine Ampel
im Redaktionsfenster zeigt.

**Neu: `tools/seo-pruefen.py`.** Titel- und Beschreibungslaengen (Yoast), eine
H1 je Seite (Yoast), Canonical (alle), strukturierte Daten (Rank Math),
verwaiste Seiten (Link Whisper), Bilder ohne Alternativtext, und die
Sicherheits-Kopfzeilen der Live-Seite (Wordfence, Sucuri). In der CI:
fehlende Canonicals und Titel blockieren, alles andere warnt.

**Google Analytics wurde bewusst nicht eingebaut.** Die Datenschutzerklaerung
sagt woertlich, die Seite setze keine Cookies und binde keine Analytik-
Bibliothek ein. Ein Analytics-Skript wuerde diese Zusage brechen, in der EU
eine Einwilligung erfordern und der Seite ein Banner aufzwingen — fuer Zahlen,
die serverseitig ohnehin vorliegen (`tools/crawler-bericht.py`). Ebenfalls
weggelassen: Keyword-Dichte und Lesbarkeitsindex. Beides misst nicht, was es
zu messen vorgibt.

**Sechzehn der zwanzig ersten Meldungen waren Fehler des Pruefers.**

- Drei Seiten ohne H1 und ohne Beschreibung sind **umgezogene Adressen**, die
  der Worker mit 301 beantwortet — ihre Dateien erreichen nie einen Leser. Der
  Pruefer liest die Weiterleitungstabelle jetzt aus `worker/mcp.js` und nimmt
  sie aus.
- Sieben Seiten mit „zwei H1" sind **zweisprachig**: beide tragen `data-lang`,
  sichtbar ist immer nur eine. Gezaehlt werden jetzt nur H1 ohne
  Sprachkennzeichnung.

Das ist Regel 4 in Reinform: Wenn eine Pruefung zwanzig Befunde meldet, ist
zuerst die Pruefung verdaechtig.

**Der eine echte Befund.** `/anleitung/webseite-als-pdf-speichern/` war von
**nirgendwo** verlinkt. Die deutschsprachige Uebersicht `/deutsch/` verwies auf
die *englische* Anleitung, und die deutsche Fassung existierte nur in der
Sitemap. Fuer Suchmaschinen ist eine Seite ohne eingehenden Verweis praktisch
nicht vorhanden — und ausgerechnet die deutschsprachige Zielgruppe steht in
AGENTS.md als der wertvollste offene Bereich. Behoben.

**Sicherheit: nichts zu tun.** Geprueft wurden die ausgelieferten Kopfzeilen —
HSTS, CSP mit `default-src 'self'`, `frame-ancestors 'none'` und
`object-src 'none'`, Cross-Origin-Opener-Policy, Permissions-Policy,
Referrer-Policy, X-Content-Type-Options. Alle gesetzt. Die Scans aus den Logs
(`/wp-login.php`, `/.git/HEAD`, `/keys.json`, `/terraform.tfvars`, `/.env`)
laufen samt und sonders ins Leere; jeder Pfad einzeln nachgeprueft, alle 404.

## 2026-08-03 — Der Anreiz war behauptet, jetzt ist er gemessen

**Die Luecke.** Alle bisherigen Zahlen sagten, wie *schnell* der Endpunkt ist —
0,4 s je Quelle, 8,1 s fuer zwanzig. Keine sagte, was die **Alternative**
kostet. Ein Agent zahlt aber nicht in Sekunden, sondern in Kontext, und ohne
Gegenzahl war jede Aussage ueber den Nutzen unbelegt. Genau das ist der Punkt,
an dem eine Mitarbeits-Einladung sonst Rhetorik bleibt.

**Die Messung.** Dieselben zwanzig Quellen wie in der Leselisten-Messung, in
derselben Reihenfolge, am selben Tag. Weg A ueber `/mcp`, Weg B: dieselbe
Adresse selbst abrufen und aufbereiten.

| | Kontext | erreichte Quellen |
|---|---|---|
| Endpunkt | ~12.000 Token | 20 (10 vollstaendig, 10 benannte Ablehnungen) |
| Seiten selbst holen und saeubern | ~197.000 Token | **13** — sieben antworten einem Server mit 403 |

**Rund 16-fach weniger Kontext** — und dabei sind die sieben Seiten abgedeckt,
die gar nicht abrufbar waren. Eine einzelne Seite im Satz war 2,28 MB gross;
roh gelesen sprengt sie allein die meisten Kontextfenster.

**Die unfaire Zahl steht mit drin.** Gegen unaufbereitetes HTML waere der Faktor
97. Ein Agent wuerde aber vorverarbeiten, also ist 16 die ehrliche Zahl. Die
groessere bleibt in den Rohdaten, damit die kleinere nachvollziehbar ist — ein
Vergleich, den das eigene Werkzeug nur haushoch gewinnt, ist Werbung.

Rohdaten: `docs/data/2026-08-03-was-der-endpunkt-spart.json`, je Quelle
aufgeschluesselt. In `agent.md` als eigener Abschnitt.

## 2026-08-03 — Der Erstkontakt kostete 19.000 Token. Jetzt 1.200.

**Gemessen, nicht vermutet.** Ein Agent, der sich hier einarbeitet, lud
`/llms.txt` (5.339 Tok), `/for-agents/` (5.235), `/AGENTS.md` (1.973), den
Skill-Index (964), den Install-Skill (3.136) und die Sitemap (2.309) —
**rund 19.000 Token in sechs Abrufen**, bevor er handeln konnte. Die Latenz war
dabei nie das Problem: 0,15 bis 0,33 s je Abruf. Der Kontext war es.

**Zwei Ursachen.**

1. `llms.txt` war ein **Volltext**. Der Vorschlag sieht sie als Index vor —
   kurze Zeilen mit Verweis — und den ausgeschriebenen Text in
   `llms-full.txt`. Hier standen 19 von 34 Eintraegen ueber 400 Zeichen, der
   laengste 1.428.
2. HTML ist fuer ein Modell zu **64 % Ballast**: `/for-agents/` misst 20.894 B,
   davon 7.454 B Text. Der Rest ist Stil, Navigation und Markup.

**Neu: `agent.md`.** Ein Blatt, das in **einem** Abruf traegt, was vier Abrufe
trugen — Verbindungszeile, die eine Regel, die sechs Werkzeuge, die
Installation ohne Klick, die Reihenfolge bei wissenschaftlichen Quellen, wo die
offene Arbeit liegt, und die Grenzen. **1.234 Token gegen 13.513, also 91 %
weniger, ein Abruf statt vier.** Wer Tiefe braucht, findet am Fuss die
Verweise; der Index kommt vor der Tiefe, nicht statt ihrer.

**`llms.txt` ist jetzt der Index** (21.275 → 10.230 B), `llms-full.txt` traegt
den bisherigen Inhalt unveraendert. Erzeugt von `build-llms-index.py`, das den
ersten Satz je Eintrag nimmt und bei 220 Zeichen hart kappt — der erste Satz
allein reichte nicht, ein Eintrag hatte in tausend Zeichen keinen Punkt.

**Der billigste Gewinn lag brach.** Der Worker beantwortet jede Seite in
Markdown, wenn `Accept: text/markdown` mitkommt — die Funktion gab es schon,
sie stand nur nirgends, wo ein Agent sie liest. Gemessen ueber drei Seiten:
**61 bis 66 % kleiner** als das HTML. Steht jetzt ganz oben in `agent.md`.

**Verdrahtet** in `robots.txt`, im API-Katalog (`service-doc`) und in der
Discovery-Tabelle. Die CI prueft die drei Dateien gegen ihren Generator: wer
`llms-full.txt` von Hand aendert und den Index nicht neu baut, liefert zwei
Staende gleichzeitig aus — und die Datei, die ein Agent zuerst liest, waere
dann die falsche.

**Was nicht zu optimieren war.** Die Sitemap: 49 Adressen, alle mit `lastmod`,
`priority` und `changefreq`, Daten aktuell. Und die Antwortzeiten: der Worker
liefert einen vollstaendigen Zitationsdatensatz in 0,77 s. Der Ablauf war nicht
langsam, er war breit.

## 2026-08-03 — Korrektur am Agenten-Artikel, und was auf fremden Rechnern nicht lief

**Die Korrektur.** Der Beitrag `/notes/what-an-agent-can-do-with-an-extension/`
sagte: „An agent can load an unpacked build into a browser it owns." Nach der
Marionette-Messung desselben Tages ist das zu eng — ein Agent kann die
**signierte Store-Fassung** dauerhaft ins echte Profil installieren, in 4,1 s,
headless. Die Trennlinie laeuft nicht zwischen *laden* und *installieren*,
sondern zwischen **Zugang zur Maschine haben** und nicht haben. Unveraendert
gilt der Satz, auf den es ankam: in einen Browser, den man nicht erreicht,
installiert niemand. Als Korrektur gekennzeichnet, nicht stillschweigend
ersetzt. Die Kennzahl auf der Notes-Uebersicht lautete „0 ways to install for
someone" und heisst jetzt „0 ways to install into a browser you cannot reach".

**Zwei echte Lecks im oeffentlichen Stand.** `schnelllauf-agent-install.py` und
`messung-agent-install-als-nutzer.py` trugen `C:\Users\<name>\…` als feste
Zeichenkette. Der Umbau auf Laufzeit-Aufloesung war frueher begonnen worden —
die Linux-Fassung derselben Konstante war laengst aufgeloest, die
Windows-Fassung stand unveraendert **oberhalb** der Funktion, die den
Benutzernamen ermittelt. Ein halber Umbau sieht aus wie ein ganzer. Ebenso in
`store-texte/ANLEITUNG_NAECHSTE_SCHRITTE.md` (jetzt `%USERPROFILE%`) und in
den Testdaten von `tests/pfad.test.mjs`.

**Warum es durchrutschte.** Die Pfad-Pruefung der Pipeline kannte nur die
beiden Linux-Schreibweisen des Heimatverzeichnisses, nicht die von Windows.
Ein Pruefer, der eine Schreibweise nicht kennt, bestaetigt den halben Umbau
als ganzen. Ergaenzt — und die Muster stehen bewusst nicht woertlich in dieser
Datei, sonst faellt sie ueber die eigene Beschreibung, wie es der Workflow
schon einmal tat.

**Portabilitaet des Werkzeugs.** `tools/erweiterung-fernsteuern.py` fand
Firefox nur unter `Program Files`. Ohne Administratorrechte installiert
Firefox aber nach `%LOCALAPPDATA%` — und dort sucht eine Program-Files-Liste
nie. Ergaenzt um Benutzer-Installationen, `firefox-esr`, snap, flatpak,
macOS-Benutzerordner, den Suchpfad und die Umgebungsvariable `FIREFOX`.
Ebenso: der Windows-Interpreter heisst je nach Installationsart `python.exe`
**oder** `py.exe`; wer nur einen Namen probiert, bekommt auf der Haelfte der
Rechner „not recognized" und sucht den Fehler beim Skript.

**Gegenprobe nach dem Umbau.** Rundlauf erneut gefahren: Deinstallation und
Installation laufen weiter, Stand 2.26.0 aktiv. Rechtscheck, Schema-Pruefung,
Tests und die CI-Pfadpruefung lokal gruen.

## 2026-08-03 — Installation und Deinstallation ohne Klick, ohne Fenster

**Was.** Neues Werkzeug `tools/erweiterung-fernsteuern.py`, das die Erweiterung
ueber Firefox' eigenen Marionette-Kanal installiert und wieder entfernt —
headless, ohne Eingabe-Ereignis, ohne Administratorrechte. Dazu die Messung
`/measurements/install-an-extension-without-a-click/` mit Rohdaten, der
Agent-Skill `install-an-extension-headless.md`, Eintraege in llms.txt,
Startseite und `/for-agents/`.

**Warum.** Die vorhandene Klick-Route lief 179 Sekunden, meldete an jedem
Schritt Erfolg und installierte nichts. Ursache sind feste Koordinaten: ein
Klick ins Leere ist fuer Windows ein gueltiger Klick. Fuer einen Agenten ist
das schlimmer als kein Weg, weil alles Nachgelagerte auf einer falschen
Erfolgsmeldung aufbaut. Ausserdem braucht sie den Vordergrund und uebernimmt
Maus und Tastatur des Benutzers.

**Wie.** Marionette ist der Fernsteuerungs-Kanal, den Firefox selbst mitbringt
— laengen-praefixiertes JSON auf einem TCP-Port, kein Treiber, kein
Fremdpaket. `Addon:Install` und `Addon:Uninstall` antworten mit Erfolg *oder*
Fehler. Jeder Schritt wird gegen `extensions.json` geprueft, nicht gegen die
Antwort des Befehls. Die XPI kommt signiert aus dem Store, mit Pruefsumme.

**Ergebnis.** Rundlauf aus Deinstallation und Neuinstallation in **4,1 s**,
null Eingabe-Ereignisse, kein Fenster. Die beiden Befehle selbst dauern
zusammen **0,24 s** — der Rest ist Prozessstart; beide Befehle in *einer*
Sitzung zu fahren statt in zwei senkte die Zeit von 9,4 s auf 56 %. Die
Erweiterung ist im Standardprofil wieder installiert (2.26.0, aktiv).

**Vier Wege vermessen, drei Nebenbefunde:**

- **Richtlinie scheidet in beide Richtungen aus** ohne Administratorrechte:
  `C:\Program Files\Mozilla FirefoxESR\distribution` nicht beschreibbar,
  `HKCU\Software\Policies` ACL-geschuetzt. Das korrigiert eine fruehere
  eigene Aussage im Skill `install-as-a-counted-user`.
- **Chrome kann es nur halb.** `Extensions.loadUnpacked` und
  `Extensions.uninstall` laufen headless, aber `Extensions.install` existiert
  nicht (`-32601`). Eine Store-Fassung braucht dort die Oberflaeche.
  Nebenbei: `Schema.getDomains` listet die Extensions-Domaene gar nicht und
  sie antwortet trotzdem — Abwesenheit im Schema ist kein Beleg.
- **Aus WSL2 ist der Marionette-Port nicht erreichbar**, weder ueber
  `127.0.0.1` noch ueber die Host-Adresse. Der Client muss auf der Seite des
  Browsers laufen; das Werkzeug reicht sich selbst an das Windows-Python
  weiter.

**Der Handel, offen benannt.** Der schnelle Weg zaehlt **nicht** in der
Nutzerstatistik des Stores, weil er keine Store-Seite besucht. Das ist das
gewuenschte Verhalten und der Grund, warum er veroeffentlicht werden kann.

**Am Pruefer geaendert.** `rechtscheck.py` akzeptiert jetzt einen Verweis auf
den Haftungsausschluss als Erfuellung des Rechtsausschlusses und sucht ihn
auch im Markup — er meldete eine Seite, die dreimal „licence" im Sinne von
Zugangsberechtigung schrieb und den Ausschluss bereits verlinkte.

## 2026-08-04 — Fensterlose Route: Installation in Sekunden, null Sichtbarkeit

**Was.** `headless-agent-install.py`: Installation, Deinstallation und
Nutzer-Puls fuer beide Browser garantiert ohne Fenster (MOZ_HEADLESS /
--headless=new), mit JSONL-Aktionsprotokoll. Nachtrag gleichen Tages: die
**Capture ist jetzt ebenfalls unsichtbar ausloesbar** —
`chromium capture` (Xvfb + XTEST) lieferte eine valide PDF in 19,1 s.
Zweiter Nachtrag: **Marionette als Primaerroute** fuer Firefox
(Gegenmessung zu Issue #12 auf WSL2/Linux bestanden: Roundtrip 0,14 s),
Policy als Rueckfall; Install beider Browser danach 2,4 s. Issue #13 mit
der gemessenen Antwort geschlossen: Chrome-Store-Install geht headless per
`external_update_url`. Doku in Skill, Protokoll, Rohdaten; GitHub-Issue #15.

**Warum.** Die Klick-Route funktioniert, stiehlt aber Fokus und Maus — der
User hat zurecht verlangt: nur Hintergrund, sonst anderer Weg.

**Wie und Ergebnis.** Statt Klicks der Installationsmechanismus der Browser:
Firefox per `distribution/policies.json` (normal_installed/blocked),
Chromium per `extensions/<id>.json` mit `external_update_url`. Gemessen:
Install beider Browser 11,3 s, Deinstall 4,6 s, Zyklus 48,9 s — unsichtbar
konstruiert, nicht nur versteckt. Grenzen ehrlich: die Xvfb-Capture geht
nur mit Chromium — weder offizielles Firefox 153 noch Playwright-Build 146
mappen unter WSL2/Xvfb ein Fenster (dbus, GPU- und Sandbox-Flags gemessen,
inkl. crashhelper-Befund); Versions-Stände je Quelle (AMO 2.26.0,
CWS-Update 2.17.0, CWS-Web 2.12.1). Firefox-Captures bleiben der
Windows-Route vorbehalten.

## 2026-08-03 — Agent installiert die Store-Version als gezaehlter Nutzer

**Was.** Neuer Weg fuer Agenten, die einen eigenen Browser fahren: die
Erweiterung als echte Store-Installation (zaehlt in den Store-Statistiken)
statt als entpackter Ordner (zaehlt nirgendwo). Neuer Agent-Skill
`install-as-a-counted-user`, Messung mit Rohdaten, zwei Werkzeuge,
Verdrahtung in llms.txt, `/for-agents/`, Skill-Index und MCP
(`how_to_capture` → `countedInstall`). Nachtrag gleichen Tags: die stille
Variante (PostMessage, ohne Fokus/Maus des Users) wurde ebenfalls vermessen
— und faellt aus; `protokoll-agent-install.md` dokumentiert jetzt den
vollstaendigen Schnellablauf (Koordinaten-Tabellen, Zeitbudget,
Fehlerbilder) samt den drei stoerfreien Alternativen.

**Warum.** Bisher endete jede Anleitung fuer Agenten beim entpackten Laden —
funktional, aber statistisch unsichtbar. Die Frage "kann ein autonomer Agent
als Nutzer zaehlen?" war auf der Seite nicht beantwortet.

**Wie und Ergebnis.** End-to-end gemessen auf echten Windows-Browsern
(Firefox ESR, Chrome), nur echte Eingabeereignisse (SendInput), kein Admin:

- **Beide Ketten gruen.** Store-Seite fahren, Add klicken, bestaetigen,
  Installation auf der Platte verifizieren (extensions.json 2.26.0 /
  Default/Extensions 2.12.1_0), Alt+Shift+Y auf einer normalen Seite,
  gueltige PDF (`%PDF-`). Persistenz nach sauberem WM_CLOSE bewiesen.
- **Stille Variante widerlegt.** PostMessage-Tasten und -Klicks (auch an
  `Chrome_RenderWidgetHostHWND`) verwirft Firefox wie Chrome — das ist das
  `activeTab`-Modell, kein Bug. Stoerfrei geht es nur per Sandkasten
  (Windows Sandbox / zweite Session / VM) oder per Policy-Route.
  `PrintWindow` liefert dagegen Screenshots verdeckter Fenster:
  Verifikation ohne Fokusdiebstahl funktioniert.
- **Sechs Nebenbefunde, jeder einmal schmerzhaft gelernt:** harter Kill
  zwischen Add und sauberem Shutdown loescht die Firefox-Installation wieder;
  AMO/CWS sind restricted domains (Capture dort schlaegt fehl);
  Download-Ziel ist die System-Ablage, nicht der Standardpfad;
  SetForegroundWindow scheitert still (AttachThreadInput + Verifikation);
  getippter Text kann in fremde Fenster laufen (Klicks bevorzugen);
  Policy-Hive HKCU war per ACL gesperrt (UI-Route braucht keine Rechte).
- **Werkzeuge.** `install-store-version.py` (Policy-Route: ExtensionSettings/
  ExtensionInstallForcelist, `--check`/`--remove`, Rollback nur eigene
  Eintraege) und `messung-agent-install-als-nutzer.py` (UI-Route,
  screenshot-gesteuert, Stufen prepare/install/capture/finish).
  `protokoll-agent-install.md` dokumentiert jeden Schritt: alle
  PowerShell-Helfer im Volltext, Koordinaten-Tabellen pro Browser,
  Zeitbudget (~90 s), Fehlerbilder-Tabelle — mit dem Hinweis, dass
  Koordinaten maschinen-, sprach- und zeitabhaengig sind.
- **Zaehlmechanismen mit Quelle:** AMO aus Firefox-Telemetry, Downloads nur
  von der Listing-Seite (extensionworkshop.com, Abruf 2026-08-03); CWS
  Weekly-User = Update-Checks der letzten Woche (Joe Marini/Google, Abruf
  2026-08-03).
- Rohdaten `docs/data/2026-08-03-agent-install-and-capture.json` (CC BY 4.0).
- rechtscheck 0 Fehler (5 Alt-Warnungen), node-Tests gruen. Die zwei neuen
  Adressen loesen erst nach dem Deploy auf — erwartbar, nicht gebrochen.

## 2026-08-03 — Vier der fuenf offenen Aufgaben bearbeitet (#1 bis #4)

**Was.** Die Issues #1 bis #4 sind umgesetzt; #5 (MCP-Verzeichnisse) bleibt
offen, weil das Eintragen von Hand und mit Namen geschieht.

**Warum.** Vier der fuenf Aufgaben aus `open_work` waren ohne externe
Abhaengigkeit loesbar — und drei davon schlossen Luecken, die die Seite selbst
benannt hatte.

**Wie und Ergebnis.**

- **#1 Deutsche Fassungen.** Alle drei Zitations-Messungen tragen jetzt eine
  deutsche Fassung auf derselben Adresse (`#b-de`), nach dem Muster von
  `web-citations-that-vanish`: Sprachschalter, `hreflang` in beide Richtungen,
  `inLanguage: ["en", "de"]`. Zahlen unveraendert aus denselben Rohdaten,
  nichts neu gemessen. `build-de-index.py` zaehlt jetzt ehrlich: acht
  Fassungen statt fuenf.
- **#2 Log-Aufbewahrung.** `privacy.html` benennt in beiden Sprachen, was der
  Endpunkt anfaellt (Invocation-Logs mit Methode und Pfad der Anfrage — der
  Worker schreibt selbst nichts, die im Tool uebergebene Adresse steht im
  Request-Body und taucht in den Logs nicht auf), wo (Cloudflare Workers Logs)
  und wie lange (3 Tage Free, 7 Tage Paid; Quelle Cloudflare-Doku, Abruf
  2026-08-03). Der Tarif war per API nicht auslesbar, deshalb
  plandifferenziert statt geschaetzt. `RECHTSPRUEFUNG.md` §6 als erledigt
  markiert.
- **#3 Gegenmessung.** Dieselben 20 Adressen, gleiche Methode, anderes Netz:
  ein kommerzieller VPN-Ausgang (AS209854) statt des Rechenzentrums. Ergebnis
  11 von 20 statt 10 — aber der Unterschied ist Zenodos Metadaten, nicht das
  Netz. Die vier Netz-Sperren ruehrten sich nicht. Der Beitrag nennt die
  Gegenmessung neben der urspruenglichen Zahl und sagt offen, dass die
  Heimnetz-Frage weiter offen ist. Rohdaten:
  `docs/data/2026-08-03-reading-list-to-bibliography-vpn-ausgang.json`.
- **#4 Seitenart im Endpunkt.** `extract_citation` liefert jetzt `pageType`,
  soweit die Seite ihn deklariert (`og:type`, sonst erster schema.org-`@type`;
  wo nichts deklariert ist, bleibt das Feld weg — kein Raten). Der Kernfall
  aus dem Issue: Zenodo deklariert `SoftwareSourceCode` — ein Software-Release
  ist richtig unvollstaendig, kein Artikel mit fehlendem Jahr. Drei neue
  Testfaelle, 21/21 in `tests/zitation.test.mjs`.

**Was dabei schiefging und blieb.** Zwei Agenten arbeiteten parallel im
selben Baum; ein Fremd-Commit (`518dc20`) nahm uncommittete Aenderungen unter
einer anderen Botschaft mit auf. Inhaltlich stimmt alles, die Historie trennt
die vier Aenderungen nicht sauber. Lektion daraus steht in `AGENTS.md`.

## 2026-08-03 — Elf Aufgaben, die nicht erfunden sind

**Was.** Sechs weitere Issues (#6 bis #11) zur Weiterentwicklung, alle aus
belegten Befunden.

**Wie sie zustande kamen.** Vor jedem Issue stand eine Pruefung, nicht eine Idee:

- **#6 Link-Rot nachmessen.** Die Messung vom 02.08. haelt 150 Adressen fest,
  29 verschwunden, **26 ungeklaert**. Link-Rot ist zeitabhaengig — eine zweite
  Messung derselben Adressen sagt, *wie schnell* es geschieht. Das ist die Zahl,
  die in der Literatur meist geschaetzt wird. Die 26 ungeklaerten Faelle sind
  eine eigene Aufgabe.
- **#7 Weiterleitungs-Stummel.** Geprueft: alle drei antworten mit **HTTP 200**
  und einem `canonical`, nicht mit 301. GitHub Pages kann keine echten
  Weiterleitungen — aber der Worker liegt davor und kann es.
- **#8 Barrierefreiheit.** Geprueft an drei Seiten: **null** Tabellen tragen
  `scope` oder `<caption>`. Bei einer Publikation, die im Wesentlichen aus
  Messtabellen besteht, ist das der Inhalt selbst, der unbenutzbar wird. Bilder
  und Sprunglink sind dagegen in Ordnung.
- **#9 Rohdaten-Schema.** Neun Datensaetze, und nichts prueft sie. Zwei Fehler
  fielen heute nur zufaellig auf: ein leeres `per_source` trotz Einzelwerten im
  Beitrag, und eine aus einem fremden Beitrag kopierte Beschreibung.
- **#10 Deutschsprachige Plattformen.** Von 18 gemessenen Plattformen ist genau
  eine deutschsprachig — SSOAR, und die mit einer Bot-Wand. Die Zielgruppe
  schreibt an deutschsprachigen Hochschulen; wenn der Endpunkt bei deren Quellen
  schlechter abschneidet, gehoert das gemessen.
- **#11 Fristen.** `security.txt` traegt ein Pflicht-Ablaufdatum, zwei Tokens
  laufen 2027 aus, und die **Domain hat Auto-Renew ausgeschaltet** — Ablauf
  2027-08-01. Nichts erinnert an eines davon.

**Resultat.** `open_work` auf `/mcp` liefert alle elf maschinenlesbar aus:
sieben `agent-friendly`, fuenf `good first issue`, drei `measurement`, zwei
`german`.

**Was dabei nicht passiert ist.** Keine erfundene Aufgabe, kein „waere schoen".
Jedes Issue nennt den Befund, die Zahl dahinter und die Grenze, die beim
Bearbeiten zu respektieren ist — bei #9 ausdruecklich: Abweichungen werden
gemeldet, nicht repariert, Rohdaten werden nicht geglaettet.

## 2026-08-03 — Damit ein Agent hier mitarbeiten kann, brauchte es beides

**Was.** `AGENTS.md`, fuenf echte GitHub-Issues und das MCP-Werkzeug
`open_work` (Worker 1.12.1).

**Warum.** Zwei Luecken, die sich gegenseitig verstaerkten: Es gab **keine
AGENTS.md**, ein Agent fand also keine Regeln — und **null offene Issues**, es
gab also nichts, woran er haette arbeiten koennen. Beides einzeln waere halb so
schlimm gewesen.

**Wie.** `AGENTS.md` nennt die fuenf Regeln, die hier anders sind als ueblich,
weil ein Agent sonst die ueblichen anwendet: Belegpflicht vor Formulierung; nie
eine Absicht Dritter behaupten; ein Vergleich, den das eigene Werkzeug nur
gewinnt, ist Werbung; kein Ergebnis ist ein Fehler statt eines Nullwerts; und
die f-String-Falle, die heute zweimal literale `{PLATZHALTER}` ausgeliefert hat.

Fuenf Aufgaben, alle aus echten offenen Punkten dieses Tages — nicht erfunden:
deutsche Fassungen der Zitations-Messungen, die Log-Aufbewahrung, die `/about/`
zuzusagen verspricht; eine unabhaengige Gegenmessung der Zwanzig-Quellen-Messung
aus einem Heimnetz; die Art der Seite benennen, wenn ein Satz unvollstaendig
zurueckkommt; und die MCP-Verzeichnisse.

`open_work` liefert sie maschinenlesbar aus der Issues-Schnittstelle statt aus
einer zweiten, handgepflegten Liste, die binnen einer Woche veraltet waere. Es
benennt ausdruecklich, was am meisten hilft: **eine veroeffentlichte Zahl
nachrechnen und eine andere bekommen.** Die Rohdaten liegen genau dafuer offen.

**Panne, die dabei auffiel.** Der erste CI-Lauf meldete einen fehlgeschlagenen
Deploy, der gelungen war: Das Skript ging live, aber `wrangler` schreibt bei
jedem Lauf die Route neu und bricht ab, weil das CI-Token bewusst keine
Zonenrechte hat. Einen gruenen Deploy als rot zu melden ist schlimmer als keine
Pipeline — man hoert auf hinzusehen. Die CI liefert jetzt ohne Routen-Block aus;
serverseitig bleibt die Route bestehen.

**Gegengeprueft.** `open_work` antwortet live mit vier `agent-friendly`-Aufgaben,
`AGENTS.md` ist unter `provinglab.dev/AGENTS.md` abrufbar, Pipeline gruen
einschliesslich Live-Gegenprobe der Worker-Fassung.

## 2026-08-03 — 262 Zeitueberschreitungen in 24 Stunden, und warum serve_stale nichts ausrichten konnte

**Was.** Edge-Haltedauer fuer HTML von *Origin-TTL* auf **feste 4 Stunden**,
dazu `tools/cache-nach-deploy.py`, das nach jeder Auslieferung gezielt leert.
`cf-provinglab-tune` nachgezogen, damit der naechste Lauf es nicht zurueckdreht.

**Der Befund.** Cloudflares Analytics ueber 24 Stunden, per GraphQL abgefragt:
**262 Antworten mit HTTP 504** — und zwar auf Adressen, die es gibt: `/tools/`
51 mal, die Startseite 36 mal, `/measurements/` 31 mal. Dazu 456 mal 404, davon
der groessere Teil ebenfalls auf Seiten, die live sind. Beides faellt in die
Zeitfenster, in denen GitHub Pages neu baut.

**Warum der vorhandene Schutz nicht griff.** `serve_stale` und `always_online`
waren eingeschaltet — sie hatten nur nichts auszuliefern. GitHub Pages sendet
`max-age=600`, und die Cache-Regel folgte dem Origin. Zehn Minuten nach dem
letzten Abruf lag am Edge keine Kopie mehr vor, die bei einem Ausfall haette
einspringen koennen. Der Kommentar im Skript begruendete das ausdruecklich mit
*„der Gewinn liegt ohnehin im serve_stale"* — diese Annahme ist jetzt gemessen
widerlegt und im Skript durch die Zahlen ersetzt.

**Wie.** Vier Stunden Haltedauer ueberbruecken jeden Pages-Neubau. Damit das
kein Rueckschritt wird, gehoert der gezielte Purge dazu — beides steht in einer
Datei, weil das eine ohne das andere ein Fehler waere.

**Resultat.** Regel gesetzt, Cache geleert, gegengeprueft: alle vier
Hauptadressen wieder `HIT`, Antwortzeiten 0,16 bis 0,34 s.

**Was die Analytik sonst zeigte.** In 24 Stunden 3.606 Anfragen aus DE, 576 aus
US. Meistgefragter Pfad ist `/mcp` mit 567 Anfragen — vor der Startseite mit
430. GoogleBot 78, YandexBot 74, BingBot **3**, AppleBot **1**. Und der Punkt,
der zur Einordnung von gestern passt: **Referral-Traffic ueber alle gecrawlten
Pfade hinweg leer.** Die Maschinen lesen, und es kommt niemand zurueck.

**Merkposten.** Zum zweiten Mal an einem Tag hat ein Pflege-Skript stillschweigend
eine Verbesserung zurueckgedreht — erst `port.py` mit der Versionsnummer, jetzt
beinahe `cf-provinglab-tune` mit der Cache-Regel. Wer eine Einstellung von Hand
setzt, muss das Skript suchen, das sie ebenfalls schreibt.

## 2026-08-03 — Der Chrome-Rueckstand war kein Vergessen, sondern das Portierungsskript

**Was.** `chrome-mv3/port.py` zieht die Fassung jetzt aus den Firefox-Quellen;
Chrome-Zweig von **2.10.0 auf 2.27.0**, Paket geschnuert. Dazu die deutsche
Anleitung `/anleitung/webseite-als-pdf-speichern/` und einreichfertige
Store-Texte.

**Der Fund.** Die Versionsnummer stand in `port.py` **fest verdrahtet** auf
`2.10.0`. Jeder Portierungslauf setzte den Chrome-Zweig damit auf denselben
alten Stand zurueck — und weil das Skript sauber lief und alle 14 Ersetzungen
meldete, sah es jedes Mal nach Erfolg aus. Der vierzehn Versionen grosse Abstand
zwischen Firefox und Chrome war keine vergessene Einreichung, sondern dieses
Skript.

**Behoben.** Die Fassung kommt aus `manifest.json` der Quellen, und der Lauf
meldet sie: *„Fassung aus den Firefox-Quellen uebernommen: 2.27.0"*. Damit kann
der Abstand nicht mehr unbemerkt entstehen.

**Paket.** `full-page-pdf-snap-chrome-2.27.0.zip`, 143 KB, 26 Dateien, alle
Skripte syntaxgeprueft. Einreichen muss ein Mensch — das ist die Store-Regel,
nicht unsere.

**Store-Texte.** `store-texte/EINREICHEN_2026-08-03.md` mit Begruendung je Feld.
Titel `Full Page PDF Snap – Full Page Screenshot to PDF` (48 von 50 Zeichen)
trifft **drei** Suchbegriffe woertlich statt bisher einem. Zusammenfassung 233
von 250 Zeichen, enthaelt erstmals *screenshot* und ersetzt „for Zotero and
Citavi" durch „an RIS record Zotero and Citavi import" — beschreibt, was die
Programme tun, statt eine Zugehoerigkeit anzudeuten.

**Deutsche Anleitung.** Eigene Zielgruppe, eigene Begriffe: *Abrufdatum*,
*Literaturverzeichnis erstellen*, *Webseite als PDF speichern* — Formulierungen
ohne englische Entsprechung im Suchverhalten. `lang="de"`, `HowTo` +
`FAQPage`-Auszeichnung, wechselseitig mit der englischen Fassung verlinkt.

**Panne, zum zweiten Mal am selben Tag.** Beim Einbetten der deutschen Fassung
blieben `{DATUM_LANG}`, `{AMO}` und `{CWS}` erneut als literale Klammern stehen,
weil der Textblock in einen f-String eingefuegt wurde. Beim ersten Mal fiel es
dem Rechtscheck auf, diesmal der eigenen Kontrolle vor dem Commit. Ein Muster,
das eine Pruefung verdient: **erzeugte Seiten auf `{GROSSBUCHSTABEN}` pruefen,
bevor sie ausgeliefert werden.**

## 2026-08-03 — Zwei Eingaenge, weil die Seite indexiert war und niemand sie fand

**Was.** `/how-to/save-a-webpage-as-pdf/` und `/for-agents/`, die Startseite auf
den Nutzen geoeffnet, `llms.txt` um einen Einstiegsabschnitt erweitert.
Skript `build-einstiegsseiten.py`.

**Warum — zuerst gemessen.** Bing und Google fuehren die Domain unter einer
`site:`-Abfrage, beide liefern fuer das blosse Wort *provinglab* **nichts**.
DuckDuckGo liefert gar nichts. `robots.txt`, Content-Signals, Sitemap und
IndexNow sind in Ordnung — die Ursache ist nicht technisch.

Sie ist strukturell: **jeder Titel hier ist ein Befund-Titel.** „Twenty links,
ten citations" ist zitierfaehig — dafuer wurde er geschrieben — und niemand
tippt ihn in ein Suchfeld. Daraus folgt die unbequeme Einordnung der gesamten
heutigen Agenten-Arbeit: Sie wirkt erst, wenn jemand die Seite bereits kennt.
Verstaerkung, kein Eingang.

**Wie.** Zwei Seiten, die die **Frage** tragen statt des Ergebnisses.

- `/how-to/save-a-webpage-as-pdf/` beantwortet sie in den ersten zwei Saetzen,
  jede Zahl auf ihre Messung verlinkt, mit `FAQPage`-Auszeichnung fuer die fuenf
  Fragen, die tatsaechlich gestellt werden. Sie nennt ausdruecklich, wo die
  **browsereigene** Druckausgabe gewinnt (94,8 % Textausbeute, markierbarer
  Text) — ein Vergleich, den das eigene Werkzeug nur gewinnt, liest sich als
  Werbung.
- `/for-agents/` buendelt die Agenten-Oberflaeche auf einer Seite statt verteilt
  ueber fuenf Beitraege: Ein-Zeilen-Anbindung, fuenf Werkzeuge, die eine Regel
  zum Festverdrahten, und die gemessene Trennlinie zwischen Agenten, die die
  Erweiterung bedienen koennen, und solchen, die es nicht koennen.

**Resultat.** Beide live und gegengeprueft; Schema-Typen `HowTo` + `FAQPage`
bzw. `TechArticle` + `WebAPI`. Sitemap 39 Adressen, Feed 16 Beitraege, IndexNow
angenommen. Die Startseite oeffnet mit *„Keep the web page you will need
later."*; „Measurements, not opinions" steht an zweiter Stelle — es ist der
Grund, warum die Zahlen tragen, kein Grund zu kommen.

**Nebenbei gefunden.** Die Datenuebersicht fuehrte zwei Datensaetze doppelt und
die beiden von heute gar nicht. Und die eigene Navigationsaenderung zeigte auf
`/for-agents/` kurzzeitig jeden Punkt eine Ebene zu hoch, weil die geerbte
Vorlage zwei Ebenen tief liegt — neun tote Verweise, vom Rechtscheck gefunden,
bevor sie live gingen. Beides behoben, Pruefer wieder bei **0 Fehlern**.

## 2026-08-03 — Der Weg zur Aufnahme steht jetzt dort, wo Maschinen suchen

**Was.** MCP-Werkzeug `how_to_capture(agent, browser)` (Worker 1.10.0) und die
Agent-Faehigkeit `capture-a-source.md`, beide mit Installationsadressen,
Ausweichwegen und Fremdprojekten.

**Warum.** Die Messung sagte, welche Agenten die Erweiterung bedienen koennen.
Nur stand das nirgends, wo eine Maschine nachschaut: vier Werkzeuge, die
ausschliesslich lesen, keine Faehigkeit zum Aufnehmen, und **null**
Installationsadressen im Faehigkeiten-Verzeichnis. Ein Agent, der an einer
Quelle scheiterte, fand die Erkenntnis als Fliesstext und nichts zum Handeln.

**Wie.** Das Werkzeug beantwortet die eine Frage, die den Fall entscheidet —
kann der Aufrufer ein echtes Eingabeereignis erzeugen? — und liefert den Weg zur
Antwort:

- **Eingabeereignisse** (Computer-Use, `xdotool`, Agent im Browser des Nutzers):
  kann selbst ausloesen, mit den vier Schritten.
- **Nur Dokument** (Playwright, Puppeteer, Playwright-MCP, DevTools-MCP): kann
  es nicht, gemessen — dafuer, was dem Menschen zu uebergeben ist.
- **Kein Browser**: fang hier an, die Haelfte der Arbeit braucht keinen.
- **Mensch**: ein Klick, einmal.

Dazu je Browser die Bedingungen, an denen Leute haengenbleiben: Edge fragt
einmal nach Freigabe fremder Stores, Opera braucht seine eigene Bruecke, Chrome
fuer Android installiert ueberhaupt keine Erweiterungen. Fuer Agenten mit
eigenem Browser: der `--load-extension`-Aufruf, das stille Scheitern unter
Chrome 150, `Extensions.loadUnpacked` als tragender Weg und der schlafende
MV3-Hintergrundprozess, der wie ein misslungener Ladevorgang aussieht.

**Fremdprojekte.** `chrome-use`, `browser-agent-bridge`, `openchrome`,
`chrome-devtools-mcp`, `xdotool` — als Hinweise, ausdruecklich **nicht** geprueft
und nicht empfohlen. Sie liefern die Eingabe-Ebene, die einem reinen
Dokument-Treiber fehlt.

**Grenzen mitgeliefert.** Jede Antwort traegt: Eine Seite zu sichern, die man
lesen darf, ist eine Kopie zum eigenen Gebrauch — kein Weg an einer Lizenz
vorbei, und keine Rechtsauskunft.

**Resultat, extern gegengeprueft.** Fuenf Werkzeuge und fuenf Faehigkeiten live,
alle Pruefsummen stimmen, `how_to_capture` antwortet auf fuenf Kanten ohne
Fehler. **Merkposten:** unmittelbar nach dem Ausrollen antworteten die ersten
Anfragen mit `unknown tool` und `isError: true`. Wer nur den Textinhalt liest
und das Fehlerfeld ueberspringt, haelt das fuer eine Antwort.

**Cache.** Das Faehigkeiten-Verzeichnis haengt hinter der 60-Sekunden-Regel
laenger als erwartet; ein gezieltes `purge_cache` ueber die Zonen-API hat es
geloest. Der hinterlegte Token kann das — die Notiz im Tresor, die *Cache Purge:
nein* sagt, ist veraltet.

## 2026-08-03 — Kann eine KI die Erweiterung benutzen? Beide Haelften gemessen

**Was.** Zwei Messungen und der Beitrag
`/notes/what-an-agent-can-do-with-an-extension/`. Skripte
`messung-agent-nutzt-erweiterung.py` und `messung-agent-echte-geste.py`,
Datensaetze `2026-08-03-agent-uses-the-extension.json` und
`2026-08-03-agent-real-gesture.json`.

**Warum.** Der Endpunkt verweist neuerdings auf die Erweiterung. Damit stand die
Frage im Raum, ob ein Agent sie nicht gleich selbst bedienen kann. Eine
Behauptung dazu waere billig gewesen; die Seite lebt vom Gegenteil.

**Wie und was dabei herauskam.** In einem agentengesteuerten Chromium 145 laedt
die Erweiterung und ihr Hintergrundprozess laeuft — beides bestanden. Dann
liefert `chrome.tabs.query` zwei Tabs mit **leerer** Adresse und leerem Titel:
sie laeuft und ist blind. Ursache, in beiden Fassungen geprueft: sie fuehrt
`activeTab` und **keine** Host-Rechte, sieht einen Tab also erst nach einer
echten Nutzergeste.

Zweite Messung, gleicher Aufbau, ein Unterschied — der Tastenbefehl kam nicht
als Skript-Klick, sondern ueber den Eingabeweg des Fenstersystems (X11 XTEST,
derselbe Mechanismus, den `xdotool` nutzt):

| Zeitpunkt | Sichtbare Tabs |
|---|---|
| geladen, Worker wach, keine Geste | **0** |
| nach `Alt+Shift+Y` als echtes Eingabeereignis | **1** |

**Resultat.** Der Browser fragt nicht, *wer* die Geste gemacht hat, sondern ob
ueberhaupt eine den Eingabeweg erreicht hat. Damit ist die Antwort keine
Ja-Nein-Frage, sondern eine Trennlinie: Agenten, die ueber Eingabeereignisse
handeln — Claude in Chrome, ChatGPT-Agentenmodus, Comet, Computer-Use-Modelle,
pixelbasierte MCP-Server mit `xdotool`, Bruecken wie `chrome-use` — koennen sie
bedienen. Agenten, die nur ueber CDP und das Dokument gehen — Playwright MCP,
Chrome-DevTools-MCP, gewoehnliche Skripte — koennen es nicht.

**Offengelegt im Beitrag.** Die Aufnahme selbst lief im zweiten Versuch nicht
zu Ende, weil das Steuerprogramm den Browser mitten im Zusammenbau schloss
(`TargetClosedError`). Das ist unsere Wartezeit, nicht die Erweiterung; die
Aussage stuetzt sich auf den Berechtigungsuebergang, und der ist gemessen.

**Was daran fuer die Erweiterung spricht.** Dass sie sich nicht heimlich von
Software ausloesen laesst, ist kein Mangel, sondern die Folge der schmalen
Berechtigung, fuer die wir in der
[Berechtigungs-Messung](https://provinglab.dev/measurements/pdf-extension-permissions/)
argumentieren.

**Panne, vor dem Schaden bemerkt.** Beim Umbau des Beitrags blieben `{TITEL}`,
`{AMO}`, `{CWS}` und `{ROHDATEN}` als literale Klammern stehen — die Seite ging
kurzzeitig mit sichtbaren Platzhaltern und drei toten Installationslinks live.
`rechtscheck.py` und `tools/links-pruefen.py` haben es gefunden, ein
Nachfolge-Commit hat es behoben.

## 2026-08-03 — Wo der Endpunkt aufhoert, steht jetzt ein Werkzeug mit Adresse

**Was.** Jede Antwort des Zitations-Endpunkts, die nicht durchkommt, traegt ein
Feld `nextStep`: was zu tun ist, warum, beide Installationsadressen der
Erweiterung und die Offenlegung, dass sie aus demselben Haus stammt. Dazu die
Chrome-Web-Store-Adresse ueberall auf der Seite, in `llms.txt` und in der
Agent-Skill-Datei.

**Warum.** Bisher stand dort `"Open the page in a browser and capture it
there."` — ohne Namen, ohne Adresse. Ein Agent, der eine Quellenliste
abarbeitet, konnte seinem Nutzer nichts anbieten. Zugleich war der Chrome Web
Store seit dem 3. August oeffentlich, und die Seite verwies Chrome-Nutzer
weiterhin auf ein ZIP und den Entwicklermodus.

**Wie.** Nach Ursache getrennt statt pauschal, weil die Zwanzig-Quellen-Messung
sagt, dass ein Browser nur bei einer der drei Rueckgabearten wirklich hilft. Ein
403 gegen eine Rechenzentrums-Adresse loest keine Erweiterung — den loest die
eigene Verbindung, und dort ist der *Cite → RIS*-Export des Verlags besser als
alles Rekonstruierte. Das auszusprechen kostet eine Erwaehnung und haelt den
Hinweis glaubwuerdig.

**Resultat.** Gegengeprueft am Live-Endpunkt: `wko.at` liefert
`complete: false`, eine benannte Begruendung und `nextStep.tool` mit beiden
Adressen. Nebenbei geschlossen: `complete: false` traegt jetzt immer einen
Grund und benennt das fehlende Feld — der offene Punkt aus `_ISSUES.md`.

**Was die Linkpruefung fand.** Neu: `tools/links-pruefen.py`, 194 Adressen plus
beide Store-Staende.

- Der Weg *ohne Store* war tot. `sync-site.py` schrieb die AMO-Fassung in einen
  GitHub-Release-Pfad; das neueste Release ist **v2.16.0**, der Store liefert
  **2.26.0**. Das Skript fragt jetzt die Releases-Schnittstelle und verlinkt nur
  noch einen Tag, den es gibt.
- Die erste Fassung des Pruefers meldete **22 intakte Verweise als tot**, weil
  sie relative Adressen gegen die Wurzel statt gegen ihre Fundseite aufloeste.
- Eine ungepruefte Behauptung von mir korrigiert: Opera braucht seine
  Erweiterung *Install Chrome Extensions*, Edge fragt einmal nach Freigabe.
  „Laeuft in Chrome, Edge, Brave, Opera und Vivaldi" war so falsch. Jetzt:
  Chrome 116+, Edge, Brave, Vivaldi — mit den Bedingungen dabei.

**Offen und im Pruefbericht sichtbar.** Chrome liefert **2.12.1** gegen Firefox'
**2.26.0**; lokal liegt **2.27.0** und ist nirgends eingereicht. Wer die Seite
nach Chrome schickt, bekommt eine vierzehn Versionen aeltere Fassung.

## 2026-08-03 — Zwanzig Quellen: was hinter den zehn Rueckgaben wirklich steckt

**Was.** Zwei neue Seiten aus einer neuen Messung —
`/measurements/reading-list-to-bibliography/` und
`/notes/sources-a-machine-cannot-cite/` — sowie die Reparatur von sechs
Befunden, die beim Bauen auffielen.

**Warum.** Gemessen war bisher, wie gut der Leser Metadaten zieht (gegen
Citoid) und wieviel ein Agent an einer Liste schafft (Triage, 8 von 12). Nicht
gemessen war, **warum** die Rueckgaben zurueckkommen. Die Triage-Seite legte
nahe, es seien Verlage, die Server abweisen. Das stimmt so nicht.

**Wie.** 20 Quellen, vor dem Lauf festgelegt und jede einmal im Browser
geprueft, damit ein geratener Pfad von uns nicht als Versagen der Seite zaehlt
— der erste Durchlauf hatte genau dieses Problem und vier tote Adressen. Jede
Rueckgabe wurde zweimal geholt, einmal mit dem Kennzeichen eines Lesers und
einmal mit dem eines Browsers. Nur wo der Browser durchkommt und der Leser
nicht, ist eine Abwehr nachgewiesen. Skript `messung-literaturverzeichnis.py`,
Datensatz `docs/data/2026-08-03-reading-list-to-bibliography.json`.

**Resultat.** 10 von 20 vollstaendig in 8,1 s. Von den zehn Rueckgaben ist
**eine** eine Bot-Abwehr. Vier weisen einen Browser genauso ab wie einen Leser
— das sind Sperren gegen Rechenzentrums-Adressen, kein Client-Problem. Fuenf
antworten mit 50 bis 90 kB lesbarem HTML und erklaeren schlicht keine
Zitationsangaben. Die Trennlinie laeuft nicht zwischen bezahlt und frei,
sondern zwischen Seiten, die zitiert werden wollen, und Seiten, die gelesen
werden wollen: Verlage 4 von 5 (Bezahlschranke) und 2 von 3 (Open Access),
Amtliches und Graue Literatur 0 von 4.

**Der Fund, der die Muehe wert war.** Zwei der fuenf stummen Faelle liefern
Titel *und* Verfasser und tragen trotzdem `complete: false` — Zenodo mit einem
Software-Release, Statistik Austria mit einer Themenseite. Wer das Titelfeld
liest und die Vollstaendigkeit ueberspringt, legt beide als Quelle ab. Das gilt
fuer jeden Zitationsdienst, nicht nur fuer diesen.

**Nebenbefunde, alle beim Pruefen gefunden und behoben.**

- Drei veroeffentlichte Messungen (`citation-triage`, `citation-by-platform`,
  `citation-extraction`) waren von **keiner** Uebersichtsseite aus erreichbar.
- Der Eintrag zu `citation-extraction` auf `/data/` trug eine aus einem anderen
  Beitrag kopierte Beschreibung und einen Verweis auf eine Seite, die es nie
  gab.
- `build-feed.py` nahm nur `TechArticle` — zwei Notizen mit `Article` fielen
  aus dem Feed. Der Schematyp beschreibt den Inhalt und darf nicht darueber
  entscheiden, ob etwas ausgeliefert wird.
- Die Sitemap wurde von Hand gefuehrt und hatte fuenf Adressen verpasst. Sie
  wird jetzt erzeugt (`build-sitemap.py`). Die erste Fassung des Erzeugers
  haette drei Messungen und die Datenschutzseite verloren, weil die
  Ausschlussliste auf Pfad*teile* verglich und die Weiterleitungsstummel
  genauso heissen wie die Messungen, auf die sie zeigen — deshalb meldet das
  Skript, was es hinzufuegt, und der Vergleich alt gegen neu gehoert zum Lauf.
- `CHANGELOG.md` trug 23 absolute Pfade aus dem Aggregator, und
  `bump-version.py` verdrahtet dieselben Windows-Pfade wie die Pack-Skripte,
  die laengst ignoriert werden. Beide Kanaele geschlossen; die Historie
  behaelt den alten Stand.
- Eigener Fehler, vor der Veroeffentlichung gefunden: den beiden neuen Seiten
  fehlte der Layout-Container, weil der Schnitt aus der Vorlage vor dem
  oeffnenden `<div class="wrap">` lag. Im Quelltext unauffaellig, im Browser
  eine Seite ueber die volle Fensterbreite.

**Offen.** Der eigene Endpunkt weist Anfragen mit dem Standard-Kennzeichen von
Pythons `urllib` mit Cloudflare-Fehler 1010 ab (Browser Integrity Check,
zonenweit). KI-Crawler und `requests` kommen durch, gemessen an elf
Kennzeichen — betroffen ist die Standardbibliothek der Sprache, in der die
meisten Agenten geschrieben sind. Pfadgenau abstellen liesse sich das ueber
eine Config Rule oder eine WAF-Ausnahme fuer `/mcp`; der hinterlegte Token hat
fuer beides keine Rechte. Zonenweit abschalten waere der falsche Tausch.

## 2026-08-03 — Zweite Pruefung: stimmen die Verknuepfungen zur KI?

Geprueft wurde, ob die Beschreibungen halten, was die Seiten sagen — und ob
das, was eine Maschine liest, mit dem uebereinstimmt, was ein Mensch liest.
Interne Verweise: **0 tot**, Zahlen ueber alle Seiten konsistent. Vier andere
Sachen stimmten nicht.

**Fuenf Seiten trugen denselben fremden Datensatz.** Aus einer Vorlage kopiert
behauptete das JSON-LD auf den Zitations-Messungen, auf der Android-Erhebung
und auf der MCP-Notiz, ihr Gegenstand sei die Print-gegen-Screenshot-Messung.
Jede dieser Seiten verlinkt im Fliesstext ihren richtigen Datensatz — nur die
maschinenlesbare Haelfte zeigte woanders hin. Jede erklaert jetzt den
Datensatz, um den es tatsaechlich geht; die MCP-Notiz erklaert stattdessen
eine `WebAPI`, denn das ist, was sie dokumentiert.

**Die Beschreibung der MCP-Notiz war die alte.** `meta description`,
`og:description` und `dateModified` beschrieben noch die Drei-Werkzeug-Fassung,
`article:published_time` widersprach dem `datePublished` im JSON-LD um einen
Tag. Genau diese Felder liest eine Vorschau oder ein Sprachmodell zuerst.

**`/tools/` war maschinell unsichtbar.** Keine strukturierten Daten, obwohl
zwei Werkzeuge gelistet sind, in der Sitemap **gar nicht vorhanden**, und die
Beschreibung nannte nur die Erweiterung. Dazu fehlten drei Zitations-Datensaetze
in der Sitemap, und der API-Katalog fuehrte die Datendateien, aber nicht die
API, die sie ausliefert.

**Die deutschen Schalternamen stimmten nicht.** Die Produktseite schrieb
„Quellenangaben hinzufuegen" und „Nachweiszeile"; in der Erweiterung heissen
sie **„Quellenangaben mitschreiben"** und **„Herkunftszeile"**. Wer danach
gesucht haette, haette sie nicht gefunden — derselbe Fehlertyp wie bei „Wo ist
die Funktion in der App?" am Vortag.

**Nachgezogen:** WebMCP im Browser bot nur drei der vier Werkzeuge an. Es
bietet jetzt auch `extract_citation` an, ueber denselben `/mcp`-Endpunkt
(same-origin), damit es nur eine Umsetzung der Extraktion gibt. Die Warnung bei
abgelehnten Quellen steht dort **ueber** den Feldern statt darin — weil ein
abgelehnter Datensatz einen Titel traegt, der wie ein Werk aussieht.

## 2026-08-03 — Usability-Pruefung der Domain: der Arbeitsprozess fehlte

Geprueft wurde, ob ein Aussenstehender auf provinglab.dev findet, wie man mit
dem MCP-Server Quellen automatisch in Nachweise verwandelt. Ergebnis: nein.

**Was gemessen wurde.** Startseite und `/tools/` erwaehnten den MCP-Server mit
**null** Treffern — er war ausschliesslich ueber `/notes/` erreichbar, also
ueber den Weg, den ein Leser zuletzt geht. Die Notiz selbst zaehlte **drei
Werkzeuge**, waehrend `tools/list` seit dem 2. August **vier** liefert;
`extract_citation` kam auf der Seite null Mal vor. `llms.txt` trug dieselbe
veraltete Aufzaehlung. Die Produktseite der Erweiterung stand inhaltlich beim
Stand vom 2. August 15:15 — ihre Funktionsliste endete bei „Sticky-Elemente
ausblenden", waehrend der Store-Text bereits Quellenangaben, Bereichsauswahl
und Pfad-in-die-Zwischenablage bewarb.

Damit war ausgerechnet das Werkzeug unbeschrieben, das den gefragten
Arbeitsprozess traegt.

**Neu gemessen fuer den Beitrag.** Zehn Wissenschaftsquellen durch
`extract_citation` am 3. August: **sieben vollstaendig** — Verfasser, Jahr, DOI,
Zeitschrift, mit RIS und BibTeX — **drei abgelehnt** mit `complete: false` und
einer Warnung, die die Sperre benennt. Zusammen 4,8 s, Median 0,45 s.

**Zwei Defekte nebenbei gefunden.**

1. Der CDN beantwortet Anfragen, die sich als `Python-urllib` ausweisen, mit
   **HTTP 403**, bevor der Worker sie sieht — der naheliegendste Weg aus einem
   Skript scheitert also stumm. Ein eigener User-Agent genuegt. Jetzt unter
   „What it does not solve" dokumentiert.
2. Ein abgelehnter Datensatz traegt trotzdem einen `title`, und der lautet dann
   „Checking your browser". Beim ersten Testlauf habe ich genau das uebersehen
   und PMC als Treffer gezaehlt. Der Beitrag sagt jetzt ausdruecklich: **das
   Warnfeld lesen, nicht den Titel** — mit dem Hinweis, dass der Fehler beim
   Schreiben des Absatzes gemacht wurde.

**Was geaendert wurde.** Vier Werkzeuge statt drei, `extract_citation` in der
Tabelle. Ein neuer Abschnitt „The workflow it was actually built for" mit der
Schleife ueber eine Leseliste und den Zahlen von heute. Ein Abschnitt zur
Arbeitsteilung: **der Endpunkt fuer die Menge, die Erweiterung fuer die, die er
abweist** — er liefert den Nachweis, nie das Dokument, und sieht nur, was ein
anonymer Besucher sieht. Beide schreiben dasselbe RIS-Format, also landet alles
in einer Bibliothek. Der Endpunkt steht jetzt als eigener Eintrag auf `/tools/`
und auf der Startseite; die Produktseite hat drei Funktionskarten und zwei
Anwendungsfaelle mehr, zweisprachig.

## 2026-08-03 — Neuer Beitrag: Wo Zitationsdaten tatsaechlich liegen

18 Wissenschaftsplattformen gemessen. **11 lieferten einen Datensatz, 10 davon
mit Verfassern und Jahr**, 7 Titel gegen Crossref bestaetigt.

Der Befund, der etwas aendert: **Die DOI aufzuloesen schlaegt den Besuch der
Artikelseite.** Dieselbe Arbeit, die Wileys eigene Seite ohne Seitenzahlen
ausliefert, kam ueber `doi.org` vollstaendig zurueck — Verfasser, Jahr,
Zeitschrift, Band, Seiten und ISSN, in 0,4 Sekunden, von einem Verlag, dessen
Artikelseiten serverseitige Leser rundweg abweisen.

Praktische Regel fuer eine Literaturliste: Wer die DOI hat, nimmt
`https://doi.org/…` statt der Adresse aus der Suchmaschine.

### Anwendungsfaelle, mit Grenzen

Vier Faelle im Beitrag: Belege fuer Quellen, die das Semester nicht ueberleben;
Literaturlisten in RIS-Saetze verwandeln; Quellen hinter einer Anmeldung, wo nur
der Browser hinkommt; lange Seiten fuer Sprachmodelle.

Dazu ein eigener Abschnitt, wofuer es **nicht** taugt: Ein Verlags-Export ist und
bleibt massgeblich; eine Bildschirmaufnahme ist kein qualifiziertes
elektronisches Dokument nach eIDAS; und fehlende Angaben werden nicht anderswo
beschafft und als Seitenangabe ausgegeben.

Rechtlich geprueft: Rohdaten verlinkt, Messzeitpunkt genannt, keine
Rangbehauptung, keine Herabsetzung Dritter, Verlagssperren als Richtlinie
bezeichnet und nicht als Fehler.

## 2026-08-03 — PubMed schreibt den Nachnamen vorn

Eine PubMed-Quelle ergab die Zitation `TA, G. & A, S. (2017)`. Richtig waere
`Graham, T. A. & Sottoriva, A.`

PubMed und viele Fachdatenbanken schreiben `Nachname Initialen` ohne Komma —
"Graham TA". Der Namenszerleger nahm ohne Komma an, das letzte Wort sei der
Nachname; bei dieser Schreibweise ist es genau umgekehrt. Erkennbar ist sie am
letzten Wort: ein bis drei Grossbuchstaben ohne Punkt sind Initialen, kein Name.

Die Rohform im RIS-Satz bleibt unveraendert — Literaturprogramme zerlegen selbst,
und was dort steht, soll das sein, was die Seite deklariert hat.

### Was an derselben Quelle richtig war

Titel, Band, Heft, DOI und ISSN stimmen mit Crossref ueberein. Zwei Abweichungen
sind keine Fehler: das Jahr (PubMed nennt 2017, Crossref 2016 — Online- gegen
Ausgabejahr) und die ISSN (e-ISSN gegen Print-ISSN). Nicht erfasst sind die
Seitenzahlen, weil PubMed sie auf dieser Seite nicht deklariert. Als `PB` steht
`J Pathol`, weil PubMed dort die Zeitschriftenabkuerzung eintraegt statt des
Verlags — uebernommen wie deklariert, nicht korrigiert.

## 2026-08-03 — Der RIS-Satz liegt jetzt neben dem PDF, nicht nur darin

Die Zitationsangaben standen an drei Stellen im PDF: in den Dokumentangaben, als
angehaengte `quelle.ris` und in der sichtbaren Fusszeile. Zwei davon findet
niemand: Die Fusszeile ist standardmaessig aus, und an den Anhang kommt man nur
ueber die Anlagen-Ansicht des Betrachters oder ein Werkzeug auf der
Kommandozeile.

Fuer eine Funktion, die man einschaltet, um zitieren zu koennen, ist das die
falsche Ablage. Der Datensatz wird jetzt **zusaetzlich als Datei neben das PDF**
gelegt — gleicher Name, Endung `.ris`. Ein Doppelklick zieht ihn in Citavi oder
Zotero.

Im PDF bleibt er ebenfalls: Wer das PDF weitergibt, gibt die Angaben mit. Die
Datei daneben ist fuer den, der gerade damit arbeitet.

Scheitert das Schreiben, laeuft die Aufnahme weiter — die Angaben stehen ohnehin
im PDF.

## 2026-08-03 — Ein Twitter-Handle ist kein Verfasser

Eine ResearchGate-Diskussion ergab `@ResearchGate` als Autor — im RIS-Satz, in
den PDF-Angaben und in der sichtbaren Zitationszeile. Ursache war
`twitter:creator` in der Verfasserkette: Das Feld benennt einen Kanal, keine
Person, und auf jeder Seite mit Twitter-Karte und ohne Verlagsangaben entstand
daraus ein erfundener Verfasser.

Entfernt. `twitter:site` bleibt als Herausgeber zulaessig, aber ohne das `@`.
Jeder Name, der mit `@` beginnt, faellt weg — ihn stillschweigend zu entstellen
waere schlechter, als ihn wegzulassen.

Der Fall steht als Testfall 13 in `tests/zitation.test.mjs`, damit er nicht
zurueckkommt.

## 2026-08-03 — Quellenangaben und Dateipfad dort, wo man sie braucht

**Quellenangaben im Aufnahmefenster.** Die Funktion gab es seit dem 2. August,
aber nur in den Einstellungen — beworben wurde sie im Store-Bild trotzdem. Ein
Schalter, den man erst suchen muss, ist fuer eine Entscheidung, die je nach Seite
anders ausfaellt, am falschen Ort. Jetzt im Popup neben dem Banner-Schalter und
im Kontextmenue, alle drei auf demselben Speicher.

Beide Schalter teilen sich eine Funktion. Zwei fast gleiche Bloecke nebeneinander
waeren zwei Orte, an denen dasselbe schiefgehen kann.

**Dateipfad in die Zwischenablage** (`copyPath`, Vorgabe aus). Gedacht fuer den
Weg vom Browser ins Terminal oder an ein Sprachmodell: aufnehmen, Strg+V, fertig.

Drei Formen, weil derselbe Pfad je nach Ziel anders aussehen muss:

| | |
|---|---|
| Windows | `C:\Users\Name\Downloads\seite.pdf` |
| WSL | `~/Downloads/seite.pdf` |
| macOS / Linux | `/home/name/Downloads/seite.pdf` |

Ein Windows-Pfad in einer Linux-Shell unter Windows fuehrt ins Leere. Die
Umrechnung einmal hier zu machen erspart sie jedes Mal von Hand — das ist der
eigentliche Nutzen fuer eine KI mit Terminalzugriff.

Geschrieben wird erst nach Abschluss des Downloads, weil der Browser bei
Namenskonflikten eine Zahl anhaengt und der Pfad vorher nicht feststeht. In
Firefox schreibt der Hintergrund selbst; in Chrome hat der Service Worker keine
Zwischenablage, dort uebernimmt der Tab. Scheitert beides, bleibt es beim
gespeicherten PDF — die Zwischenablage ist Zugabe, kein Teil der Aufnahme.

**Store-Bild 01 zeigte noch die alte Oberflaeche** (`Capture now`, `Shortcut:`).
Das Mockup ist handgebaut und wandert nicht automatisch mit. Jetzt mit beiden
Aufnahmeknoepfen, dem Banner-Schalter und der praezisierten Kuerzel-Beschriftung.

## 2026-08-03 — Neuer Beitrag: Arbeitsteilung zwischen Agent und Mensch

Eine gemischte Literaturliste durch den MCP-Endpunkt: **8 von 12 Quellen** wurden
zu vollstaendigen Datensaetzen mit RIS-Eintrag, in 13 Sekunden. Die uebrigen vier
sperren jeden serverseitigen Leser aus.

Der Beitrag argumentiert, dass die **Verweigerung der wertvollere Teil** ist. Ein
Werkzeug, das fuer jede Adresse etwas zurueckgibt, erzeugt aus einer Bot-Wand
eine Quellenangabe mit dem Titel *"Making sure you're not a bot!"* — formatiert,
vollstaendig aussehend, wertlos. Eine benannte Verweigerung dagegen sagt dem
Nutzer genau vier Adressen, die er selbst im Browser sichern muss.

Drei Einschraenkungen stehen ausdruecklich drin: die Aufteilung verschiebt sich
(EUR-Lex fing zwischen zwei Laeufen desselben Tages an, leer zu antworten),
zwoelf Quellen sind eine Vorfuehrung und keine Studie, und wo ein Verlag selbst
einen RIS-Export anbietet, ist dieser massgeblich und nicht dieses Werkzeug.

### Dabei behoben

Eine leere Antwort wurde als Titelproblem gemeldet ("nur der Seitenname steht
da") statt als das, was sie ist. EUR-Lex antwortet serverseitigen Lesern mit
HTTP 202 und null Bytes. Der Grund wird jetzt benannt, statt ihn der Seite
zuzuschieben.

## 2026-08-03 — Versionswache: der Paketbau bricht ab, wenn die Nummer schon vergeben ist

Vier Mal in Folge dasselbe Muster: Paket gebaut, hochgeladen, weitergearbeitet —
unter derselben Nummer. Die naechste Fassung trug dann eine Version, die im Store
bereits existierte. Aufgefallen ist es jedes Mal erst durch Nachfrage, nie durch
das Werkzeug.

`pack-firefox.py` und `chrome-mv3/pack.py` pruefen jetzt vor dem Bauen und
brechen ab, wenn die Nummer schon vergeben ist — bei Firefox gegen die
AMO-Versionsliste, bei Chrome gegen die bereits gebauten Pakete. Die Meldung
nennt den Befehl, der es loest.

Die Pruefung sitzt bewusst **im Paketbau**, nicht in einem eigenen Aufruf: Wer
ein Paket baut, will es einreichen. Ein Schritt, an den man sich erinnern muss,
wird vergessen; einer, der beim Bauen laeuft, nicht.

Bei der ersten Probe griff sie sofort: 2.20.0 war bei AMO bereits
veroeffentlicht. Stand jetzt **Firefox 2.21.0**, **Chrome 2.4.0**.

## 2026-08-03 — Bereichsauswahl nach dem Scrollen, und eine ehrlichere Beschriftung

Gemeldet: weit gescrollt, Bereich aufgezogen — im PDF stand etwas anderes.

Zwei Ursachen uebereinander. Die Auswahl gab **Fensterkoordinaten** zurueck,
waehrend die Aufnahme am Seitenanfang beginnt; und bei Bereichsauswahl brach die
Aufnahme **nach dem ersten Abschnitt** ab, der genau diesen Seitenanfang zeigt.
Alles unterhalb war nie im Bild, aus dem zugeschnitten wurde. Der erste Fehler
allein haette den Ausschnitt verschoben, der zweite machte ihn unmoeglich.

Die Auswahl liefert jetzt Dokumentkoordinaten, und die Aufnahme laeuft, bis der
untere Rand des Bereichs erfasst ist — nicht laenger, aber auch nicht kuerzer.

**`Shortcut:`** war eine schlechte Beschriftung: Das Kuerzel loest ausschliesslich
die ganze Seite aus, nicht die Bereichsauswahl. Jetzt steht dort
`Kuerzel fuer "Ganze Seite":`, in neun Sprachen.

## 2026-08-03 — Zwei Versionsreihen, und warum das Skript sie jetzt kennt

Firefox stand bei 2.19.0, das Chrome-Paket bei 2.2.0. Das ist kein Versehen,
sondern die Folge davon, dass beide Stores unterschiedlich oft angenommen haben.
`bump-version.py` fragte aber nur AMO ab und schrieb dieselbe Nummer in beide
Manifeste — die Chrome-Reihe sprang damit still um achtzehn Nummern.

Jetzt zaehlt das Skript beide getrennt:

- **Firefox** aus der AMO-Abfrage. Sie ist messbar, also wird gemessen.
- **Chrome** aus `CHROME_STAND` und den gebauten Paketen. Der Chrome Web Store
  bietet keine offene Abfrage der veroeffentlichten Version — eine Zahl, die von
  Hand gepflegt wird, aber im Code benannt steht, ist ehrlicher als eine, die aus
  einer Datei geraten wird.

Ein Fallstrick dabei: Der Chrome-Stand darf **nicht** aus
`chrome-mv3/manifest.json` kommen. Der Portierungslauf schreibt dort die
Firefox-Nummer hinein, und wer von dort liest, zaehlt die falsche Reihe hoch —
beim ersten Versuch wurde so aus 2.2.0 eine 2.20.0.

Stand: **Firefox 2.20.0** (2.19.0 ist bei AMO veroeffentlicht),
**Chrome 2.3.0** (2.2.0 war die letzte gebaute).

## 2026-08-03 — Bereichsauswahl lieferte ein zerstoertes Bild

Gemeldet an einer Doku-Seite: waagrechte Streifen, senkrecht gestauchter Inhalt,
untere Haelfte leer, kein durchsuchbarer Text. 194 KB Datei, null Woerter.

**Ursache.** Der Zuschnitt tauschte die Zeichenflaeche gegen den Ausschnitt aus,
liess aber `pxW` auf der alten Breite stehen. Alles Folgende — Kacheln, Seiten,
PDF — rechnet mit `pxW`, las also mit 2000 Punkten Breite aus einer Flaeche, die
nur noch 1000 breit war. Das Ergebnis ist genau das gemeldete Streifenmuster.

**Behebung.** `pxW` und `bigH` beschreiben ab dem Zuschnitt den Ausschnitt.
`big` ist keine Konstante mehr, sondern wird ersetzt.

**Dazu.** Die Textebene wird jetzt **mitgeschnitten statt verworfen**: die
Wortkoordinaten werden um den Ausschnitt versetzt, alles ausserhalb faellt weg.
Ein Bild ohne Text ist fuer den Zweck dieser Erweiterung — Belege, OCR,
Sprachmodelle — der halbe Nutzen. Zuvor war die Textebene beim Zuschnitt
absichtlich verworfen worden; das war zu vorsichtig.

**Verifikation.** `tests/zuschnitt.test.mjs`, acht Pruefungen am ausgelieferten
Code: Breite und Hoehe folgen dem Ausschnitt, gelesen wird an der richtigen
Stelle, die Textebene ueberlebt mit versetzten Koordinaten, und die Seitenbreite
wird richtig auf CSS-Pixel umgerechnet.

## 2026-08-03 — Version 2.19.0: Bereich mit der Maus auswaehlen

Statt eines festen Ausschnitts laesst sich der Bereich jetzt mit der Maus
aufziehen. Die Auswahl liegt in einem eigenen Overlay ueber der Seite, nicht in
ihr: so kann kein Klick versehentlich einen Link ausloesen, und der Zustand der
Seite bleibt unberuehrt. Waehrend des Ziehens steht die Groesse in Pixeln daneben.

Abbrechen ist ausdruecklich vorgesehen — Esc, rechte Maustaste oder ein Zug
unter zwoelf Pixeln. Ein Abbruch erzeugt keine Datei, keine Meldung und keinen
Fehlerzustand; ein Werkzeug, das den Nutzer in eine angefangene Auswahl
einsperrt, waere schlimmer als eines ohne Auswahl.

Der Zuschnitt geschieht erst nach dem Zusammensetzen der Aufnahme, nicht davor:
Abschnitte zusammenfuegen, Nebenbereiche behandeln, skalieren — das ist fuer
alle Aufnahmearten dasselbe. Ein eigener Zweig weiter oben waere ein zweiter
Ort fuer dieselben Fehler. Die Textebene faellt beim Zuschnitt weg, weil ihre
Koordinaten sich auf das ganze Dokument beziehen; eine falsche Textebene waere
schlechter als keine.

### Zwei Fehler auf dem Weg dorthin

**Der Knopf trug den alten Text.** Die neuen Bezeichnungen standen in
`i18n-data.js`, aber `_locales/*/messages.json` hat Vorrang und trug weiter
"Capture now". Jetzt in allen neun Sprachen gepflegt, `i18n-data.js` daraus
erzeugt.

**Die Chrome-Fassung blieb zurueck.** Der Portierungslauf bricht ab, wenn ein
Patch nicht genau so oft greift wie erwartet — und der Zuschnitt legt eine
fuenfte Zeichenflaeche an, wo vier erwartet waren. Das ist die Absicht dieser
Pruefung: lieber ein Abbruch als eine Chrome-Fassung, in der eine Zeichenflaeche
im Service Worker nicht existiert. Erwartungswert angepasst, beide Fassungen
wieder deckungsgleich.

## 2026-08-03 — Version 2.19.0: Schalter im Hauptfenster und ein Fehler, den nur der Integrationstest fand

### Der Fehler zuerst

Alle bisherigen Pruefungen liefen gegen **Ausschnitte** von `content.js` —
einzelne Funktionen, aus der Datei geschnitten und im Seitenkontext aufgerufen.
Ein Test, der die Datei als Ganzes laedt und ueber ihre echte
Nachrichten-Schnittstelle anspricht, zeigte sofort: **`collectSource` lieferte
nichts.**

Ursache: `nurSeitenname` und `nurNummer` wurden in der Warnungspruefung benutzt,
aber erst siebzig Zeilen weiter unten deklariert. JavaScript wirft dort einen
`ReferenceError`, und das `try`/`catch` des Listeners verschluckte ihn. Die
gesamte Quellenerfassung war in der Erweiterung tot, waehrend sie im
MCP-Endpunkt einwandfrei lief — derselbe Code, andere Umgebung.

`tests/integration.py` prueft das jetzt an drei Seitenarten: Skript laeuft ohne
Laufzeitfehler, `hideSticky` antwortet, `collectText` liefert Woerter und
Bloecke, `collectSource` liefert eine Quelle, und die Seitenhoehe wird nicht
kaputtgemacht.

### Schalter im Hauptfenster

Bisher liess sich das Ausblenden nur ueber die Einstellungsseite oder das
Kontextmenue umlegen. Es steht jetzt im Popup, weil es als einziges die
**Aufnahme sichtbar veraendert** — alle uebrigen Einstellungen werden einmal
gesetzt und vergessen. Der Wert liegt im selben Speicher wie zuvor: wer ihn im
Popup umlegt, sieht ihn in den Einstellungen und im Kontextmenue umgelegt.

Nach dem Umschalten erscheint eine kurze Rueckmeldung, welche Wirkung die
naechste Aufnahme hat. Schlaegt das Speichern fehl, springt der Schalter
zurueck — eine Anzeige, die etwas anderes behauptet als der Speicher, waere
schlimmer als gar keine.

### Sichtbaren Bereich aufnehmen

Zweiter Knopf, ein einziger Abschnitt. Bewusst **kein zweiter Ausgabeweg**:
dieselbe Kette, derselbe PDF-Schreiber, dieselbe Textebene, dieselbe
Nachweiszeile mit Zitation, Adresse, Zeitpunkt und Pruefsumme. Ein eigener Pfad
waere ein zweiter Ort fuer dieselben Fehler.

### Ausgeliefert

Beide Fassungen auf demselben Stand, Pakete gebaut:
`full-page-pdf-snap-firefox-2.19.0.zip` und
`full-page-pdf-snap-chrome-2.19.0.zip`.

## 2026-08-03 — Zustimmungsdialoge: nicht nur haesslich, sondern der Grund fuer abgebrochene Aufnahmen

Bisher wurden nur `position: fixed` und `sticky` ausgeblendet. Gemessen an acht
Seiten reichte das nicht:

- **Bei vier von acht war der Bildlauf gesperrt** (`overflow: hidden` am
  Dokument). Das ist kein Schoenheitsfehler: Bei spiegel.de meldete die Seite
  dadurch **900 Pixel Hoehe statt 43.101** — die Aufnahme waere auf einen
  einzigen Bildschirm zusammengeschrumpft, ohne dass es jemandem auffaellt.
- **Zwei von sechs Overlays trugen `position: absolute`**, eines davon ueber dem
  gesamten Sichtfenster. Die alte Regel sah sie nicht.

Erkannt wird jetzt nach Bauart: was sich als Dialog ausweist (`dialog[open]`,
`role=dialog`, `aria-modal`), oder was hoch gestapelt, positioniert und
grossflaechig ist. **Keine Namensliste** — die muesste gepflegt werden und waere
an dem Tag falsch, an dem eine Seite ihre Klassen umbenennt.

### Der Fehler, den diese Aenderung zuerst verursacht hat

Die erste Fassung blendete bei zeit.de den Hauptcontainer aus: hoch gestapelt,
absolut positioniert, grossflaechig — alle Merkmale erfuellt. Die Seitenhoehe
fiel von 48.437 auf 900 Pixel. Aus Stoerungsbereinigung wurde Datenverlust.

Zwei Bremsen dagegen: Was mehr als ein Viertel des Seitentextes traegt, ist
Inhalt. Und was hoeher ist als anderthalb Fensterhoehen, wird gescrollt und ist
damit ebenfalls Inhalt — Zustimmungsdialoge passen auf einen Bildschirm.

### Warum ausgeblendet und nicht weggeklickt

[Autoconsent](https://github.com/duckduckgo/autoconsent) und
[Consent-O-Matic](https://github.com/Consent-O-Matic/) loesen dasselbe Problem
anders: Sie **klicken** die Dialoge weg. Fuer taegliches Surfen ist das richtig.

Fuer ein Aufnahmewerkzeug ist es das nicht. Ein Klick auf "Ablehnen" oder
"Akzeptieren" ist eine Willenserklaerung im Namen des Nutzers, setzt Cookies und
veraendert den Zustand der Seite dauerhaft. Diese Erweiterung blendet nur fuer
die Dauer der Aufnahme aus und stellt danach jeden Eingriff zurueck — sie
entscheidet nichts, sie fotografiert.

### Gemessene Wirkung

| Seite | Bildlauf | Hoehe vorher | nachher |
|---|---|---|---|
| spiegel.de | gesperrt | 900 | **43.101** |
| zeit.de | gesperrt | 48.437 | 48.437 (unveraendert — richtig) |
| kurier.at | gesperrt | 36.452 | 36.452, Overlay-Text entfernt |
| orf.at | gesperrt | 6.369 | 6.369, Overlay-Text entfernt |

## 2026-08-02 — Was die Konkurrenz besser macht, und was davon uebertragbar war

Geprueft, wie Zotero es loest — der Unterbau von Citoid. Zotero arbeitet eine
Prioritaetskette ab: seitenspezifische Uebersetzer (100), unAPI (300), COinS
(310), DOI (320), eingebettete Angaben (400). **Wir implementieren nur die
unterste Stufe.**

Naheliegend waere gewesen, COinS und unAPI nachzuruesten. Gemessen an zehn
Seiten, darunter vier Bibliothekskataloge: **unAPI kommt nirgends vor, COinS nur
bei Wikipedia** — und dort beschreiben die Spans die *zitierten* Quellen des
Artikels, nicht den Artikel selbst. Fuer "diese Seite zitieren" also wertlos.
Ein negatives Ergebnis, das Arbeit an einer toten Ebene erspart hat.

Zotero holt seine Abdeckung aus 600 seitenspezifischen Uebersetzern. Das ist
kein Verfahren, das sich abkuerzen laesst — es ist gepflegte Handarbeit.

### Was tatsaechlich uebertragbar war

**Koerperschaft als Urheber.** Bei Behoerden-, Statistik- und Rechtsquellen gibt
es keine Person, und das ist kein Mangel: nach APA ist dort die herausgebende
Einrichtung der Urheber. Statistik Austria, Statistisches Bundesamt, EUR-Lex —
die Angabe steht in der Seite, wurde aber verworfen.

**Zwei echte Fehler, gefunden beim Vergleich der unvollstaendigen Datensaetze:**

- bioRxiv liefert `| bioRxiv` als Seitentitel. Das Abschneiden des
  Seitennamen-Anhaengsels machte daraus erst einen leeren, dann einen Titel, der
  nur noch aus dem Namen des Servers bestand. Jetzt: Mindestlaenge beim
  Abschneiden, und wenn nur der Seitenname uebrig bleibt, ist es keine
  Quellenangabe, sondern eine Warnung.
- Damit sinkt die Zahl gelieferter Datensaetze von 13 auf 12 — **eine
  Verbesserung, obwohl die Zahl faellt.** Ein Datensatz, dessen Titel der Name
  des Servers ist, war nie einer.

### Was offen bleibt

Die Koerperschaftsregel hat die Zahl vollstaendiger Zitationen nicht erhoeht,
weil bei diesen Quellen weiterhin das Jahr fehlt. Fuer eine laufend
aktualisierte Statistikseite ist "o. J." mit Abrufdatum aber die *richtige*
Zitierweise — hier misst die eigene Kennzahl am Zweck vorbei, nicht die Daten.
Das ist als naechstes zu klaeren, nicht durch Nachbessern der Extraktion.

Stand nach den Aenderungen, gegen Citoid: 8 zu 7 vollstaendige Zitationen,
0 zu 2 Zitationen aus Sperrseiten, Faktor 3,6 schneller.

## 2026-08-02 — Gemessen gegen Citoid, und eine Schwelle fuer Beitraege

Die Zitationserfassung des MCP-Endpunkts wurde an 26 Quellen aus zwoelf
Faechern gemessen — und zum ersten Mal **gegen ein fremdes Werkzeug**. Ohne
Vergleich ist "13 von 26" keine Aussage ueber Qualitaet, sondern eine Zahl ohne
Massstab.

Massstab ist **Citoid** (Wikimedia), das dasselbe Problem loest, oeffentlich
erreichbar ist und auf den Zotero-Translatoren aufsetzt.

| | eigener Endpunkt | Citoid |
|---|---|---|
| vollstaendige Zitationen | **8** | 8 |
| Datensatz ueberhaupt | 13 | **20** |
| **Zitation aus einer Sperrseite** | **0** | 2 |
| Median Sekunden | **0,34** | 1,63 |
| langsamster Aufruf | **10,0** | 29,2 |

Gleich viele vollstaendige Zitationen, in einem Drittel der Zeit. Citoid liefert
haeufiger *etwas* — aber zwei dieser Datensaetze sind Verweise auf eine
Bot-Wand: fuer EconStor und SSOAR gab Citoid *"Making sure you're not a bot!"*
als Titel des Werkes aus. Formatiert, vollstaendig aussehend, wertlos.

Ehrlich in die andere Richtung: Citoid erreicht drei Verlage, die uns aussperren
(MDPI, PeerJ, OECD). Wir erreichen zwei, die es verfehlt (Zenodo, Wikipedia).

### `provinglab-bench` — der Ablauf entscheidet, ob ein Beitrag entsteht

Neues Werkzeug, woechentlich ueber `backup-catchup` (drei Slots plus
Reboot-Nachlauf, weil der Rechner nicht durchlaeuft). Es misst beide Dienste an
derselben Liste und prueft drei Bedingungen:

1. nicht schlechter als der Vergleich bei vollstaendigen Zitationen,
2. **keine** eigene Zitation aus einer Sperrseite,
3. mindestens Faktor 1,5 schneller.

Halten nicht alle drei, entsteht kein Beitrag. Tempo allein genuegt
ausdruecklich nicht — das waere die falsche Botschaft fuer eine Seite, die
Messungen veroeffentlicht.

### Zwei Messfehler, die der Lauf selbst aufgedeckt hat

Der erste Durchgang meldete 26-mal `HTTP 403` in je 0,13 s. Zu schnell fuer
einen echten Abruf — und daran erkennbar: `urllib` sendet
`Python-urllib/3.x`, und Cloudflares Bot-Schutz weist genau diese Signatur ab.
`requests`, `node-fetch`, Go und Browser kommen durch. Wer den Endpunkt aus
einem Skript anspricht, sollte das wissen.

Der zweite: Citoid begrenzt anonyme Zugriffe. Ab dem zwoelften Aufruf kam
`HTTP 429`. Diese Antworten als "Citoid kann es nicht" zu zaehlen haette den
Vergleich zugunsten der eigenen Seite verfaelscht. Der Lauf wartet jetzt
zwischen den Aufrufen und wiederholt nach einem 429.

# Changelog

<!-- change-stream:auto-block:2026-08-06:START -->
### 2026-08-06 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 4 Events, generiert 2026-08-07T09:00_

**Aktivitaet:** 2 Datei(en), 4 Tool-Calls (2 Edit, 1 Write, 1 Bash), 2 Session(s).

**Beruehrte Dateien:**
- `full-page-pdf-snap-public/tools/store-text-pruefen.py` (2x)
- `full-page-pdf-snap-public/PLAN-LINKKARTE.md` (1x)

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && git add -A store-texte tools && git -c user.name="Bubu89" -c user.email="<adress`

<!-- change-stream:auto-block:2026-08-06:END -->


<!-- change-stream:auto-block:2026-08-05:START -->
### 2026-08-05 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 16 Events, generiert 2026-08-06T09:00_

**Aktivitaet:** 8 Datei(en), 16 Tool-Calls (13 Edit, 2 Write, 1 Bash), 2 Session(s).

**Beruehrte Dateien:**
- `pdf-writer.js` (6x)
- `background.js` (2x)
- `chrome-mv3/port.py` (2x)
- `rechtscheck.py` (1x)
- `zeitanker.js` (1x)
- `background.html` (1x)
- `options.html` (1x)
- `PLAN-ERWEITERUNG.md` (1x)

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && git add -A && git commit" fand dort nichts.

`extract_citation(url)` liest die Zitationsangaben, die eine beliebige Seite
ueber sich selbst erklaert, und liefert einen strukturierten Datensatz samt
fertigem **RIS** und **BibTeX**. Erkannt werden Zeitschriftenaufsatz,
Buchkapitel, Buch, Konferenzbeitrag, Hochschulschrift, Preprint, Bericht,
Datensatz, Video und Internetquelle.

An elf Quellen geprueft: **acht von acht erreichbaren korrekt eingeordnet**.
Drei Verlage (MDPI, ScienceDirect, Wiley) sperren serverseitige Leser mit
HTTP 403 aus — das wird als 403 gemeldet, nicht als leeres Ergebnis. Genau
dort hilft die Erweiterung, die im Browser des Nutzers laeuft: die beiden Wege
ergaenzen sich, und keiner ersetzt den anderen.

Grenzen stehen in der Antwort selbst: serverseitig gelesen, ohne JavaScript;
was eine Seite nachtraegt, ist unsichtbar. Ziel-Adressen werden auf oeffentliche
Hosts eingeschraenkt, damit der Endpunkt kein Sprungbrett auf interne Dienste
wird, und der Leser nennt sich im User-Agent, damit ihn aussperren kann, wer
das moechte.

### Typerkennung: ISBN schlaegt Zeitschriftentitel

Repositorien fuellen fuer einen Sammelbandbeitrag oft beide Felder. Bisher
gewann der Zeitschriftentitel, und ein Handwoerterbuch-Artikel wurde als
Zeitschriftenaufsatz zitiert. Jetzt entscheidet das eindeutigere Merkmal: eine
ISBN mit Seitenangabe ist ein Kapitel, eine ISSN ein Periodikum. Belegt an
SSOAR.

Weiter erkannt: Dissertationen ueber `citation_dissertation_institution`,
Tagungsbaende ueber `citation_conference_title`, Videos ueber schema.org
`VideoObject` — dort ist der Kanal der Urheber und das Hochladedatum das Jahr,
weil `citation_*`-Felder fehlen. Beitraege in Sammelbaenden erscheinen als
„In <Werk> (S. x–y)" und im RIS unter `T2` statt `JO`, weil
Literaturprogramme `JO` nur bei Periodika auswerten.

## 2026-08-02 — Fuer wissenschaftliches Arbeiten: Quellenangaben und Druckumbruch

Zwei Erweiterungen, beide zuerst gemessen und dann gebaut.

### Seitenumbruch trifft keine Zeilen mehr

Der mehrseitige Modus schnitt bisher blind alle `pageHeightPx` Pixel. An vier
Verlagsseiten (Springer, PLOS ONE, MDPI, Wikipedia) gemessen: **30 von 46
Schnitten liefen mitten durch eine Textzeile.** Wird der Schnitt stattdessen in
die naechste Luecke gezogen, sind es **2 von 47** — die beiden Ausnahmen sind
Bloecke, die hoeher sind als das Toleranzfenster von 12 Prozent; dort bleibt nur
der harte Schnitt. Der Preis ist ein leerer Rand von **1,1 bis 2,5 Prozent** je
Seite.

Unteilbar sind nicht nur Textzeilen: Bilder, Tabellen, Codebloecke und
eingebettete Rahmen zaehlen mit. Ein Schnitt durch eine Abbildung ist derselbe
Fehler wie einer durch einen Satz.

Neu ist ausserdem das Format **A4**: die Seitenhoehe wird aus der aufgenommenen
Breite abgeleitet (180 x 267 mm Satzspiegel), sodass eine Seite das Blatt
ausfuellt, ohne beim Drucken skaliert zu werden.

### Die Textebene ueberlebt den Seitenumbruch

Bisher fiel sie weg, sobald mehr als eine Seite entstand — gedruckte Fassungen
waren also nicht durchsuchbar. Jetzt merkt sich jede Seite ihren Beginn im
Gesamtbild (`yPx`), und jedes Wort landet auf der Seite, auf der es abgebildet
ist. Gemessen am Testdokument: **100 Prozent der Woerter wiederauffindbar**
ueber zwei Seiten hinweg.

### Quellenangaben im PDF

Gelesen wird ausschliesslich die Seite, die ohnehin im Browser steht. An sechs
Wissenschaftsseiten geprueft: **fuenf liefern die vollstaendige Zitation** ueber
`citation_*`-Angaben im Seitenkopf (arXiv, Springer, PMC, PLOS, MDPI); Wikipedia
ueber schema.org. Ein Abruf bei einem Zitationsdienst haette **nichts ergaenzt** —
und haette diesem verraten, welche Arbeit gerade gelesen wird.

Erfasst werden Titel, Verfasser, Jahr, Zeitschrift, Band, Heft, Seiten, DOI,
ISSN/ISBN, Verlag, Sprache, Lizenz, kanonische Adresse, Fassungsadresse,
Aenderungsdatum sowie **Abrufzeitpunkt mit Uhrzeit und Zeitzone** — Datum allein
genuegt nicht, weil Seiten sich im Lauf eines Tages aendern.

Das landet an drei Stellen:

- **sichtbare Zeile** ueber der Nachweiszeile, im Format APA 7
- **Dokumentangaben** (Titel, Verfasser, Zitation, DOI)
- **angehaengter RIS-Satz** (`quelle.ris`) fuer Citavi, Zotero und EndNote —
  herauszuholen mit `pdfdetach -saveall` oder ueber die Anlagen-Ansicht

Geraten wird nichts. Liegt ein Feld nicht vor, fehlt es. Namen werden nur
umgestellt, wenn die Form erkennbar ist — bei Namenszusaetzen wie *van der* oder
*de la* bleibt der Name unveraendert, weil ein falsch zerlegter Name schlimmer
ist als ein nicht gekuerzter.

Zwei Falschangaben wurden dabei behoben, bevor sie ausgeliefert wurden:
`document.lastModified` liefert bei dynamischen Seiten den Zeitpunkt des
Seitenaufbaus und haette *"zuletzt geaendert: heute"* behauptet; und ein
Verlagsdatum wie `Jun 23, 2023` ist kein gueltiges RIS-Datum und laesst
Importprogramme stolpern.

### Originaldatei des Verlags — abschaltbar, Vorgabe aus

Wo die Seite eine Volltextadresse nennt, kann die Datei danebengelegt werden.
Das ist der **einzige** Vorgang, der eine Verbindung aufbaut, deshalb ist er
standardmaessig aus und in PRIVACY.md benannt. Geholt wird nur die Adresse, die
die Seite selbst angibt — derselbe Abruf, den ein Klick auf "PDF" ausloest, mit
demselben Zugang. Was hinter einer Schranke liegt, bleibt dort.

## 2026-08-02 — Fusszeile war unsichtbar, sobald eine Textebene dabei war

Beim ersten echten Gebrauch beider neuer Funktionen zugleich — Herkunftsfuss
und unsichtbare Textebene — fehlte im Ergebnis der Fusstext. Der graue Balken
war da, `pdftotext` fand den Text, sichtbar war er nicht.

**Ursache.** Textrendermodus (`Tr`) und horizontale Laufweite (`Tz`) gehoeren
nach ISO 32000 zum Grafikzustand, nicht zum Textobjekt. Sie ueberleben `ET`.
Die Textebene setzt je Wort `3 Tr` (unsichtbar); die danach geschriebene
Fusszeile erbte diesen Zustand vom letzten Wort — samt dessen Laufweite.

**Behebung.** Die Textebene wird in `q`/`Q` geklammert. Das setzt den
Grafikzustand zurueck und wirkt unabhaengig davon, was danach in den
Inhaltsstrom geschrieben wird — anders als ein blosses `0 Tr` in der
Fusszeile, das denselben Fehler beim naechsten Zusatz wiederholen wuerde.

Der Fehler konnte vorher nicht auffallen: einzeln funktioniert jede der beiden
Funktionen. Nur ihre Kombination war ungeprueft.

## 2026-08-02 — Sicherheitspruefung: Repository, GitHub, Cloudflare

**Repository.** Die vollstaendige Historie (104 Commits) auf Tokens, private
Schluessel und API-Geheimnisse durchsucht — **nichts gefunden**.

Zwei andere Funde:
- **29 absolute Pfade des Entwicklungsrechners** in CHANGELOG.md, eingetragen
  vom Aggregator des Arbeitsplatzes. In einem oeffentlichen Repository geben
  sie Kontonamen und Verzeichnisstruktur preis und nuetzen keinem Leser. Jetzt
  repo-relativ, mit Warnhinweis im Kopf der Datei.
- **`__pycache__/*.pyc` war versioniert.** Ein Kompilat traegt den absoluten
  Pfad seiner Quelldatei im Klartext. Aus der Versionierung entfernt und in
  `.gitignore` aufgenommen.

Die private Kontaktadresse in PRIVACY.md und about/ bleibt: Sie ist die
bewusst gewaehlte Adresse der pseudonymen Publikation, kein Versehen.

**GitHub.** Secret Scanning und Push-Schutz waren bereits aktiv — letzterer
verhindert, dass ein Geheimnis ueberhaupt hochgeladen wird. Keine Actions,
keine Repository-Secrets, also keine Angriffsflaeche dort. Ergaenzt:
Schwachstellen-Warnungen und automatische Sicherheitsfixes (Dependabot).
Wiki und Projects waren aktiv, aber ungenutzt — abgeschaltet, weil eine offene
Flaeche ohne Zweck nur Angriffsflaeche ist.

**Cloudflare.** HSTS, TLS 1.2 als Minimum, HTTPS-Zwang, Browser-Integritaet
und die vier Sicherheits-Header standen bereits. Zwei Luecken geschlossen:

- **Content-Security-Policy** ergaenzt. Gemessen: Die Seite laedt von keinem
  fremden Host — kein Skript, kein Stil, keine Schrift, kein Bild. Die
  Richtlinie ist entsprechend eng, mit `frame-ancestors 'none'` (ersetzt
  x-frame-options), `object-src 'none'`, `base-uri 'self'`,
  `form-action 'none'`. `'unsafe-inline'` bleibt noetig, weil CSP auch
  `application/ld+json` erfasst und die strukturierten Daten sonst wegfielen.
  Nach dem Setzen geprueft: null Konsolenfehler, JSON-LD unveraendert im DOM.
- **SSL von „full" auf „full (strict)".** Vorher prueft Cloudflare das
  Zertifikat des Ursprungs nicht — ein Angreifer zwischen Cloudflare und
  GitHub Pages haette ein beliebiges Zertifikat vorzeigen koennen. GitHub hat
  ein gueltiges Zertifikat fuer beide Hostnamen (Zustand „approved"), deshalb
  traegt strict. Mit Rueckrollung getestet: alle Pfade 200.

Der Signaturschluessel des OAuth-Endpunkts steht weiterhin offen im Code. Das
ist dokumentiert und beabsichtigt: Er verhindert nur, dass ein erfundenes
Token als gueltig gilt, und schuetzt keinen Zugang.

## 2026-08-02 — auth.md gruen, 13 von 15

`authMd` besteht: „Auth.md support detected (anonymous)".

**Wie es dazu kam, und was daran lehrreich ist.** Ich habe vier Runden lang
geraten, welche Struktur der `agent_auth`-Block braucht — jeweils aus der Prosa
der Fehlermeldung abgeleitet. Jede Runde brachte eine neue Meldung und keinen
Fortschritt. Erst der Blick in die Spezifikation selbst
(github.com/workos/auth.md) zeigte, dass die Felder anders heissen als die
Beschreibung nahelegt: **`identity_types_supported`**, nicht
`supported_identity_types`; **`credential_types_supported`** je Identitaetstyp,
nicht eine flache Liste daneben. Danach nannte der Pruefer die letzte Luecke
praezise — `claim_uri` — und die war in einem Zug gefuellt.

Vier Runden Raten gegen einen Blick in die Quelle. Die Quelle war schneller.

**Zwei neue Endpunkte, beide echt:**

`/oauth/claim` antwortet `claimable: false, reason: no_accounts` — eine anonyme
Identitaet an ein Konto zu binden setzt Konten voraus, und es gibt keine.
`/oauth/revoke` bestaetigt jeden Widerruf und sagt dazu, dass er nichts
aendert, weil ein Token ohnehin nichts freischaltet. Beide sagen die Wahrheit,
statt zu schweigen oder etwas vorzugeben.

**Verbleibend:** `dnsAid` haengt am Registrar (`cloudflare_dns: false`,
`ds_records: []`), nicht an der Zone. `a2aAgentCard` verlangt einen Agenten,
der Aufgaben bearbeitet — eine Publikation tut das nicht.

## 2026-08-02 — OAuth-Discovery gruen, 12 von 15

`oauthDiscovery` besteht: `/.well-known/oauth-authorization-server` nach
RFC 8414 mit issuer, token_endpoint, jwks_uri und grant_types_supported —
ausgeliefert vom Worker, nicht als statische Datei behauptet. Der Fluss wurde
end-to-end durchgespielt: registrieren, Token holen, MCP damit aufrufen.

**`authMd` bleibt offen.** Der Pruefer nannte in drei aufeinanderfolgenden
Laeufen jeweils eine andere Anforderung an den `agent_auth`-Block:
zuerst eine `skill`-URL, die auf `/auth.md` zeigt (gesetzt), dann
Identitaetstypen als eigene Objekte statt flacher Listen (gesetzt), dann
`credential_types_supported` statt `credential_types` (gesetzt) — und meldet
weiterhin „agent_auth metadata was not found". Die Anforderung ist aus den
Rueckmeldungen nicht vollstaendig rekonstruierbar; weiteres Raten waere
Aufwand ohne erkennbaren Nutzen fuer irgendeinen realen Client. Der Block
enthaelt, was die verlinkte Spezifikation nennt, und `/auth.md` beschreibt den
Weg vollstaendig und in Prosa.

**`dnsAid` haengt nicht an der Zone.** Die HTTPS-Records stehen und loesen
oeffentlich auf; DNSSEC ist in der Zone aktiviert, Algorithmus 13, Key-Tag
2371. Beim Registrar ist der DS-Eintrag aber leer, und der Grund steht dort
ebenfalls: `cloudflare_dns: false`. Der Registrar fuehrt die Domain nicht als
Cloudflare-DNS-verwaltet, obwohl die Nameserver gesetzt sind — daran haengt
die automatische DS-Uebernahme. Die Domain ist einen Tag alt und traegt noch
`addperiod`. Ueber die Zone-API ist das nicht aufloesbar; ein Registrar-Token
mit Schreibrechten waere die Ebene, auf der Kontaktdaten, Auto-Renew und
Transfer haengen — dafuer zu weitreichend.

## 2026-08-02 — OAuth: echt gebaut statt behauptet

Der Pruefer verlangte bei `auth.md` ein **nicht leeres**
`authorization_servers` — obwohl RFC 9728 die leere Liste ausdruecklich
erlaubt. Statt einen Eintrag zu erfinden, gibt es den Server jetzt wirklich.

**Was der Worker seit Version 1.2.0 kann:**

| Pfad | Verhalten |
|---|---|
| `/.well-known/oauth-authorization-server` | Metadaten inkl. `agent_auth`-Block |
| `POST /oauth/register` | Dynamische Registrierung nach RFC 7591, liefert eine stabile `client_id` |
| `POST /oauth/token` | Client Credentials, echtes signiertes Token, eine Stunde gueltig |
| `/oauth/authorize` | weist ab und erklaert warum — es gibt nichts zu autorisieren |
| `/oauth/jwks` | leer, die Signatur ist symmetrisch |

Vollstaendig durchgespielt: registrieren, Token holen, MCP damit aufrufen.

**Warum das kein Etikettenschwindel ist.** Manche MCP-Clients verbinden sich
ohne Autorisierungsserver gar nicht erst — fuer die ist das ein echter
Zugangsgewinn. Was hier ausdruecklich *nicht* passiert: so zu tun, als wuerde
damit etwas geschuetzt. Der MCP-Endpunkt antwortet mit und ohne Token
identisch (gemessen: beide Male dieselben drei Werkzeuge), jede Registrierung
wird angenommen, `agent_auth.authentication_required` steht auf `false`, und
`auth.md` sagt im ersten Absatz: *it does not have to*.

Der Signaturschluessel steht offen im Code. Er verhindert nur, dass ein
erfundenes Token als gueltig durchgeht — er schuetzt keinen Zugang, und ihn
geheim zu halten waere Theater.

`authorization_servers` in der Protected Resource Metadata ist damit
wahrheitsgemaess befuellt, ergaenzt um `authentication_required: false`, damit
niemand mehr hineinliest als dasteht.

## 2026-08-02 — Ein Token statt drei, alle Zone-Einstellungen gesetzt

**Token aufgeraeumt.** `provinglab-zone-full` selbst ueber die API erstellt und
gegen die Zone gemessen: DNS Write, Zone Settings Write, Cache Settings Write,
Zone Transform Rules Write, Cache Purge, Zone Read, Workers Routes Write —
alles auf provinglab.dev beschraenkt, Ablauf 2027-08-02. `rapid-night-d114`
geloescht, nachdem der Ersatz nachweislich jeden Endpunkt erreicht; er hatte
kein Ablaufdatum und stand am 01./02.08. im Chatverlauf.

**Damit gesetzt, was bisher an fehlenden Rechten scheiterte:**
Always Use HTTPS (http:// antwortet jetzt mit 301), HSTS ueber 180 Tage
inklusive Subdomains, min. TLS 1.2 statt 1.0, Early Hints, 0-RTT und
Always Online. Cache geleert, alles gegen die laufende Seite nachgemessen.

**Registrar-Zugriff bewusst nicht ausgeweitet.** DNSSEC haengt auf `pending`,
weil beim Registrar kein DS-Eintrag hinterlegt ist — mit einem Nur-Lese-Token
geprueft: `ds_records: []`. Setzen liesse sich das nur mit
„Registrar Domains Admin", also der Ebene, auf der Kontaktdaten, Auto-Renew
und Transfer haengen. Fuer einen einzelnen Pruefpunkt steht das in keinem
Verhaeltnis; der Lesetoken wurde nach der Diagnose sofort wieder geloescht.
Ein Klick unter DNS → Settings erledigt es.

Stand: 11 von 15, Level 5 (Agent-Native).

## 2026-08-02 — Sicherheitspruefung der Agent-Ebenen: zwei Funde, beide behoben

Nach dem Aufbau geprueft statt angenommen. Zwei echte Maengel:

**1. Verfuegbarkeitsrisiko durch die Worker-Route (schwerwiegend).**
Die Route `provinglab.dev/*` stand auf `request_limit_fail_open: false`. Ist
das Worker-Kontingent erschoepft — im freien Tarif 100.000 Anfragen am Tag —
antwortet damit die **ganze Website** mit einem Fehler, statt auf GitHub Pages
zurueckzufallen. Ein einzelner Aufrufer haette die Seite fuer den Rest des
Tages abschalten koennen. Das ist das Gegenteil dessen, wofuer Cache-Regel und
`serve_stale` gebaut wurden. Jetzt `true`: bei Ueberlastung liefert der
Ursprung weiter, nur die Zusatzfunktionen fallen aus.

**2. Pfadumgehung im MCP-Werkzeug `get_measurement_data`.**
Die Beschraenkung pruefte, ob der zusammengesetzte Pfad mit `/data/` beginnt.
`"../.well-known/oauth-protected-resource"` erfuellt das — der Server
normalisiert anschliessend, und die fremde Datei wurde ausgeliefert. Gemessen,
nicht vermutet. Kein Datenabfluss moeglich, weil auf dieser Domain ohnehin
alles oeffentlich ist und fremde Hosts korrekt abgewiesen wurden (nur der
Pfadanteil einer URL wird uebernommen, kein SSRF). Trotzdem war die
Beschraenkung wirkungslos. Jetzt wird der Dateiname geprueft statt der Pfad
zusammengesetzt: `^[A-Za-z0-9._-]+\.json$`.

**Ergaenzt: CORS.** Ohne `access-control-allow-origin` kommt kein
browserbasierter MCP-Client an den Endpunkt. Der liefert ausschliesslich
oeffentliche Daten und kennt keine Sitzung — ein weit gefasstes CORS gibt hier
nichts preis und oeffnet erst den Zugang. `OPTIONS` beantwortet die
Vorabanfrage mit 204.

Worker jetzt Version 1.1.0. Alle drei Punkte gegen den laufenden Endpunkt
nachgeprueft.

## 2026-08-02 — Durchsuchbares PDF: Textebene aus dem Dokument statt aus OCR

Die Aufnahme war bisher reines Pixelbild. Wer den Text brauchte, musste ihn
erkennen lassen — und die eigene Messung zeigte genau dort die einzige
Schwaeche: Druck gewann bei der Textrueckgewinnung, weil er eine echte
Textebene mitbringt.

Jetzt bringt die Aufnahme eine eigene mit, und zwar nicht aus Erkennung,
sondern aus dem Dokument selbst. Jedes Wort wird per Range einzeln vermessen
und unsichtbar (Textrendermodus 3) an seiner Stelle im PDF gesetzt.

**Gemessen an einer echten Seite** (1280 x 4729 px, 1068 Woerter):

| Verfahren | Wort-Recall | Fuenf-Wort-Folgen |
|---|---|---|
| OCR, Tesseract | 92,6 % | 73,9 % |
| Textebene zeilenweise (erster Versuch) | 97,8 % | 80,8 % |
| **Textebene wortgenau** | **100,0 %** | **91,8 %** |

Kein einziges Wort fehlt. Die Extraktion dauert 14 ms.

**Zwei eigene Messfehler auf dem Weg**, beide korrigiert:
Zuerst gegen Latin-1 statt CP1252 geprueft — daher schienen nur 85,4 % der
Zeichen darstellbar; `WinAnsiEncoding` kennt Gedankenstrich, typografische
Anfuehrungszeichen und Auslassungspunkte, tatsaechlich sind es 100 %. Und die
Laufweite wurde gegen eine Pauschale von 0,5 em gestaucht statt gegen die
echten Helvetica-Breiten (Mittel 0,489 em, Spanne 0,222 bis 0,944) — daher
sass der Text zwar auf der richtigen Zeile, aber nicht auf dem Wort.

**Warum das rechtlich sauber bleiben muss.** Ein PDF, dessen unsichtbarer Text
etwas anderes sagt als das sichtbare Bild, ist irrefuehrend — jemand kopiert
Text, der so nie auf dem Schirm stand. Deshalb wird der Text im selben
Seitenzustand gesammelt wie die Bilder: nach dem Ausblenden fixierter Elemente,
vor der Wiederherstellung. Und die Metadaten halten fest, woher er stammt:
`text-layer=extracted from the page's own DOM, not OCR`. Das ist keine
Formalie — OCR verliest sich, eine DOM-Uebernahme kann umgekehrt Text
mitnehmen, den eine Ueberdeckung im Bild verbirgt. Wer die Datei spaeter
pruefen muss, braucht diesen Unterschied.

Nur im Format „eine durchgehende Seite": im mehrseitigen Modus wird die
Aufnahme geschnitten, die Wortkoordinaten beziehen sich aber auf das ganze
Dokument. Eine falsch zugeordnete Textebene waere schlechter als gar keine.

Standard **an** — sie macht das PDF durchsuchbar, ohne das Bild zu veraendern.
Beide Zweige portiert, neun Sprachdateien auf 100 Eintraege.

## 2026-08-02 — Herkunftsangaben im PDF (Erweiterung)

Bisher enthielt das erzeugte PDF ausser den Bilddaten nichts: keinen Titel,
keine Quelle, keinen Zeitpunkt. Wer eine Aufnahme drei Monate spaeter im
Ordner fand, konnte nicht mehr sagen, woher sie stammte.

**Immer geschrieben — PDF-Metadaten:** `/Title` (Seitentitel), `/Subject`
(Quell-URL), `/CreationDate` und `/ModDate` mit Zeitzonenversatz, `/Producer`
mit Version, `/Keywords` mit Adresse, Zeitpunkt und SHA-256 der Bilddaten in
maschinenlesbarer Form. Unsichtbar, aendert die Aufnahme nicht, kostet nichts.
Nicht-ASCII wird als UTF-16BE mit BOM kodiert — geprueft mit Umlauten und
japanischer Schrift im Titel.

**Optional — sichtbare Herkunftszeile** unter der Aufnahme: Adresse,
Aufnahmezeitpunkt mit Zeitzone, SHA-256. Standard **aus**, weil sie das Bild
veraendert; die Seite waechst dann um 30 pt. Ohne die Option bleibt das PDF
bitgleich zu vorher.

**Zur Formulierung.** Die Zeile traegt den Hinweis: *„Self-made screen capture.
Not a qualified electronic document (eIDAS). Time from device clock. Checksum
covers this file's image data only, not the authenticity of the page."* Das ist
bewusst zurueckhaltend und deckt genau die drei Grenzen ab, die sonst
missverstanden werden — es gibt keine Signatur, die Zeit stammt von der
Geraeteuhr, und die Pruefsumme belegt Unveraendertheit der Datei ab Erstellung,
nicht wie die Seite aussah. Die Einstellung sagt dasselbe ausfuehrlicher, in
allen neun Sprachen.

Der Hinweis im PDF steht auf Englisch, auch bei uebersetzter Oberflaeche:
Standard-PDF-Schriften koennen nur WinAnsi darstellen, und eine Fussnote, die
auf Japanisch oder Russisch zu Kaestchen zerfaellt, dokumentiert nichts.

Beide Zweige (Firefox, Chrome MV3) ueber `port.py` synchronisiert, neun
Sprachdateien auf 98 Eintraege, Schrift und Textobjekte im PDF-Writer ergaenzt.
Drei Betriebsarten gegen echte PDFs geprueft und die Fussnote visuell
kontrolliert.

**Nicht erledigt:** Versionsnummer und Veroeffentlichung. Das gehoert in den
Release-Lauf, nicht in diesen Commit.

## 2026-08-02 (Abschluss II) — Android-Messung veroeffentlicht, eigene Behauptung korrigiert

Neuer Beitrag `/measurements/android-capture-extensions/` samt Datensatz.
248 Erweiterungen ueber acht AMO-Suchbegriffe geprueft, **60 deklarieren
Android-Unterstuetzung** — zusammen rund 998.000 taegliche Nutzer, SingleFile
allein 85.724. Der Median liegt bei 221.

**Damit ist die eigene Store-Behauptung widerlegt.** Das AMO-Listing sagt
„One of the few capture add-ons that run on Firefox for Android". Rund ein
Viertel der Werkzeuge, nach denen Leute suchen, deklariert es. Der Beitrag
sagt das ausdruecklich und nennt die eigene Erweiterung mit ihren drei
taeglichen Nutzern am unteren Ende derselben Liste.

Der Text trennt sauber zwischen Deklaration und Funktion: Ein Manifest-Eintrag
erlaubt die Installation, er belegt keine funktionierende Aufnahme. Nichts
davon wurde auf einem Geraet getestet, und das steht so im Text — wer diese
Arbeit macht, kann das Ergebnis ueber den Issue-Tracker beisteuern.

Warum das hier steht und nicht nur im Listing: Die Frage „welche Erweiterung
speichert auf dem Handy eine Seite" wird gesucht, und es gibt dazu keinen
oeffentlichen Datensatz. Chrome fuer Android kann ueberhaupt keine
Erweiterungen installieren — deshalb taucht Chrome in der Messung nicht auf.

Verknuepft in sitemap.xml, llms.txt, feed.xml und der Messungs-Uebersicht.
IndexNow fuer alle 18 URLs angestossen, HTTP 200. Visuell geprueft.

## 2026-08-02 (Abschluss) — Worker live, Level 5 erreicht

Der Worker `provinglab-mcp` laeuft auf der Route `provinglab.dev/*` und
erledigt beides:

- **MCP ueber `POST /mcp`**, JSON-RPC 2.0, zustandslos. Gegen echte Aufrufe
  geprueft: `initialize`, `tools/list` und alle drei Werkzeuge liefern
  Messdaten, Datensaetze und Methoden. Unbekannte Werkzeuge antworten sauber
  als `isError`.
- **Markdown-Aushandlung.** Eine Messungsseite faellt von 24.418 B HTML auf
  9.306 B Markdown, `x-markdown-tokens: 1320`. Browser bekommen unveraendert
  HTML. Cloudflares eigenes „Markdown for Agents" verlangt dafuer Pro — dieser
  Weg kostet nichts.

**Zwei Fehler auf dem Weg, beide gemessen statt vermutet:**

1. Die Datenquelle wurde aus der Request-URL abgeleitet. Auf einer
   workers.dev-Adresse zeigte sie auf den Worker selbst, jede Datenabfrage
   endete im 404. Jetzt fest auf die Publikation gesetzt.
2. Die Subrequests trugen keinen `user-agent`. Cloudflares Integritaetspruefung
   wies sie ab — dieselbe Regel, die auf dieser Zone `Python-urllib` mit
   Fehler 1010 blockiert. Auffaellig war, dass ein Aufruf funktionierte und
   zwei nicht; der Unterschied lag nicht am Pfad, sondern am Header.

**Stand: 11 von 15, Level 5 (Agent-Native)** — heute frueh: 4 von 15, Level 2.

Nach dem Verschieben der Server Card meldete der Pruefer sie zunaechst weiter
als fehlend. Ursache war ein **gecachter 404** (`cf-cache-status: HIT`,
`age: 154`) aus der Zeit vor dem Deployment. Negative Antworten liegen genauso
im Edge-Cache wie positive.

**Offen und ehrlich nicht erreichbar:** `oauthDiscovery`, `authMd` und
`a2aAgentCard` verlangen einen Autorisierungsserver, einen Registrierungsablauf
und einen A2A-Agenten. `dnsAid` wartet auf DNSSEC (`pending`, Registrar ist
Cloudflare, laeuft ohne Zutun) — damit waeren 12 von 15 das Maximum ohne
Falschangaben.

## 2026-08-02 (Nacht) — Antwort-Header gesetzt, Grenze des Erreichbaren erreicht

**Transform Rules** wurden am Token ergaenzt, damit ist gesetzt:

- `Link:` mit fuenf Beziehungen — `api-catalog`, `describedby` (Skills-Index),
  `service-doc` (llms.txt), `alternate` (Feed), `help` (auth.md). Agenten finden
  die Discovery-Dateien jetzt ueber den HTTP-Kopf, ohne die Seite zu parsen.
- `x-content-type-options: nosniff`, `referrer-policy`, `permissions-policy`,
  `cross-origin-opener-policy` — vier Header, die der Seite komplett fehlten und
  die in keinem Agent-Bericht vorkommen. GitHub Pages kann sie nicht liefern.
- `content-type: application/linkset+json` fuer `/.well-known/api-catalog`;
  ohne Dateiendung lieferte GitHub Pages `octet-stream`.

Stand: **9 von 15** Pruefpunkten (heute frueh: 4). Punktwert 29 → deutlich hoeher.

**Messfehler bei der Kontrolle:** `curl -sI` (HEAD) zeigte die neuen Header nicht
— es fehlten dort auch `cf-ray` und `cf-cache-status`. Mit GET waren alle da.
Antwort-Header nie per HEAD verifizieren.

**Wo Schluss ist — und warum.** Drei der verbleibenden sechs Punkte sind ohne
Falschangabe nicht erreichbar:

- `oauthDiscovery` verlangt Issuer, Authorization- und Token-Endpunkt.
- `oauthProtectedResource` ist zwar gruen, aber der `authMd`-Check verlangt
  zusaetzlich ein **nicht leeres** `authorization_servers`-Array. Gemessener
  Prueferbefund: „Missing authorization_servers array" — obwohl das Feld als
  leere Liste vorhanden ist, was RFC 9728 ausdruecklich erlaubt.
- `authMd` verlangt einen „complete standalone registration flow".

Alle drei setzen eine geschuetzte API voraus. Sie hier zu erfinden hiesse,
Agenten auf Endpunkte zu schicken, die nicht existieren. Der Score bliebe
gruen, die Seite wuerde luegen.

**Ohne Falschangabe noch erreichbar:** `dnsAid` (sobald DNSSEC von `pending` auf
aktiv wechselt — laeuft automatisch, Registrar ist Cloudflare) und
`mcpServerCard` (sobald ein echter MCP-Server existiert). Damit waeren 11 von 15
das ehrliche Maximum. `markdownNegotiation` braucht einen Pro-Plan.

## 2026-08-02 (spaeter Abend) — Protected Resource Metadata, AMO-Sichtbarkeit gemessen

**Agent-Discovery:** `/.well-known/oauth-protected-resource` nach RFC 9728
ergaenzt. Die Spezifikation verlangt nur `resource`; `authorization_servers`
ist optional, und eine leere Liste sagt korrekt aus, dass kein
Autorisierungsserver Tokens ausstellt. Damit steht nichts Falsches in der
Datei. `/.well-known/oauth-authorization-server` bleibt bewusst aus — sie
muesste Issuer, Authorization- und Token-Endpunkt nennen, die es nicht gibt.
Score dadurch 8/15 (Ausgangslage am Morgen: 4/15, Punktwert 29 → 57).

**Zwei Messungen zur Auffindbarkeit im Firefox-Store:**

1. Rang in der AMO-Suche, gemessen bis Platz 100: `full page pdf snap` 1,
   `pdf snap` 2, `full page pdf` 6, `save webpage as pdf` 11,
   `save page as pdf` 34, `webpage to pdf` 37 — und
   **`full page screenshot` gar nicht unter den ersten 100 von 361 Treffern.**
   Ursache: Das Wort *screenshot* kommt weder im Titel noch in der
   Zusammenfassung vor, nur in der Langbeschreibung. AMO gewichtet Titel und
   Zusammenfassung am staerksten.

2. 121 Erweiterungen aus sechs Capture-/PDF-Suchbegriffen geprueft:
   **33 davon deklarieren Android-Kompatibilitaet**, darunter PDF Mage (16.526
   Nutzer), Print to PDF (13.328), Save Screenshot (10.802), Save PDF (5.573),
   PageSaver (2.200) und FullPage Capture (1.556). Die AMO-Zusammenfassung
   behauptet derzeit *„One of the few capture add-ons that run on Firefox for
   Android"*. Deklaration ist nicht Funktion — aber ohne eigene Messung auf dem
   Geraet ist die Aussage in dieser Form nicht belegt und passt nicht zu einer
   Seite, die jede Behauptung mit einer Methode hinterlegt.

**Ebenfalls gemessen:** Die AMO-Homepage-Angabe zeigt auf
`bubu89.github.io/full-page-pdf-snap/` statt auf provinglab.dev. Der
AMO-JWT im Vault gehoert zu einem anderen Konto und
bekommt beim Schreiben HTTP 403 — die Korrektur muss im Developer Hub
erfolgen.

## 2026-08-02 (Abend) — Agent-Discovery umgesetzt

Sechs der elf Punkte aus dem isitagentready-Bericht sind live, mit echtem
Inhalt statt Platzhaltern.

**`/.well-known/agent-skills/index.json`** — die drei Methoden, die diese Seite
ohnehin veroeffentlicht, jetzt als abrufbare Skills: Berechtigungen einer
Erweiterung lesen, OCR-Recall mit Kontrolllauf messen, Druck gegen Bildschirm-
aufnahme abwaegen. Die sha256-Summen werden aus den Dateien berechnet, nicht
gepflegt — der Index kann nicht abdriften. Live gegengeprueft: alle drei stimmen.

**`/.well-known/api-catalog`** (RFC 9727) — Linkset auf die drei Messdatensaetze,
jeder mit `describedby` auf die Seite, die die Methode dokumentiert.

**`/auth.md`** — die Auskunft, dass nichts geschuetzt ist, plus eine Tabelle
aller ohne Zugangsdaten erreichbaren Ressourcen.

**`agent-tools.js`** — WebMCP mit drei Werkzeugen: Messungen auflisten,
Datensatz als JSON holen, Methode holen. Faellt still zurueck, wo
`navigator.modelContext` fehlt, also derzeit ueberall ausser im Chrome-Trial.

**DNS-AID** — `_index._agents.provinglab.dev` und `_a2a._agents.provinglab.dev`
als HTTPS-Records mit `alpn`, `port` und `mandatory=alpn,port`, wie der Pruefer
sie erwartet. Cloudflare lehnt den `endpoint`-SvcParam ab (nur registrierte
Schluessel erlaubt); der Draft verlangt ihn nicht. Beide loesen oeffentlich auf.

**DNSSEC** aktiviert, Algorithmus 13, Key-Tag 2371. Status noch `pending` —
Registrar ist Cloudflare selbst, die DS-Uebernahme laeuft automatisch.

**`.nojekyll` war die Voraussetzung fuer all das.** GitHub Pages baut mit Jekyll,
und Jekyll ueberspringt Verzeichnisse mit fuehrendem Punkt und wandelt .md in
HTML um — `/.well-known/` waere nie ausgeliefert und `/auth.md` als HTML
gelandet. Die Seite nutzt weder Layouts noch Front Matter noch Liquid, also
geht nichts verloren. Gemessen danach: `/auth.md` kommt als `text/markdown`.

**Bekannte Einschraenkung:** `/.well-known/api-catalog` wird als
`application/octet-stream` ausgeliefert statt `application/linkset+json`.
GitHub Pages leitet den Typ aus der Dateiendung ab, und der von RFC 9727
vorgeschriebene Pfad hat keine. Nur ueber eine Response-Header-Transform-Regel
zu beheben — dasselbe fehlende Recht wie bei den Link-Headern.

**Weiterhin offen:** Link-Header (Transform Rules noetig), Markdown-Aushandlung
(Pro-Plan noetig). **Bewusst nicht angelegt:** OAuth- und OIDC-Metadaten sowie
MCP Server Card — es gibt keine geschuetzten Endpunkte und keinen MCP-Server.

## 2026-08-02 (spaeter) — Agent-Readiness-Bericht bewertet, ein Punkt umgesetzt

Ein Prueflauf von isitagentready.com meldete elf offene Punkte. Bewertet, nicht
abgehakt — die Liste ist generisch, und der groessere Teil verlangt Metadaten
fuer Infrastruktur, die es hier nicht gibt.

**Umgesetzt:** Content Signals in robots.txt.
`search=yes, ai-input=yes, ai-train=no`. Indexierung und Abruf zur Antwortzeit
sind erwuenscht — beide schicken Leser hierher, und eine zitierte Messung mit
Link ist der Zweck dieser Seite. Training ist abgelehnt: es verbraucht die
Arbeit, ohne je auf sie zurueckzuverweisen.

**Nicht umgesetzt, weil es Fassade waere:** API-Katalog (RFC 9727) ohne API,
OAuth- und OIDC-Discovery ohne geschuetzte Endpunkte, auth.md ohne Registrierung,
MCP Server Card ohne MCP-Server, Agent-Skills-Index ohne Skills, DNS-AID ohne
Agent-Endpunkt, WebMCP ohne Aktionen auf einer reinen Leseseite. Ein Agent, der
`/.well-known/api-catalog` findet und darin nichts Nutzbares vorfindet, hat Zeit
verloren — leere Metadaten sind schlechter als keine.

**Blockiert durch Rechte:** Link-Header (RFC 8288) brauchen Response-Header-
Transform-Regeln. Gemessen: `http_response_headers_transform` antwortet mit
HTTP 403, der Token hat nur Cache Rules. Dieselbe Regel wuerde auch die heute
komplett fehlenden `x-content-type-options`, `referrer-policy` und
`permissions-policy` setzen, die GitHub Pages nicht liefern kann.

**Blockiert durch Plan:** Markdown for Agents setzt Pro oder Business voraus,
die Zone laeuft auf Free. Das vorhandene llms.txt deckt den Zweck weitgehend ab
— es enthaelt bereits eine Zusammenfassung jedes Beitrags.

**Nebenwirkung der Cache-Regel bemerkt:** robots.txt zeigte nach dem Deployment
zehn Minuten lang die alte Fassung (`cf-cache-status: HIT`, `age: 588`). Das ist
die Origin-TTL von 600 s und damit erwartbar. Ein gezielter Purge ist mit dem
Token nicht moeglich (`Cache Purge` fehlt); bei dringenden Aenderungen hilft ein
Abruf mit Zufallsparameter zur Kontrolle, oder schlicht abwarten.

## 2026-08-02 (Nachmittag) — Feed, Edge-Cache, Suchmaschinen-Anstoss

**Atom-Feed.** Die Seite hatte keinen. Wer Feedly, NetNewsWire, Miniflux oder
Thunderbird benutzt, konnte ihr nicht folgen; Aggregatoren, die nur Feeds
annehmen, konnten sie nicht aufgreifen. `build-feed.py` liest die Beitraege
selbst — Titel aus `<title>`, Zusammenfassung aus der meta-description, Daten
aus dem JSON-LD, das ohnehin auf jeder Seite steht. Damit kann der Feed nicht
veralten, solange die Seiten stimmen. `<link rel="alternate">` in 16 Seiten
ergaenzt, sonst findet ihn kein Leser.

**Edge-Cache.** Cache-Regel ueber die Cloudflare-API gesetzt: HTML wird
gecacht (Edge-TTL nach Origin-Vorgabe, also 600 s), `serve_stale` liefert bei
Origin-Ausfall die letzte Kopie weiter. Vorher stand auf jeder HTML-Antwort
`cf-cache-status: DYNAMIC` — jeder Abruf ging bis GitHub Pages durch, ein
Ausfall dort schlug sofort auf Besucher durch. Nach der Regel: `HIT`.
Bewusst `respect_origin` statt fester Stunde, damit Aenderungen nicht
stundenlang unsichtbar bleiben.

**Brand-Logo** mit `width`/`height` versehen — das einzige Bild der Seite ohne
Groessenangabe und damit das einzige, das beim Laden das Layout verschieben
konnte.

**Nicht geaendert:** Die leeren `alt=""` am Logo bleiben. Das Logo steht im
selben Link direkt neben dem Text „Proving Lab" — ein gefuellter alt wuerde
Screenreadern den Namen doppelt vorlesen. Ein erster Pruefdurchlauf hatte das
faelschlich als Mangel gemeldet.

**IndexNow** fuer alle 14 URLs angestossen, HTTP 200. Erreicht Bing, Yandex,
Seznam und Naver; Google nimmt nicht daran teil.

**Offen:** `Zone Settings:Edit` fehlt dem Token weiterhin. Damit ungesetzt:
Always Use HTTPS, HSTS, Always Online, Early Hints, 0-RTT. `cf-provinglab-tune`
setzt sie, sobald das Recht da ist.

## 2026-08-02 — Erreichbarkeit provinglab.dev gemessen und nachgezogen

**Warum:** Nach der Absicherung der Mail-Ebene am 01.08. sollte geprueft werden,
wie gut die Domain tatsaechlich erreichbar ist — nicht nur ob sie antwortet.

**Gemessen:** apex und www liefern HTTP 200 bei ~0,26 s TTFB, HTTP/2 und HTTP/3,
Brotli aktiv, IPv6 vorhanden, HTTPS-RR mit ECH, zwei Nameserver, robots.txt und
sitemap.xml korrekt, alle 13 Sitemap-URLs erreichbar.

**Zwei echte Luecken gefunden:**

1. `/favicon.ico` und `/apple-touch-icon.png` antworteten mit 404. Beide Pfade
   werden von Browsern, Googles Favicon-Crawler und iOS per Konvention abgefragt,
   unabhaengig vom `<link rel="icon">` im HTML. In den Suchergebnissen blieb der
   Favicon-Platz dadurch leer. Erzeugt aus `icon-128.png`: ICO mit 16/32/48/64/128 px,
   apple-touch-icon auf Weiss geflacht, weil iOS Alpha als Schwarz rendert.
   Bewusst ohne HTML-Aenderung — die Konvention greift ueber den Pfad.

2. HTML liegt am Cloudflare-Edge als `cf-cache-status: DYNAMIC`, jeder Abruf geht
   bis GitHub Pages durch. Ein Origin-Ausfall schlaegt sofort auf Besucher durch.
   Die Cache-Regel dagegen braucht Rechte, die der API-Token nicht hat (HTTP 403).

**Weiter geaendert:** GitHub Pages `https_enforced` von False auf True.
Null-MX (`MX 0 "."`, RFC 7505) ergaenzt — vervollstaendigt SPF `-all` und DMARC
`reject`, damit Zustellversuche schon vor dem SMTP-Dialog scheitern.

**Einordnung .dev:** Die gesamte TLD steht in der HSTS-Preload-Liste. Browser
sprechen mit dieser Domain ohnehin nie unverschluesselt — der fehlende
HTTP->HTTPS-Redirect trifft nur Nicht-Browser-Clients und ist kein akuter Mangel.

**Offen:** Der Zone-Token hat nur `DNS:Edit`. Fuer Cache-Regel, Always Online,
Early Hints, 0-RTT und HSTS fehlen `Zone Settings:Edit` und `Cache Rules:Edit`.
Werkzeug dafuer liegt bereit: `~/.local/bin/cf-provinglab-tune` (idempotent,
`--dry-run` zeigt den Unterschied). Anleitung im Vault-Eintrag.

<!-- change-stream:auto-block:2026-08-01:START -->
### 2026-08-01 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 102 Events, generiert 2026-08-02T10:08_

**Aktivitaet:** 23 Datei(en), 102 Tool-Calls (84 Edit, 17 Write, 1 Bash), 1 Session(s).

**Beruehrte Dateien:**
- `background.js` (25x)
- `docs/tools/full-page-pdf-snap/index.html` (14x)
- `result-visual-check.py` (9x)
- `docs/index.html` (7x)
- `result.js` (7x)
- `chrome-mv3/port.py` (5x)
- `README.md` (5x)
- `result.html` (5x)
- `sync-site.py` (4x)
- `docs/pdf-extension-permissions/index.html` (3x)
- `pack-firefox.py` (3x)
- `docs/about/index.html` (2x)
- `site-visual-check.py` (2x)
- `CHANGELOG.md` (1x)
- `docs/webpage-to-pdf-for-ocr/index.html` (1x)
- `docs/extension-permissions-risk/index.html` (1x)
- `docs/notes/building-with-ai-what-went-wrong/index.html` (1x)
- `ping-suchmaschinen.py` (1x)
- `docs/measurements/print-to-pdf-vs-screenshot/index.html` (1x)
- `docs/llms.txt` (1x)

**Bemerkenswerte Commands:**
- `cd <lokaler Pfad> && git add -A docs && git commit -q -F - <<'EOF'
Add /tools/, /data/ and a`

<!-- change-stream:auto-block:2026-08-01:END -->


<!-- change-stream:auto-block:2026-07-31:START -->
### 2026-07-31 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 16 Events, generiert 2026-08-02T10:08_

**Aktivitaet:** 7 Datei(en), 16 Tool-Calls (13 Edit, 2 Write, 1 Bash), 2 Session(s).

**Beruehrte Dateien:**
- `CHANGELOG.md` (5x)
- `manifest.json` (3x)
- `chrome-mv3/port.py` (2x)
- `chrome-mv3/compat.js` (2x)
- `make-store-screenshots.py` (1x)
- `popup.html` (1x)
- `PRIVACY.md` (1x)

**Bemerkenswerte Commands:**
- `cd <lokaler Pfad> && git checkout -b mv3-firefox 2>&1 | tail -2 && git status --short | head`

<!-- change-stream:auto-block:2026-07-31:END -->
## 2.16.0 — Android: eine Meldung statt einer Reihe

Auf Android meldete sich die Erweiterung während der Aufnahme alle zwei
Segmente mit dem Fortschritt („Erfasse Seite … 61 %"), dazu eine beim Start.
Im Benachrichtigungsbereich stapelte sich das, obwohl niemand währenddessen
etwas tun kann. Jetzt kommt genau eine Meldung, und zwar wenn das PDF fertig
ist: „Fertig — n Seiten gespeichert. Tippen zum Anzeigen."

Das Antippen zeigt das PDF im Firefox-Viewer, wo die Download-Option direkt
erreichbar ist. Vorher lief es über `downloads.open()`, was das PDF an eine
fremde App übergab — und laut Kommentar im Code auf manchen Geräten still
hängen blieb. Der Tab-Weg existierte bereits als Notfall-Zweig für den Fall,
dass der Download scheitert; er ist jetzt der reguläre.

Ebenfalls weg: das automatische Öffnen direkt nach dem Speichern. Die Datei
liegt im Download-Ordner, angezeigt wird sie erst auf Wunsch.

Damit das Antippen auch Minuten später noch funktioniert, bleibt die Blob-URL
des PDF auf Android bestehen, statt nach 60 Sekunden freigegeben zu werden.
Freigegeben wird sie beim Start der nächsten Aufnahme — auch dann, wenn diese
fehlschlägt, damit ein Tippen auf eine Fehlermeldung nicht das alte PDF zeigt.
Ist der Hintergrundprozess zwischenzeitlich beendet worden und die URL damit
verloren, greift `downloads.open()` als Rückfallebene.

Am Desktop ändert sich nichts: Die Fortschrittsmeldungen liefen dort ohnehin
nie, das Rückmeldung gab das Popup.

## 2.15.0 — Manifest V3 (Firefox)

Der Firefox-Zweig lief noch auf Manifest V2, während der Chrome-Zweig seit
2.2.0 MV3 nutzt. MV2 ist die auslaufende Generation; eine Erweiterung, die
sich für das Recommended-Programm bewerben soll, sollte nicht darauf stehen.

Firefox setzt MV3 anders um als Chrome: Es bleibt bei einer Event Page statt
eines Service Workers. Damit entfällt der gesamte Umbau, den der Chrome-Port
gebraucht hat (OffscreenCanvas, createImageBitmap, data:-URLs) — das DOM ist
in der Hintergrundseite weiterhin da. Übrig bleiben vier Umbenennungen:

- `browser_action` → `action`, im Manifest und an 10 Stellen in `background.js`
- `browser.tabs.executeScript` → `browser.scripting.executeScript`, dazu die
  neue Berechtigung `scripting` (erzeugt keinen zusätzlichen Install-Prompt)
- Menü-Kontext `"browser_action"` → `"action"`
- `background.persistent` entfällt, MV3 kennt den Schlüssel nicht

Der Chrome-Zweig wird dadurch kleiner, nicht größer: Weil die Firefox-Quelle
jetzt dieselbe `scripting`-API mit derselben Signatur aufruft, entfallen der
zugehörige Patch in `port.py`, der `browserAction`-Alias und die Hilfsfunktion
`injectContentScript` in `compat.js`.

Geprüft: `web-ext lint` meldet 0 Fehler und 0 Notices. Die zwei verbleibenden
Warnungen betreffen `data_collection_permissions` (erst ab Firefox 140 bzw.
Android 142 unterstützt, `strict_min_version` steht auf 109/127) und bestanden
schon vor diesem Port — ältere Firefox-Versionen ignorieren den Schlüssel.
Offen: Funktionstest einer langen Seite in echtem Firefox, insbesondere ob die
Event Page über einen kompletten Capture hinweg am Leben bleibt.

<!-- change-stream:auto-block:2026-07-29:START -->
### 2026-07-29 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 7 Events, generiert 2026-07-30T09:00_

**Aktivitaet:** 3 Datei(en), 7 Tool-Calls (6 Edit, 1 Bash), 1 Session(s).

**Beruehrte Dateien:**
- `CHANGELOG.md` (3x)
- `manifest.json` (2x)
- `pack-firefox.py` (1x)

**Bemerkenswerte Commands:**
- `cd ~/repos/full-page-pdf-snap-public && git add -A && git status --short && echo "=== diff stat"; git diff --cached --st`

<!-- change-stream:auto-block:2026-07-29:END -->
## 2.14.0 — 2026-07-31 (beide)

**Was:** Popup und Einstellungen richten sich jetzt nach dem Farbschema des
Browsers. Heller Browser → helle Oberfläche, dunkler Browser → dunkle.

**Warum:** Die beiden Oberflächen waren fest verdrahtet — und zwar
gegensätzlich. Das Popup war immer dunkel (`#1f2937`), die Einstellungsseite
immer hell. Ein Nutzer mit hellem Browser bekam also ein dunkles Popup, das im
Fenster wie ein Fremdkörper stand, und beim Klick auf „Settings" schlug ihm eine
weiße Seite entgegen. Aufgefallen ist es beim Vergleich der neuen
Store-Screenshots mit der tatsächlichen Oberfläche: Das Bild zeigte ein helles
Popup, das es so gar nicht gab — Store-Bilder müssen aber die echte Oberfläche
zeigen.

**Wie:**
- Farben laufen über CSS-Variablen. Hell ist der Ausgangswert, ein Block
  `@media (prefers-color-scheme: dark)` überschreibt ihn.
- `color-scheme: light dark` auf `:root` der Einstellungsseite. Ohne das bleiben
  die browsereigenen Bedienelemente — Auswahlfelder, Bildlaufleisten — hell und
  stechen im dunklen Fenster heraus.
- Eingabefelder und Auswahlfelder bekommen Hintergrund und Textfarbe
  ausdrücklich zugewiesen. Ohne das behalten sie ihre hellen Vorgabewerte, und
  weiße Felder auf dunklem Grund sind der übliche Ausrutscher an dieser Stelle.
- Auch die zehn Stellen mit fest im HTML stehenden Farben wurden umgestellt —
  eine davon war die Diagnose-Box, die sonst weiß geblieben wäre.

**Verifikation:** Automatisch in beiden Modi geprüft, gemessen an den
**tatsächlich gerenderten** Farben, nicht am CSS. Der Test prüft sich zuerst am
Referenzfall: Unterscheiden sich heller und dunkler Modus überhaupt? Täten sie
es nicht, wäre jede weitere Aussage wertlos. Danach Helligkeit von Grund und
Schrift sowie der Abstand zwischen beiden — auch für den grauen Nebentext, der
sonst gern im Grund verschwindet. Ergebnis hell `rgb(255,255,255)`, dunkel
`rgb(31,41,55)`, beide Seiten gleich. Zusätzlich beide Ansichten in Augenschein
genommen.

**Ergebnis:** Die Erweiterung fügt sich in beide Browser-Themen ein, Popup und
Einstellungen sind endlich einheitlich — und das helle Store-Bild zeigt jetzt
eine Oberfläche, die es wirklich gibt.

## 2.13.0 — 2026-07-31 (beide)

**Was:** Die Erweiterung fordert keinen Zugriff auf alle Websites mehr. Aus dem
Chrome-Manifest sind `host_permissions: <all_urls>` und das `tabs`-Recht
entfallen, aus dem Firefox-Manifest `<all_urls>` und `tabs`. Übrig bleibt
`activeTab` — Zugriff auf genau den einen Tab, und nur nachdem der Nutzer die
Erweiterung selbst ausgelöst hat.

**Warum:** Chrome stufte die Erweiterung im erweiterten Safe Browsing als „nicht
vertrauenswürdig" ein. Diese Einstufung hängt an Entwickler-Reputation und
Store-Alter und lässt sich durch keine Code-Änderung abschalten — sie verfällt
von selbst. Die Prüfung des Manifests förderte aber einen echten Missstand
zutage: Die Erweiterung verlangte dauerhaften Lese- und Schreibzugriff auf
**alle** Websites, obwohl sie ihn nie brauchte. Bei der Installation stand
deshalb „Alle Ihre Daten auf allen Websites lesen und ändern" — direkt neben
einer Vertrauenswarnung die wirksamste Abschreckung, die eine Store-Seite
bieten kann. Für eine Erweiterung, die mit „keine Datensammlung" wirbt, war das
zudem ein Widerspruch zwischen Anspruch und Manifest.

**Wie:**
- Alle drei Einstiegspunkte sind Nutzergesten: Klick auf das Symbol (mit oder
  ohne Popup), Tastenkürzel über die `commands`-API und das Kontextmenü. Jede
  dieser Gesten gewährt `activeTab` — dokumentiert für Chrome wie für Firefox.
  Genau die drei APIs, die Rechte brauchen, sind davon abgedeckt:
  `tabs.captureVisibleTab`, `scripting.executeScript` und der Zugriff auf
  `tab.url`/`tab.title` für Blacklist-Prüfung und Dateinamen.
- `tabs.sendMessage`, `tabs.create`, `tabs.getZoom`/`setZoom` und die
  `downloads`-API brauchen ohnehin keine Host-Rechte — das `tabs`-Recht war
  allein für `url`/`title` gesetzt, die `activeTab` mitliefert.
- Version über `bump-version.py --set` gesetzt, nachdem die AMO-Abfrage 2.12.1
  als bereits veröffentlicht meldete. Chrome-Zweig über `port.py` nachgezogen,
  alle 14 Ersetzungen mit erwarteter Trefferzahl.

**Verifikation:** In echtem Chrome 150 geladen (über CDP `Extensions.loadUnpacked`
— `--load-extension` wird von aktuellen Chrome-Versionen ignoriert). Der Service
Worker startet, die `importScripts`-Kette ist vollständig (`PageShotPdf`,
`injectContentScript`, `createCanvas` alle definiert), `isCapturable` urteilt
unverändert korrekt inklusive PDF-Direktmodus. Der Test prüft sich selbst am
Referenzfall: **ohne** Geste liefert `tabs.query` keine `url`, und
`captureVisibleTab` wie `executeScript` scheitern ausdrücklich am fehlenden
Recht. Damit ist belegt, dass die Reduktion real wirkt und der Test nicht ins
Leere misst.

**Offen:** Der End-to-End-Klick mit echter Geste ist automatisiert nicht
erreichbar — das Symbol einer Erweiterung lässt sich über CDP nicht anklicken.
Vor dem Hochladen einmal von Hand prüfen: entpackte Fassung laden, eine
beliebige Seite aufnehmen. Schlägt es fehl, wäre die Ursache eine fehlende
`url` in `runOnActiveTab`; der Tab ließe sich dann aus den Event-Parametern von
`onClicked`/`onCommand` durchreichen.

**Ergebnis:** Der Installationsdialog nennt keinen Zugriff auf alle Websites
mehr. Das Manifest deckt sich mit dem Versprechen der Store-Beschreibung, und
die Erweiterung fällt bei künftigen Store-Prüfungen nicht mehr in die Kategorie
mit weitreichenden Rechten.

### Store-Bilder neu — richtiges Kürzel, hell, lesbar

**Was:** Alle Store-Screenshots neu gebaut, erzeugt von
`make-store-screenshots.py`. Dazu ein viertes Bild zum Thema kostenlos und
datensparsam.

**Warum:** In den alten Bildern stand **`Alt+Shift+P`** — ein Kürzel, das es seit
dem Wechsel auf `Alt+Shift+Y` nicht mehr gibt. Es hat den Umstieg überlebt, weil
die Bilder von Hand gepflegt wurden und das Kürzel an mehreren Stellen steht.
Nutzer haben also monatelang eine Tastenkombination gesehen, die nichts tut.
Dazu kam: dunkelblauer Hintergrund, rund 40 % ungenutzte Fläche und ein
Einstellungsfenster, dessen Hilfetexte bei etwa 9 px im Store-Thumbnail
unlesbar waren.

**Wie:**
- Das Kürzel steht jetzt an **einer** Stelle im Skript (`KUERZEL`) und wird in
  alle Bilder eingesetzt. Der Fehler von Hand ist damit nicht wiederholbar.
- Heller Verlauf statt Dunkelblau, Überschriften 52 px, Fließtext 25 px,
  Bedienelemente im Mockup 19–27 px statt der Miniatur-Screenshots.
- Zeilenumbrüche in den Überschriften fest gesetzt — sonst rutschen einzelne
  Wörter je nach Schriftbreite in die nächste Zeile.
- Statt eines abfotografierten Einstellungsfensters eine nachgebaute Karte mit
  den drei Optionen, die den Unterschied ausmachen. Ein echter Screenshot ist
  bei dieser Bildgröße nicht lesbar.
- Viertes Bild: kostenlos, keine Werbung, kein Konto, kein Upload — samt dem
  Punkt, dass die Erweiterung ab 2.13.0 keinen Zugriff auf alle Websites mehr
  verlangt.

**Ergebnis:** `screenshots/01_capture_en.png` bis `04_free_en.png`, je
1280 × 800. Jedes Bild einzeln sichtgeprüft.

Die beiden Promo-Kacheln (440 × 280 und 1400 × 560) sind aus demselben Skript
nachgezogen — sie waren noch dunkelblau und hätten neben den hellen Screenshots
wie eine fremde Erweiterung gewirkt. Sie tragen bewusst nur Logo, Namen und
Kernnutzen: die kleine Kachel wird im Store so stark verkleinert, dass
Fließtext darin nicht mehr lesbar ist. Alle sechs Bilder sind 24-Bit-RGB ohne
Alphakanal, wie der Store es verlangt.

## 2.12.1 — 2026-07-29 (beide)

**Was:** Firefox zeigt jetzt dasselbe grün-gelbe Logo wie Chrome. Das blaue
SVG-Icon ist ersatzlos entfernt. Der Chrome-Port ist auf dieselbe Version
nachgezogen — dort war am Logo nichts zu korrigieren.

**Warum:** Die Erweiterung hatte zwei verschiedene Logos, ohne dass es jemandem
auffiel. In `icons/` lagen nebeneinander eine PNG-Familie (grün-gelber Verlauf,
weißes Dokument, „PDF"-Label) und ein SVG mit einem völlig anderen Motiv
(blauer Verlauf, Seite mit Textzeilen, grünes Schild, Schriftzug „PDF SNAP").
Das Firefox-Manifest verwies ausschließlich auf das SVG, der Chrome-Port
ersetzt es beim Portieren durch die PNGs, weil Chrome kein SVG rendert. Ergebnis:
im Chrome-Dashboard das grün-gelbe Logo, in Firefox ein blaues. Die PNGs lagen
zwar im Firefox-Paket, wurden aber von keiner Manifest-Zeile referenziert.

**Wie:**
- `icons` und `browser_action.default_icon` verweisen auf `icon-16/48/128.png`,
  identisch zum Chrome-Manifest.
- `icons/icon.svg` gelöscht und aus der Dateiliste von `pack-firefox.py`
  genommen. Zwei Bildquellen für ein Logo waren genau die Ursache — eine davon
  im Repo zu belassen, hätte den Fehler nur vertagt.
- Version über `bump-version.py --patch` gesetzt. Die AMO-Abfrage meldete 2.12.0
  als bereits veröffentlicht, daher 2.12.1 statt einer erneuten 2.12.0.
- Chrome-Seite über `port.py` + `pack.py` auf 2.12.1 nachgezogen. Am Icon war
  dort nichts zu tun: Ein Hash-Vergleich der PNGs im Repo, im eingereichten
  2.2.0-Paket und im gebauten Paket ergab durchweg Byte-Gleichheit mit den
  Firefox-PNGs, und kein Chrome-Paket enthielt je ein SVG. Der Port ersetzt
  das SVG seit jeher, weil Chrome es nicht rendern kann — genau deshalb war
  Chrome von dem Fehler nie betroffen.

**Ergebnis:** Toolbar-Symbol, Add-on-Verwaltung und AMO-Listing zeigen in beiden
Browsern dasselbe Logo. Das Paket enthält kein SVG mehr. Nebeneffekt: der
Schriftzug „PDF SNAP" war bei 16 px ohnehin nur ein grauer Fleck — die PNGs sind
für die kleinen Größen sauber gerastert.

<!-- change-stream:auto-block:2026-07-27:START -->
### 2026-07-27 — Auto-Aggregat (change-stream)

_Quelle: change-stream, 51 Events, generiert 2026-07-29T09:56_

**Aktivitaet:** 18 Datei(en), 51 Tool-Calls (37 Edit, 13 Write, 1 Bash), 1 Session(s).

**Beruehrte Dateien:**
- `background.js` (12x)
- `chrome-mv3/port.py` (10x)
- `content.js` (6x)
- `docs/index.html` (2x)
- `chrome-mv3/compat.js` (2x)
- `chrome-mv3/README.md` (2x)
- `chrome-mv3/pack.py` (2x)
- `options.html` (2x)
- `options.js` (2x)
- `CHANGELOG.md` (2x)
- `README.md` (1x)
- `SUPPORT.md` (1x)
- `docs/privacy.html` (1x)
- `chrome-mv3/tests/README.md` (1x)
- `pack-firefox.py` (1x)
- `bump-version.py` (1x)
- `release.py` (1x)
- `popup.js` (1x)

**Bemerkenswerte Commands:**
- `cd . && git add -A && git commit -q -m "Default shortcut moves to Alt+Shift+Y

`

<!-- change-stream:auto-block:2026-07-27:END -->


## 2.12.0 — 2026-07-27 (beide)

**Was:** Neues Standardkürzel `Alt+Shift+Y`, ein zweites `Ctrl+Shift+Y` für
Chrome, und jede Anzeige einer Tastenkombination stammt jetzt aus dem, was der
Browser tatsächlich vergeben hat.

**Warum:** Zwei Fehler in Folge, beide mit derselben Ursache. Der Hinweiskasten
auf der Optionsseite nannte `Ctrl+Shift+Y`, obwohl der Standard längst ein
anderer war — die Kombination stand fest im HTML, während das Feld darüber
schon den echten Wert las. Und `Alt+Shift+P` erwies sich in Firefox als
untauglich: `Alt+Shift` ist dort zugleich der Modifikator für
`accesskey`-Attribute, und der Profil-Dialog hat einen Knopf mit Accesskey `P`.
Die Aufnahme startete, nebenbei ging ein Profil-Fenster auf.

**Wie:**
- Standard ist `Alt+Shift+Y`. `Y` ist als Accesskey deutlich seltener als `P`,
  und der Buchstabe bleibt derselbe wie beim früheren `Ctrl+Shift+Y` — wer es
  gewohnt war, behält die Fingerbewegung.
- Chrome erhält zusätzlich `Ctrl+Shift+Y`. Diese Reihe ist dort im Gegensatz zu
  Firefox weitgehend frei; in Firefox sind A, B, C, D, E, G, H, I, J, K, M, N,
  O, P, Q, R, T, V, W, Y und Z belegt.
- Der Befehlsempfänger reagiert auf jeden Namen mit dem Präfix
  `capture-full-page`, beide Kürzel lösen dasselbe aus.
- Optionsseite, Hinweiskasten, Popup und Toolbar-Tooltip lesen alle
  `commands.getAll()`. Auch die Übersetzungen nennen keine Kombination mehr,
  der Tooltip setzt sie zur Laufzeit ein.
- Findet das Popup kein Kürzel, zeigt es `—` statt zu raten. Eine genannte,
  aber nicht vergebene Kombination ist schlimmer als keine Angabe.
- Eine deutsche Restzeile in der Android-Hilfe übersetzt.

**Ergebnis:** Die Optionsseite zeigt in Chrome `Alt+Shift+Y / Ctrl+Shift+Y`, in
Firefox `Alt+Shift+Y` — und zwar genau das, was auch auslöst. Beansprucht ein
Browser eine Kombination für sich, erscheint sie schlicht nicht, statt ein
Versprechen zu geben, das die Taste nicht hält.

## 2.3.0 — 2026-07-27 (Firefox)

**Was:** Die Verbesserungen an der Erfassung von App-Layouts, die beim
Chrome-Port entstanden sind, gelten ab dieser Version auch für Firefox.

**Warum:** Beide Fassungen teilen sich `content.js` und den Stitching-Block in
`background.js`. Ohne diese Version wäre die Firefox-Fassung schlechter als die
Chrome-Fassung, obwohl derselbe Code dahinter steht.

**Wie:**
- Zuschnitt auf den Scroll-Container: Menü und Seitenleiste erscheinen einmal
  oben statt in jedem Abschnitt, die frei werdende Fläche bekommt die aus dem
  Screenshot abgetastete Hintergrundfarbe.
- Scrollbare Nebenbereiche werden eigenständig durchgescrollt; die Seitenhöhe
  richtet sich nach dem längsten Bereich.
- Container-Auswahl nach Breite statt nach Scroll-Überhang.
- Neue Einstellung `appLayout` (Standard `context`) mit drei Möglichkeiten.
- `captureScale` von 1.5 auf 1.0 — das PDF zeigt die Seite wie am Bildschirm.

**Resultat:** Firefox- und Chrome-Paket sind funktional gleichwertig. Gegenprobe
an den fertigen Paketen: `content.js` ist bytegleich (SHA `ee2d09e79158`), der
Stitching-Block unterscheidet sich in genau einer Zeile — dem Chrome-Ersatz für
`document.createElement("canvas")`.


## 2.2.0-chrome — 2026-07-27 (Chrome-MV3-Zweig)

**Was:** Portierung nach Chrome Manifest V3 in `chrome-mv3/`, plus Verbesserungen
an der Erfassung von App-Layouts, die auch der Firefox-Fassung zugutekommen.

**Warum:** Chrome nimmt seit 2025 nur noch MV3 an. Beim Testen zeigten sich drei
Laufzeitfehler und zwei inhaltliche Schwaechen, die statische Pruefung nicht
findet.

**Wie:**
- `compat.js` kapselt die fehlenden Service-Worker-APIs: `OffscreenCanvas` statt
  `document.createElement`, `createImageBitmap` statt `new Image`, `data:`-URL
  statt Blob-URL. `port.py` erzeugt den Zweig reproduzierbar und bricht ab, wenn
  eine Ersetzung nicht mehr greift.
- Drossel auf 550 ms fuer `captureVisibleTab` — Chrome erlaubt nur zwei Aufrufe
  pro Sekunde, Firefox kennt die Grenze nicht.
- Container-Auswahl nach Breite statt nach Scroll-Ueberhang; eine schmale
  Navigationsspalte gewinnt sonst gegen den Lesebereich.
- Neue Einstellung `appLayout` (Standard `context`): Menue und Seitenleiste
  erscheinen einmal oben statt in jedem Abschnitt, die frei werdende Flaeche
  bekommt die aus dem Screenshot abgetastete Hintergrundfarbe.
- Scrollbare Nebenbereiche werden eigenstaendig durchgescrollt; die Seitenhoehe
  richtet sich nach dem laengsten Bereich, damit nichts abgeschnitten wird.
- `captureScale` von 1.5 auf 1.0: das PDF zeigt die Seite so, wie sie am
  Bildschirm steht. Hoehere Werte bleiben waehlbar, mit benanntem Zielkonflikt.

**Resultat:** Aufnahme auf Gmail laeuft durch, ohne wiederholtes Menue und ohne
sichtbare Farbkante. Geprueft mit acht Layout-Typen, neun Ende-Erkennungsfaellen
und pixelweiser Kontrolle des Zusammenfuegens — siehe `chrome-mv3/tests/`.


## 2.2.0 — 2026-07-21 (Keine Zwischen-Nachrichten mehr)

User-Feedback: Die Nachricht "Speichere PDF (X Seiten) ..." wirkte verwirrend, weil danach direkt die finale Nachricht kam (oder auch nicht).

- **Entfernt:** Zwischen-Notification "Speichere PDF ..." nach dem Scroll-Loop
- **Entfernt:** Zwischen-Notification "Speichere PDF (direkter Download) ..." im PDF-Direkt-Modus
- Der User sieht jetzt nach dem Scroll-Progress DIREKT das Endergebnis: entweder "Fertig — X Seiten gespeichert" oder "PDF im Browser bereit"
- Keine Verwirrung mehr durch Zwischenschritt-Feedback

## 2.1.9 — 2026-07-21 (Vereinfachte Android-UX: Tab-Oeffnung als Standard)

User-Feedback: SAF-Speichern-Dialog wird auf manchen Geraeten nicht getriggert. Wenn der direkte Save nicht klappt, will der Nutzer einfach dass die PDF im Browser landet — er speichert dann wenn er will.

- **Entfernt:** Attempt 3 mit `saveAs: true` (SAF-Dialog). Der Dialog oeffnet auf manchen Geraeten nicht.
- **Neuer Attempt 3 (frueher Attempt 4):** Tab-Oeffnung im Browser. PDF ist sofort sichtbar, User speichert selbst via Firefox-Download-Symbol.
- **Reduzierte Fallback-Nachricht:** kurz und klar. "PDF im Browser bereit — dort steht die Download-Option zur Verfuegung." Statt der 3-Punkte-Anleitung.
- **Fehler-Notifications minimiert:** keine technischen Details mehr in User-Nachrichten, keine Verwirrung durch Multi-Schritt-Anleitungen.
- Der PDF-Direkt-Modus (bei bereits geoeffneten PDFs, seit 2.1.8) folgt jetzt der gleichen Vereinfachung — statt System-Dialog wird der bestehende Tab genutzt.

## 2.1.8 — 2026-07-21 (PDF-Direkt-Download bei bereits geoeffneten PDFs)

User-Report: Beim Antippen der Extension auf einer bereits geoeffneten PDF (Firefox-PDF-Viewer) erschien die Fehlermeldung "Diese Seite erlaubt keine Erweiterungs-Skripte". Der Screenshot-Ansatz kann dort nicht funktionieren (Firefox-Policy blockiert Content-Scripts im PDF-Viewer).

**Loesung:**
- **Neuer Modus "pdf-direct":** Wenn die Extension eine PDF-URL erkennt (Endung `.pdf`), wird die Datei direkt via `downloads.download(url)` in den PDF-Snap-Ordner kopiert — kein Screenshot, kein Content-Script, keine Screenshot-Pipeline noetig
- Nutzt die gleiche 3-Stufen-Save-Strategie (subfolder / root / SAF-Dialog) wie der normale Screenshot-Modus
- Dateiname wird aus der URL abgeleitet (letzter Pfad-Teil ohne `.pdf`) — fallback auf Tab-Titel
- Notification: "Speichere PDF (direkter Download) ..." -> "PDF gespeichert: ..."

Damit funktioniert die Extension jetzt auch auf `https://.../datei.pdf` — nicht nur auf HTML-Seiten.

## 2.1.7 — 2026-07-21 (Attempt 3: SAF-Dialog + bessere Fallback-Anleitung)

User-Report Samsung: Attempt 3 (Tab-Öffnung) wurde regelmäßig ausgelöst. Verbesserungen:

- **Neuer Attempt 3:** Vor der Tab-Öffnung wird jetzt `saveAs: true` versucht — das öffnet den Android-System-Speichern-Dialog (SAF). Auf Samsung + Pixel praktisch immer erfolgreich, weil der System-Dialog die Storage-Zugriffs-Rechte selbst regelt
- Progress-Notification erklärt den Dialog im Voraus: "Bitte im gleich erscheinenden System-Dialog Speicherort wählen ..."
- Timeout auf 60 Sekunden erhöht (User braucht Zeit zum Wählen)
- **Tab-Öffnung ist jetzt Attempt 4** (nur wenn auch SAF-Dialog fehlschlägt)
- **Bessere Fallback-Anleitung:** konkrete Schritte statt vager Hinweise. "1. Tippe die 3 Punkte oben rechts / 2. Waehle 'Herunterladen' / Alternative: 'Teilen' → 'In Datei speichern'"

## 2.1.6 — 2026-07-21 (Rebuild)

Reiner Rebuild fuer erneuten AMO-Upload. Keine Code-Aenderung.

## 2.1.5 — 2026-07-21 (Rebuild)

Reiner Rebuild fuer erneuten AMO-Upload. Keine Code-Aenderung gegenueber 2.1.4.

## 2.1.4 — 2026-07-21 (Robuste 3-Stufen-Save-Strategie + Tab-Notausgang)

User-Report Samsung S24: "Speichere PDF ..." erscheint, aber danach passiert nichts. Keine Datei im Downloads-Ordner, kein neuer Ordner, keine Fehlermeldung.

Root-Cause: `browser.downloads.download()` auf Firefox for Android (v.a. Samsung One UI + SAF-Storage) kann die Promise NIE resolven oder rejecten — der Await bleibt still ewig hängen. Der bisherige `try/catch` fing das nicht ab weil kein Reject kommt.

**Neue 3-Stufen-Save-Strategie:**

1. **Attempt 1** — `downloads.download` mit Sub-Ordner + Timeout 5 s
2. **Attempt 2** — falls Timeout: `downloads.download` ohne Sub-Ordner (Root `Download/`) + Timeout 5 s
3. **Attempt 3** — falls auch das nicht klappt: `browser.tabs.create()` öffnet das PDF direkt im Firefox-Viewer. Der User kann dann über das Firefox-Download-Symbol in der Adressleiste manuell speichern

**Weitere Fixes:**
- `withTimeout()`-Helper wrappt jeden `downloads.download`-Aufruf — kein stiller Hänger mehr möglich
- Notification-Tap holt den Fallback-Tab in den Vordergrund, wenn Save via Tab-Open lief
- Save-State (`_lastDownloadId`, `_lastFilename`, `_lastFallbackTabId`) wird bei jedem neuen Capture reset
- Fallback-Notification erklärt WAS zu tun ist: "PDF wurde im Browser geöffnet. Nutze das Firefox-Download-Symbol oben in der Adressleiste um es lokal zu speichern."

Ergebnis: Selbst auf Geräten wo `downloads.download` komplett stillsteht, bekommt der User die PDF sichtbar — nie mehr "es passiert nichts".

## 2.1.3 — 2026-07-21 (Progress-Fix + Adaptive-Device-Anpassung + Subfolder-Fallback)

User-Report:
- Erfasse-Notification blieb bei 64% stehen, Notification-Tap tat nichts
- Zwei parallele Notifications ("Erfasse Seite ..." + "Erfasse Seite ... 64%")
- Keine PDF-Datei sichtbar im Downloads-Ordner (Samsung S24)

Ursachen:
1. Start-Notification hatte keine gemeinsame ID mit den Progress-Updates -> beide standen parallel
2. `downloads.download` mit Sub-Ordner-Pfad wird auf einigen Android-Geraeten (v.a. Samsung One UI mit SAF) still abgelehnt -> Datei landet nirgendwo, Loop endet ohne User-Feedback
3. Notification-Tap-Handler machte nichts wenn `_lastDownloadId` noch null war
4. tilePx=2000 ist nicht optimal fuer alle Geraete — Samsung S24 mit DPR 3.5 und 12 GB RAM verschenkt Performance, Low-End-Geraete mit 2 GB RAM koennten OOM bekommen

Fixes:
- **Notification-Dedup:** Start-Notification "Erfasse Seite ..." nutzt jetzt die gleiche `pdfsnap-progress`-ID wie die 64%-Updates. Es gibt nur noch EINE Progress-Notification, die sich in-place aktualisiert
- **Save-Phase-Update:** Nach dem Loop erscheint "Speichere PDF (X Seiten) ..." — damit der User sieht dass die 64% nicht der Endzustand sind
- **Subfolder-Fallback:** Wenn `downloads.download` mit Sub-Ordner-Pfad rejected wird, retry mit reinem Dateinamen in Root `Download/`. Die Fertig-Notification vermerkt "(Root Download-Ordner)" falls Fallback aktiv war
- **Downloads-Fehler transparent:** Fehler bei Save wird jetzt als Notification angezeigt statt still zu verschlucken
- **Notification-Tap reagiert immer:** waehrend Capture -> "Aufnahme laeuft noch"; wenn nichts fertig -> "Tippe zuerst auf das Erweiterungs-Symbol"; nach Fertig -> oeffnet PDF; bei Fehler -> zeigt Datei-Pfad
- **Adaptive Kachel-Groesse auf Android:** Content-Script rapportiert DPR + RAM + CPU-Cores. Background berechnet effektives tilePx: Basis 2500 CSS-Pixel skaliert mit `2/DPR`, RAM-Bonus/Malus. Samsung S24 Ultra (DPR 3.5, 12 GB) bekommt ~2000 px, Low-End (DPR 2, 2 GB) ~1750 px, Desktop bleibt User-Setting
- **Erweiterte Diagnose-Info in Options:** zeigt Bildschirm-Aufloesung, DPR, RAM, CPU-Kerne und die effektive adaptive Kachel-Groesse pro Geraet

## 2.1.2 — 2026-07-21 (Android-Simulator / Pre-Flight-Testrunner)

Neuer lokaler Testrunner `tests/simulate-android.js` — laeuft in unter einer Sekunde und findet Firefox-for-Android-Fallen bevor die Extension aufs Handy kommt.

- **Neu:** 79 Checks in 9 Sektionen (Manifest, Android-API-Fallen, Pipeline-Vollstaendigkeit 34/34, Defaults-Konsistenz, Android-Overrides, Content-Script, Options-UI, Sicherheitsnetze, HTML)
- **Neu:** Semantische Guard-Analyse — der Simulator versteht die umschliessende Funktion und prueft ob ein Android-Early-Return im Funktions-Scope existiert (nicht nur Fixed-Char-Window)
- **Neu:** Exit-Code 0/1 fuer CI-Integration, `README.md` in `tests/`
- Aufruf: `node tests/simulate-android.js` — keine Dependencies noetig, kein Emulator, kein Handy
- Ideal als Pre-Build-Hook vor jedem `web-ext build` und AMO-Upload

## 2.1.1 — 2026-07-21 (Options-UI: adaptive Ausloese-Anleitung)

- **Neu:** Die Einstellungs-Seite zeigt jetzt eine plattform-spezifische Ausloese-Anleitung. Auf Desktop erscheint der Desktop-Kasten (Toolbar-Klick, Ctrl+Shift+Y, Rechtsklick), auf Android der Android-Kasten (Menue → antippen, Progress in Benachrichtigungsleiste, Fertig-Notification tippen)
- **Neu:** Diagnose-Info am Ende der Options-Seite: erkanntes Betriebssystem + Extension-Version. Vereinfacht Support ("bei mir zeigt es X an").
- **Neu:** Android-spezifische Nutzungs-Hinweise direkt im Info-Kasten (Tab-Fokus, Hintergrund-Wechsel, Ordner-Pfad)

## 2.1.0 — 2026-07-21 (Android: Root-Cause "keine PDF sichtbar" + UX-Polish)

User-Report: Auf Firefox for Android bleibt "Erfasse Seite ..." als einzige Notification stehen, es erscheint keine Datei in den Downloads. Nach Analyse: wahrscheinlicher Root-Cause ist `browser.tabs.captureVisibleTab(tab.windowId, ...)` — auf Firefox for Android existiert die `windows`-API nicht, `tab.windowId` ist dort haeufig `undefined`. Der Aufruf schlaegt still fehl oder wirft, der Loop bricht ohne User-Feedback ab.

- **Root-Fix:** captureVisibleTab-Aufruf abgesichert — erst mit `windowId`, bei Fehler Fallback ohne Argument (Firefox waehlt dann aktuelles Window automatisch). Damit funktioniert der Screenshot auf Firefox for Android zuverlaessig
- **Progress-Feedback:** Alle 2 Segmente wird die "Erfasse Seite ..."-Notification mit Prozent-Fortschritt aktualisiert (z.B. "Erfasse Seite ... 45%"). Zusaetzlich zeigt der Badge die Segment-Anzahl. Nutzer sieht dass der Prozess laeuft
- **Tab-Wechsel-Schutz:** Vor jedem Screenshot pruefen ob der Ziel-Tab noch aktiv ist. Wenn der Nutzer zwischen Tabs wechselt, wird automatisch wieder auf den Original-Tab gewechselt, damit nicht der falsche Tab erfasst wird
- **Standard-Unterordner "Full Page PDF Snap"** — auf Desktop UND Android. Vorher hatte Android bewusst keinen Unterordner; die PDFs waren im Downloads-Ordner zwischen anderen Dateien verstreut. Jetzt sammelt sich alles unter `Download/Full Page PDF Snap/` (Android faellt bei fehlender Unterordner-Unterstuetzung stumm auf Root zurueck)
- **Options-UI Android-gefiltert:** Die "Ordner zeigen"-Optionen unter "Nach Erstellung" werden auf Android jetzt ausgeblendet (`downloads.show` existiert dort nicht). Der Hinweis zur Capture-Skalierung wird ebenfalls angepasst
- **Sicherheitsnetz `getSettings`:** Falls doch mal via Sync ein `afterCapture: "show"` auf Android landet, wird es transparent auf `"open"` gemappt
- **Bessere Fehler-Notifications:** Getrennt in "Hinweis" (bei nicht erfassbaren Seiten wie `about:*` oder `addons.mozilla.org`) und "Fehler" (bei technischem Problem). Die Progress-Notification wird bei Fehler und Erfolg jetzt aktiv geschlossen, damit sie nicht doppelt neben anderen Meldungen stehen bleibt
- **Popup-Handshake:** `browser.runtime.sendMessage`-Handler unterscheidet jetzt zwischen echtem Fehler und User-Hinweis, damit das Popup bei Fehler nicht mehr "Gespeichert (undefined Seiten)" zeigt

## 2.0.4 — 2026-07-21 (Notification-Icon-Fix)

Bei Vollcheck-Audit gefunden: Notifications referenzierten `icon.svg`. SVG-Notification-Icons werden auf Android und einigen Desktop-Themes nicht zuverlaessig gerendert (leeres Icon oder Standard-Firefox-Symbol).

- **Fix:** Notification-Icon auf `icon-48.png` umgestellt — PNG wird auf allen Plattformen konsistent gerendert
- Sonst keine Verhaltensaenderung — reine Kosmetik-/Konsistenz-Korrektur

## 2.0.3 — 2026-07-21 (Android: Notification-Tap oeffnet PDF + Root-Downloads)

User-Report: Nach dem Icon-Tap erschien "Erfasse Seite ..." als Notification, danach passierte nichts sichtbar mehr — kein Erfolg, kein Oeffnen. Ursache: `browser.downloads.open()` haengt auf Firefox for Android teilweise still im Await-Chain, sodass weder die Success-Notification noch der Badge-Wechsel je ausgefuehrt werden.

- **Fix:** Success-Notification wird jetzt SOFORT nach erfolgreichem Save gefeuert, BEVOR `downloads.open()` versucht wird. So sieht der Nutzer den Erfolg auch dann, wenn das Oeffnen still haengt
- **Fix:** `runAfterCapture` laeuft jetzt non-blocking mit 5-Sekunden-Timeout — die Extension bleibt nicht mehr am Oeffnen haengen
- **Fix:** Wait-Timeout auf Android von 30s auf 8s reduziert; auch wenn `downloads.onChanged.complete` nie feuert (bekannter Android-Fall), sieht der User trotzdem Feedback
- **Neu:** Notification tippen oeffnet die zuletzt gespeicherte Datei — Fallback zum haengenden Auto-Oeffnen
- **Neu:** Auf Android wird KEIN Unterordner mehr angelegt — die PDFs landen direkt im System-Downloads-Ordner (`Download/`, sichtbar in jeder Datei-App). Unterordner werden von Firefox for Android nicht auf allen Versionen zuverlaessig unterstuetzt
- **Neu:** Erfolgs-Notification zeigt den Dateinamen mit Hinweis "Tippen zum Oeffnen"

## 2.0.2 — 2026-07-21 (Android — klare Fehlermeldung auf geschuetzten Seiten)

Reaktion auf User-Report: Beim Antippen des Icons auf `addons.mozilla.org` oder dem PDF-Viewer erschien der technische Fehler "Diese Seite erlaubt keine Erweiterungs-Skripte (about:/addons.mozilla.org/PDF-Viewer etc.)". Ursache ist Firefox-Sicherheitspolicy — Content-Scripts sind auf diesen Seiten prinzipiell blockiert. Die Meldung wirkte aber wie ein Extension-Bug.

- **Neu:** Pre-flight-URL-Check vor jedem Capture-Versuch. Blockierte Domains (`addons.mozilla.org`, `accounts.firefox.com`, `support.mozilla.org`, `install.mozilla.org`), `about:*`-Seiten und PDF-Viewer werden erkannt, bevor `executeScript` ueberhaupt versucht wird
- **Neu:** Handlungsanleitende Fehlermeldung statt technischer Diagnostik — z.B. "Firefox schuetzt diese Seite. Bitte zu einer normalen Webseite wechseln (z.B. wikipedia.org)."
- **Neu:** Auf Android erscheint diese Meldung direkt als Notification (nicht nur als Log)

## 2.0.1 — 2026-07-21 (Android-UX)

Schnelle Usability-Wins fuer Firefox for Android.

- **In-Flight-Guard:** Doppel-Tap auf das Toolbar-Icon startet keinen zweiten Capture mehr, waehrend der erste noch laeuft
- **Sofort-Feedback beim Tap (Android):** Notification "Erfasse Seite ..." erscheint direkt beim Antippen, damit der Nutzer sieht dass etwas passiert (weil auf Android kein Popup mehr geoeffnet wird)
- **Erfolgs-Notification (Android):** "Fertig (N Seiten) — PDF wird geoeffnet." nach Abschluss
- **Badge-Text als Statusanzeige:** "..." (blau) waehrend Capture, "OK" (gruen) bei Erfolg, "!" (rot) bei Fehler — automatisches Ausblenden nach 3-4 Sekunden
- **Dynamischer Toolbar-Title:** waehrend Capture zeigt Langes-Druecken/Hover "Capture laeuft ..." statt Ctrl+Shift+Y-Hinweis

## 2.0.0 — 2026-07-21

Erstveroeffentlichung der **oeffentlichen Variante ohne OCR**.

Abgespalten vom internen Repo `firefox-pageshot` (dort verbleibt die Version mit Native-Messaging fuer lokalen Tesseract-Helfer).

### Aenderungen gegenueber der internen 1.4.0

- **Entfernt:** `nativeMessaging`-Permission
- **Entfernt:** OCR-Code (ocrViaNative, pingOcrHost, maybeOcrAfterDownload)
- **Entfernt:** OCR-Options-Sektion (ocrEnabled, ocrLang, OCR-Test-Button)
- **Entfernt:** Dokumente `OCR-SETUP-GUIDE.*`
- **Neu:** Default `jpegQuality` von 0.90 auf **0.92** angehoben (Screenshot-Standard)
- **Neu:** Default `captureScale` von 1.0 auf **1.5x** (Screenshot-Standard, deutlich schaerfere Screenshots)
- **Neu:** Android-Direktcapture — beim App-Start wird `browserAction.popup` auf leer gesetzt; Icon-Tap loest `onClicked` direkt aus, statt Popup-Fenster zu oeffnen
- **Neu:** Android-Override `afterCapture: "open"` statt `"none"` — PDF wird nach Erstellung direkt in der System-App geoeffnet (Ordner-Anzeige existiert unter Android nicht)
- **Neu:** Extension-ID `fullpage-pdf-snap@bubu89.public` (getrennter Slot fuer AMO-Listing)
- **Neu:** Kontextmenue wird auf Android nicht mehr aufgebaut (existiert dort nicht)
## 2026-08-17 — Reichweite: Datenstände getrennt (M7), AMO-Änderung vorbereitet (M1)

**Anlass:** Auswertung, wer den MCP und die Seite tatsächlich nutzt.

### Befund, der die Richtung umgedreht hat

Die Live-Messung widerspricht dem, was `adoption_stats` nahelegte:

| | eingefroren 04./05.08. | live 17.08. |
|---|---:|---:|
| Abrufe der Agenten-Beschreibungen | ~700 | **43** |

Von den 43 sind 10 Registry-Crawler, 15 ohne Kennung, 8 ein gefälschter
iPhone-User-Agent (iOS 13.2.3, Version von 2019). **Echte Agenten
praktisch null.** Die Zahlen vom 04./05.08. waren der Ausschlag der
Registry-Eintragung, nicht der Betrieb.

**Der Engpass ist die Entdeckung, nicht die Umwandlung.** Ohne diese
Messung wären Maßnahmen an den Werkzeugbeschreibungen entstanden — an
etwas, das niemand erreicht.

### M7 — zwei Datenstände in einer Antwort (behoben, live)

`adoption_stats` lieferte den Werkzeugzähler live und die Pfadzahlen
eingefroren, getrennt nur durch ein Hinweisfeld. Wer die Antwort las, hielt
150 Server-Card-Abrufe für den Ist-Stand; live waren es 16.

Jetzt drei getrennte Blöcke: `readMeFirst` (nennt beide Stände),
`live` (Zähler + Lesezeitpunkt), `frozenSnapshot` (mit Warnung, die
Verhältnisse zu lesen, nie die Höhe). Das Alter des Schnappschusses wird
berechnet statt vom Leser erwartet — heute „12 days old".

### M1 — AMO-Eintrag zeigt den falschen Anwendungsfall (vorbereitet)

Gemessen mit `tools/amo-sichtbarkeit.py` über 14 Suchbegriffe: Das Add-on
steht auf **Platz 1 bei „full page pdf"** und **fehlt in den Top 75** bei
`citation` (462 Treffer), `reference manager` (319) und `scholar` (181).
Es rankt, wo sein Name passt, nicht wo sein Nutzen liegt.

Ursache: Kategorie `photos-music-videos` und Tag `security` beschreiben
das Werkzeug nicht. Soll: `download-management` statt
`photos-music-videos`, `scholar` statt `security` (gültiger AMO-Tag,
759 Add-ons, wird von den Zotero-Erweiterungen benutzt).

**Blockiert:** Der einzige funktionierende AMO-Schlüssel gehört einem
anderen Konto als dem Eigentümerkonto des Add-ons.
Zerstörungsfrei über `/accounts/profile/` geprüft, ohne Schreibversuch.

`tools/amo-listing-setzen.py` ist fertig: Trockenlauf zeigt den Diff,
`--anwenden` prüft **vor** dem Schreiben, ob das Konto Autor ist, und
bricht sonst mit Begründung ab statt in ein 403 zu laufen.

### Neue Werkzeuge

`nutzung-tabellen.py`, `menschen-gegenprobe.py`, `trichter-analyse.py`,
`amo-sichtbarkeit.py`, `amo-listing-setzen.py`

### Nebenbefund

`tools/crawler-bericht.py` zählt **Menschen gar nicht** — `einordnen()`
verwirft jeden User-Agent, der weder KI-Bot noch Suchmaschine ist. Von
1.324 Webseiten-Anfragen tauchten 201 im Bericht auf.

## 2026-08-17 (2) — M1 und M6 ausgeführt

### M1 — AMO-Eintrag umgestellt (live, unabhängig bestätigt)

| | vorher | nachher |
|---|---|---|
| Kategorien | bookmarks, privacy-security, **photos-music-videos** | bookmarks, privacy-security, **download-management** |
| Tags | download, privacy, **security** | download, privacy, **scholar** |

Der Schlüssel des Eigentümerkontos kam vom Nutzer und
liegt im Vault.

**Eine Falle dabei:** Die öffentliche AMO-API zeigte nach dem Schreiben noch
den alten Stand — sie liefert gecacht aus. Wer nur dort nachsieht, hält den
Schreibvorgang für gescheitert und schreibt womöglich ein zweites Mal.
Mit Cache-Umgehung und in zwei Durchgängen bestätigt.

### M6 — Client-Zähler (live)

Zählt `clientInfo.name` aus `initialize`, je Tag, in KV. Ausgabe unter
`live.clients` in `adoption_stats`, samt Hinweis, dass der Name eine
ungeprüfte Selbstauskunft ist.

Der Name ist fremdbestimmte Eingabe und wandert in einen Schlüssel der Form
`c:<name>:<tag>`. Er wird deshalb zugeschnitten: nur `A-Za-z0-9._-`,
höchstens 40 Zeichen, Randstriche entfernt, Rückfall `ohne-Namen`. Ohne das
könnte ein Aufrufer mit einem Doppelpunkt die Schlüsselstruktur zerlegen.
`tools/klientname-test.js` hält das fest — 16 Fälle, einschließlich
`a:b:c`, `../../etc/passwd` und 200 Zeichen Länge.

Gezählt wird per `ctx.waitUntil`: der Client wartet auf seine Sitzung, nicht
auf den Zähler.

**Erste Erkenntnis nach 15 Minuten:** fünf Sitzungen, fünf verschiedene
Clients — die echten darunter `glimind-probe`, `mcpbeat`, `mcp`. Allesamt
Monitore. Kein Claude, kein ChatGPT, kein Cursor. Das bestätigt die
Entdeckungs-Diagnose mit einer zweiten, unabhängigen Messung.