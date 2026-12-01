# -*- coding: utf-8 -*-
"""Texts for notes/nine-mistakes-our-tests-caught/ (1 December 2026), nine languages.

Source: draft of 26.11.2026 (legal review twice, corrections applied) plus the store runs
and acceptance reports up to 27.11.2026 (raw data docs/data/2026-12-01-store-file-agent-tasks.json).
No shop names, no prices, no user numbers. Rendered by build-agentenfakten-post.py.
"""

SLUG = "nine-mistakes-our-tests-caught"
DATUM = "2026-12-01"
DATEN = "/data/2026-12-01-store-file-agent-tasks.json"

# Figures shared by all languages: (2.68.1, 2.70.0, 2.73.0) acceptance on the built package
REIHEN = [
    ("hostile", "80/80", "86/86 *", "86/86"),
    ("agentpage", "10/10", "10/10", "10/10"),
    ("shortcut", "3/3", "3/3", "3/3"),
    ("cli", "43/43", "6/6 **", "63/63"),
    ("chrome_hostile", "34/34", "34/34", "34/34"),
    ("chrome_key", "5/5", "5/5", "5/5"),
    ("unit", "0 / 2", "0 / 2", "0 / 2"),
]

# Agent tasks on the store file: (key, 2.68.1, 2.68.2, 2.70.0); "x" = failed
AUFGABEN = [
    ("product", "37.8", "x 67.5", "14.7"),
    ("market", "24.0", "66.2", "11.6"),
    ("search", "x 63.9", "75.0", "20.6"),
    ("music", "49.1", "60.1", "15.1"),
    ("article", "22.4", "39.1", "8.9"),
    ("error", "13.1", "46.6", "5.0"),
    ("login", "17.2", "47.7", "5.6"),
    ("consent", "16.3", "62.3", "8.5"),
    ("parallel", "20.3", "90.1", "6.0"),
    ("private", "0", "0", "0"),
    ("range", "–", "–", "9.0"),
    ("more", "–", "–", "10.7"),
    ("session", "–", "–", "2.3"),
]

T = {}

T["en"] = dict(
    title="Nine mistakes our own tests caught in two days — and what the store version measures now",
    short="Nine mistakes our tests caught, and what the store version measures now",
    desc="Full Page PDF Snap 2.66 to 2.73: nine errors the project's own test suites found in two days, the release gate that came out of it, and the store file run through 13 agent tasks on real pages — 9 of 10 before, 13 of 13 for 2.70.0.",
    standfirst="On 25 and 26 November 2026 the extension learned to hand an agent facts instead of page text. This note is not about the features. It is about what the test suites found in them — and, updated to 27 November, what the version in the Firefox store does on real pages.",
    meta="Measured 25–27 November 2026 · published 1 December 2026",
    rohdaten="raw data",
    figures=[("9", "mistakes caught before or after release"), ("13 of 13", "agent tasks, store file 2.70.0"), ("9 of 10", "the two runs before"), ("2.3 s", "follow-up call with Firefox kept open")],
    reihe=dict(hostile="Firefox, hostile pages and requests", agentpage="Firefox, agent page without any gesture", shortcut="Firefox, capture by keyboard shortcut", cli="Firefox, command-line wrapper", chrome_hostile="Chrome, hostile pages with a real key press", chrome_key="Chrome, key press and status page", unit="Unit tests: new / known failures"),
    spalten=("Suite", "2.68.1 (predecessor)", "2.70.0 (Firefox store until 1 Dec)", "2.73.0 (Firefox store since 1 Dec)"),
    aufgabe=dict(product="Retailer product page as evidence PDF, decline the banner", market="Marketplace product in text mode", search="Use the site's search, return the result list", music="Music shop product as PDF with side files", article="Scholarly article as citable evidence", error="Error page reported as error page", login="Login page not captured unasked", consent="Consent wall (accept or pay) reported; the tool does not bypass it", parallel="Two pages in parallel", private="Address in the local network refused", range="Next page without a “next” link", more="Load more on an endless list", session="Firefox kept open and reused"),
    aspalten=("Task", "2.68.1", "2.68.2", "2.70.0"),
    failed="failed",
    total="Passed",
    body="""
<h2>What was built</h2>
<p>On request of the extension's own agent page, a result now carries <code>products</code> (name, price, currency, availability from schema.org JSON-LD or Microdata, else OpenGraph), per price an <code>evidence</code> object (is the amount visible on the page, how is it written there), and <code>navigation</code> (the site search as an address template, next and previous page). A command-line wrapper adds the SHA-256 of the PDF and checks each price against the PDF's text layer. Capturing by click or keyboard shortcut does not run any of this.</p>

<h2>What the tests found</h2>
<ol>
<li><em>A price made from rubbish.</em> The first price parser removed everything but digits. The string <code>-1e999</code> became <code>1999</code>. The tests caught it; the parser now accepts an amount with at most a currency sign around it.</li>
<li><em>An empty product address became the page's address.</em> Resolving an empty string against the page URL returns the page URL.</li>
<li><em>Aggregate offers lost their stock status.</em> The price sat on the outer object, the availability on the inner one.</li>
<li><em>“Home” as a product name.</em> On a real music shop page (25 November 2026) the first Microdata <code>name</code> on the page belonged to the breadcrumb, not the product. Properties now count only when no other scope lies in between.</li>
<li><em>A round price counted as invisible.</em> The page showed a whole-euro amount; the check only looked for amounts with decimals. A bare number is still not accepted as evidence — only together with a currency sign.</li>
<li><em>The checksum disappeared when the text check failed.</em> A faulty replacement pattern in the wrapper threw, and the checksum was lost with it.</li>
<li><em>The login guard refused ordinary shop pages.</em> 2.67.0 treated any password field as a login page. Many shops carry a sign-in form in the header of every page. The built 2.67.0 package failed its own suite on this and was never uploaded; 2.67.1 requires a visible password field on a short page, a visible card field, or a login or checkout address.</li>
<li><em>A short page was classified as an error page.</em> The hint “very little text” was mistaken for the error-page warning.</li>
<li><em>A documented call did not work.</em> <code>capture &lt;url&gt;</code> with switches in front of it failed in the argument parser of the wrapper.</li>
</ol>
<p>Each fix is covered by a test case. Two of the nine were found by the acceptance run on the built package.</p>

<h2>What an outside test found</h2>
<p>A second agent on a separate machine tested the published 2.66.0 and reported two things we had missed: a product page that returned no product, and a consent banner that was not declined. Both were correct. On the page tested on 25 November 2026 the product was nested inside a <code>BuyAction</code>, and the decline button was labelled with a single word that the pattern did not cover. Both are fixed in 2.67.</p>

<h2>What we did wrong ourselves</h2>
<p>Version 2.66.0 was uploaded to both stores before the full Chrome suite had finished on the built package. The Chrome suite passed afterwards (34 of 34); the same acceptance run flagged the command-line error named above. The order was wrong. The acceptance run now comes first.</p>

<h2>How a release is accepted now</h2>
<p>Since version 2.68.0 the package check refuses to say “upload” without a green acceptance report for exactly that Firefox build. 2.68.0 itself still went out before its own acceptance run had passed; that run then failed two cases (an ordering problem in the test suite, fixed in 2.68.1). A suite that fails is run once more and reported as unstable if it then passes; a suite that stops without a result line counts as failed. Version 2.68.1 was the first release to pass the gate before upload. 2.68.2 and 2.70.0 did not keep to it: on 26 November 2026 both reached the store (21:41 and 23:02 local time) before their full acceptance runs had ended (reports at 22:06 and 23:21). Both passed afterwards, 2.70.0 only on the repeat of the hostile suite (first run 59 of 86, then 86 of 86); the file the store serves matched the accepted package.</p>

<h2>The suites, version by version</h2>
<p>Real browsers, mostly local test pages plus three public pages. The first column is the state this note reported in its first draft on 26 November; it stays as the predecessor rather than being overwritten.</p>
{TABELLE_REIHEN}
<p class="note">* First run 59 of 86, repeat 86 of 86; the cause of the first run has not been established. ** A counter bug in our own test script reported “6 of 6” instead of the full count; no case failed, but that run is not a clean record. The counter was fixed in 2.71.0; the full suite then passed 63 of 63 on the 2.73.0 build. For 2.68.2 all suites passed; the Chrome key-press suite needed a repeat (4 of 5, then 5 of 5) and is listed as unstable.</p>
<p>The two known unit-test failures still expect the vector-PDF path in Chrome, which has not been wired in since 2.43.0 (27 September 2026); they have not been adapted yet. Any other failing test blocks the release.</p>

<h2>Thirteen tasks an agent would ask for, on the file the store serves</h2>
<p>After each release the signed file was downloaded from the Firefox store, its checksum compared with the listing, and its contents compared file by file with the accepted package — in all three runs no file differed in content apart from the store's signature files (the manifest is reformatted by the store, its content identical). Then the command-line wrapper solved the tasks below on real public pages. Times in seconds, one run each.</p>
{TABELLE_AUFGABEN}
<p>The two failures: in the 2.68.1 run the retailer's site search showed its bot check; the wrapper reported a barrier and did not get past it — by design. In the 2.68.2 run the product page returned no result at all (exit code 1); the next run passed, the cause has not been established. Tasks 11 to 13 test what 2.69.0 and 2.70.0 added and exist only in the last run.</p>

<h2>Recognition, navigation, speed — what the figures say and what they do not</h2>
<ul>
<li><strong>Recognition.</strong> Error page, login page, consent wall and local address were classified correctly in all three runs, each with its own exit code of the wrapper (6, 7, 5, 2). On the agent page itself a consent wall appears as <code>code: consent_paywall</code>, a login page only with <code>guard=1</code> (code <code>sensitive</code>), and a bot check as a warning; the wrapper reports the last as a barrier. A consent wall that offers only “accept or pay” is reported, not passed; the extension is built never to click “accept”.</li>
<li><strong>Navigation.</strong> The site search was found as an address template and returned 12 results. Since 2.69.0 (first released with 2.70.0) the next page also comes from numbered page bars and range bars (“1–50 | 51–100”) when there is no “next” link; on a real list page it found page 2 that way. In text mode, <code>more=N</code> loads lists that grow by scrolling: 1,492 characters without it, 12,181 with it, in six rounds.</li>
<li><strong>Speed.</strong> The same ten tasks took 13 to 64 s in the 2.68.1 run, 39 to 90 s in the 2.68.2 run and 5 to 21 s in the 2.70.0 run, all on the evening of 26 November. That is not a controlled measurement: one run each, machine load not recorded, and the middle run followed directly on a full acceptance run. We do not attribute the difference to the version. What 2.70.0 measurably adds is keeping Firefox open between calls (<code>--session</code>): 11.7 s for the first call and 3.5 s for the next on the local test server (one measurement, load about 4), 4.1 s and 2.3 s in the store run.</li>
<li><strong>Pacing.</strong> Since 2.69.0 (first released with 2.70.0) the wrapper waits at least two seconds between two requests to the same site (<code>--pace</code>). Whether that makes bot checks rarer is not measured. It spares the site; it does not bypass anything.</li>
</ul>

<h2>New since 2.70.0, now in the Firefox store</h2>
<p>2.71.0 reads visible lists when a page carries no structured product data at all — at least three similar rows with exactly one amount and currency each, marked <code>source: "list-dom"</code>: read as displayed, not a statement by the seller; struck-through old prices do not count. An address that is itself a PDF is loaded as it is. 2.73.0 adds two shortcuts for people: Alt+Shift+J saves the page and opens the next one, Alt+Shift+M saves a series of up to N pages (default 5, at most 20) and stops at the last page, at a page already saved, at a login or payment page, or on a failure. 2.72.0 was built with Alt+Shift+N and never uploaded, because Chromium does not assign that key. 2.73.0 passed its acceptance on 27 November (third column above) and reached the Firefox store on 1 December 2026 (19:17 local time). The file the store serves matches the accepted package apart from the store’s signature files and the formatting of the manifest (checked 1 December); the agent tasks above were not run again on this file.</p>

<h2>What was deliberately not built</h2>
<ul>
<li>No price is guessed from running text. A page without structured data gives no price in 2.70.0; 2.71.0 reads only amounts that a list shows next to a name. A guessed price is not evidence.</li>
<li>A consent wall that, as observed on 25 November 2026, offered only “accept or pay” is reported as such; the extension does not bypass it.</li>
<li>No native-messaging host: it would need a new permission, and Firefox holds an update with a new permission until each user agrees.</li>
<li>No orders, no carts, no logins on anyone's behalf.</li>
</ul>

<h2>Limits</h2>
<p>What these suites do not show: behaviour on pages we did not test, browsers older than the ones used, and Firefox for Android. One reported failure — two simultaneous requests ending in an error on another machine — could not be reproduced here; the fix for it is therefore unconfirmed. “In stock” means: the page said so at the time of the capture. Whether an item is on a shelf only the seller knows. The reader for one large marketplace depends on that site's page structure and will break when it changes. Use in proportion, and within the terms of the sites you visit.</p>
""",
    footer="Figures come from the project's own test logs of 25 to 27 November 2026 and describe the versions named; the raw data omits retailer names and prices on purpose. Third-party pages are described only as they were observed on the date given; they change. No statement is made about any operator's intentions. Corrections via the contact on the About page are taken up and noted here. Correction, 1 December 2026: the first published version gave 14 September 2026 as the date the vector-PDF path was switched off; the source history shows it has not been wired in since 2.43.0 of 27 September 2026. Amended 1 December 2026 (later the same day): the store releases of 2.68.2 and 2.70.0 before their full acceptance had ended, the exact codes the agent page reports, and the release of the 2.69.0 functions with 2.70.0 were added or corrected.",
)

T["de"] = dict(
    title="Neun Fehler, die unsere eigenen Tests in zwei Tagen fanden — und was die Store-Fassung jetzt misst",
    short="Neun Fehler, die unsere Tests fanden, und was die Store-Fassung jetzt misst",
    desc="Full Page PDF Snap 2.66 bis 2.73: neun Fehler, die die eigenen Testreihen in zwei Tagen fanden, die Sperre vor dem Hochladen, die daraus wurde, und die Store-Datei in 13 Agenten-Aufgaben an echten Seiten — vorher 9 von 10, mit 2.70.0 13 von 13.",
    standfirst="Am 25. und 26. November 2026 hat die Erweiterung gelernt, einem Agenten Fakten statt Seitentext zu geben. Diese Notiz handelt nicht von den Funktionen, sondern von dem, was die Testreihen darin fanden — und, ergänzt bis 27. November, was die Fassung im Firefox-Store an echten Seiten leistet.",
    meta="Gemessen 25.–27. November 2026 · veröffentlicht 1. Dezember 2026",
    rohdaten="Rohdaten",
    figures=[("9", "Fehler vor oder nach der Freigabe gefunden"), ("13 von 13", "Agenten-Aufgaben, Store-Datei 2.70.0"), ("9 von 10", "die beiden Läufe davor"), ("2,3 s", "Folgeaufruf bei offen gehaltenem Firefox")],
    reihe=dict(hostile="Firefox, feindliche Seiten und Aufrufe", agentpage="Firefox, Agenten-Seite ohne jede Geste", shortcut="Firefox, Aufnahme per Tastenkürzel", cli="Firefox, Befehlszeilenwerkzeug", chrome_hostile="Chrome, feindliche Seiten mit echtem Tastendruck", chrome_key="Chrome, Tastendruck und Statusseite", unit="Einzeltests: neu / bekannt rot"),
    spalten=("Reihe", "2.68.1 (Vorgänger)", "2.70.0 (bis 1. Dez. im Firefox-Store)", "2.73.0 (seit 1. Dez. im Firefox-Store)"),
    aufgabe=dict(product="Händler-Produktseite als Beleg-PDF, Banner ablehnen", market="Marktplatz-Produkt im Textmodus", search="Suche der Website benutzen, Trefferliste liefern", music="Musikhaus-Produkt als PDF mit Begleitdateien", article="Fachartikel als zitierbarer Beleg", error="Fehlerseite als Fehlerseite gemeldet", login="Anmeldeseite ohne Wunsch nicht aufgenommen", consent="Zustimmungswand (zustimmen oder zahlen) gemeldet, nicht umgangen", parallel="Zwei Seiten gleichzeitig", private="Adresse im eigenen Netz abgewiesen", range="Nächste Seite ohne „weiter“-Verweis", more="Nachladen einer endlosen Liste", session="Firefox offen gehalten und wiederverwendet"),
    aspalten=("Aufgabe", "2.68.1", "2.68.2", "2.70.0"),
    failed="gescheitert",
    total="Bestanden",
    body="""
<h2>Was gebaut wurde</h2>
<p>Auf Anforderung der eigenen Agenten-Seite trägt ein Ergebnis jetzt <code>products</code> (Name, Preis, Währung, Verfügbarkeit aus schema.org als JSON-LD oder Microdata, sonst OpenGraph), je Preis einen Beleg <code>evidence</code> (steht der Betrag sichtbar auf der Seite, in welcher Schreibweise) und <code>navigation</code> (die Suche der Website als Adressvorlage, nächste und vorige Seite). Ein Befehlszeilenwerkzeug ergänzt die SHA-256 des PDFs und prüft jeden Preis gegen die Textebene des PDFs. Die Aufnahme per Klick oder Tastenkürzel durchläuft nichts davon.</p>

<h2>Was die Tests fanden</h2>
<ol>
<li><em>Ein Preis aus Schrott.</em> Der erste Preisleser strich alles außer Ziffern. Aus <code>-1e999</code> wurde <code>1999</code>. Die Tests fingen das ab; der Leser nimmt jetzt nur einen Betrag mit höchstens einem Währungszeichen an.</li>
<li><em>Eine leere Produktadresse wurde zur Adresse der Seite.</em> Eine leere Zeichenkette, gegen die Seitenadresse aufgelöst, ergibt die Seitenadresse.</li>
<li><em>Sammelangebote verloren den Lagerstand.</em> Der Preis stand außen, die Verfügbarkeit innen.</li>
<li><em>„Home“ als Produktname.</em> Auf der echten Seite eines Musikhauses (25. November 2026) gehörte der erste Microdata-<code>name</code> zu den Brotkrumen, nicht zum Produkt. Angaben zählen jetzt nur, wenn kein fremder Bereich dazwischenliegt.</li>
<li><em>Ein glatter Betrag galt als unsichtbar.</em> Auf der Seite stand ein Betrag ohne Cent; gesucht wurde nur nach Beträgen mit Nachkommastellen. Die nackte Zahl allein gilt weiter nicht als Beleg – nur zusammen mit einem Währungszeichen.</li>
<li><em>Die Prüfsumme verschwand, wenn die Textprobe scheiterte.</em> Ein fehlerhaftes Ersetzungsmuster im Werkzeug warf einen Fehler; dabei ging die Prüfsumme verloren.</li>
<li><em>Der Anmeldeschutz wies gewöhnliche Shop-Seiten ab.</em> 2.67.0 hielt jedes Passwortfeld für eine Anmeldeseite. Viele Shops führen ein Anmeldeformular im Kopf jeder Seite. Das gebaute Paket 2.67.0 fiel daran durch die eigene Reihe und wurde nie hochgeladen; 2.67.1 verlangt ein sichtbares Passwortfeld auf einer kurzen Seite, ein sichtbares Kartenfeld oder eine Anmelde- oder Kassen-Adresse.</li>
<li><em>Eine kurze Seite wurde als Fehlerseite eingestuft.</em> Der Hinweis „Sehr wenig Text“ wurde mit der Fehlerseiten-Warnung verwechselt.</li>
<li><em>Ein dokumentierter Aufruf funktionierte nicht.</em> <code>capture &lt;url&gt;</code> mit Schaltern davor scheiterte am Argumentleser des Werkzeugs.</li>
</ol>
<p>Zu jeder Korrektur gibt es einen Testfall. Zwei der neun fand die Abnahme am gebauten Paket.</p>

<h2>Was ein Test von außen fand</h2>
<p>Ein zweiter Agent auf einem anderen Rechner prüfte die veröffentlichte 2.66.0 und meldete zwei Dinge, die wir übersehen hatten: eine Produktseite ohne Produktangabe und ein Zustimmungsbanner, das nicht abgelehnt wurde. Beides stimmte. Auf der am 25. November 2026 geprüften Seite lag das Produkt in einer <code>BuyAction</code>, und der Ablehnen-Knopf trug ein einzelnes Wort, das das Muster nicht kannte. Beides ist in 2.67 behoben.</p>

<h2>Was wir selbst falsch gemacht haben</h2>
<p>2.66.0 wurde in beide Stores hochgeladen, bevor die volle Chrome-Reihe am gebauten Paket durch war. Die Chrome-Reihe bestand danach (34 von 34); dieselbe Abnahme meldete den oben genannten Fehler der Befehlszeile. Die Reihenfolge war falsch. Die Abnahme kommt jetzt zuerst.</p>

<h2>Wie eine Fassung jetzt abgenommen wird</h2>
<p>Seit Version 2.68.0 sagt die Paketprüfung ohne grünen Abnahmebericht für genau diesen Firefox-Bau nicht „hochladen“. 2.68.0 selbst ging noch hinaus, bevor ihre eigene Abnahme bestanden war; diese fand danach zwei rote Fälle (eine Reihenfolgefrage der Testreihe, behoben in 2.68.1). Eine gescheiterte Reihe läuft einmal neu und gilt als instabil, wenn sie dann besteht; eine Reihe, die ohne Ergebniszeile endet, gilt als gescheitert. Version 2.68.1 war die erste Fassung, die die Sperre vor dem Hochladen bestanden hat. 2.68.2 und 2.70.0 haben sich nicht daran gehalten: Am 26. November 2026 kamen beide in den Store (21:41 und 23:02 Uhr), bevor ihre volle Abnahme beendet war (Berichte um 22:06 und 23:21). Beide bestanden danach, 2.70.0 erst im Wiederholungslauf der feindlichen Reihe (erster Lauf 59 von 86, dann 86 von 86); die Datei, die der Store ausliefert, entsprach dem abgenommenen Paket.</p>

<h2>Die Reihen, Fassung für Fassung</h2>
<p>Echte Browser, überwiegend lokale Testseiten und drei öffentliche Seiten. Die erste Spalte ist der Stand, den diese Notiz in ihrem ersten Entwurf am 26. November nannte; sie bleibt als Vorgänger stehen, statt überschrieben zu werden.</p>
{TABELLE_REIHEN}
<p class="note">* Erster Lauf 59 von 86, Wiederholung 86 von 86; die Ursache des ersten Laufs ist nicht geklärt. ** Ein Zählfehler in unserem eigenen Testskript meldete „6 von 6“ statt der vollen Zahl; kein Fall scheiterte, aber dieser Lauf ist kein sauberer Nachweis. Der Zähler ist seit 2.71.0 behoben; die volle Reihe bestand danach am Bau 2.73.0 mit 63 von 63. Bei 2.68.2 bestanden alle Reihen; die Chrome-Tastenreihe brauchte eine Wiederholung (4 von 5, dann 5 von 5) und gilt als instabil.</p>
<p>Die zwei bekannt roten Einzeltests erwarten noch den Vektor-PDF-Weg in Chrome, der seit 2.43.0 (27. September 2026) nicht mehr eingebunden ist; sie sind noch nicht angepasst. Jeder weitere rote Test sperrt die Fassung.</p>

<h2>Dreizehn Aufgaben, wie ein Agent sie stellt, an der Datei aus dem Store</h2>
<p>Nach jeder Freigabe wurde die signierte Datei aus dem Firefox-Store geladen, ihre Prüfsumme mit dem Eintrag verglichen und ihr Inhalt Datei für Datei mit dem abgenommenen Paket – in allen drei Läufen wich keine Datei inhaltlich ab, abgesehen von den Signaturdateien des Stores (das Manifest formatiert der Store um, sein Inhalt ist gleich). Danach löste das Befehlszeilenwerkzeug die folgenden Aufgaben an echten öffentlichen Seiten. Zeiten in Sekunden, je ein Lauf.</p>
{TABELLE_AUFGABEN}
<p>Die zwei Fehlschläge: Im Lauf mit 2.68.1 zeigte die Suche des Händlers ihre Bot-Prüfung; das Werkzeug meldete eine Schranke und kam nicht daran vorbei – so ist es gebaut. Im Lauf mit 2.68.2 lieferte die Produktseite gar kein Ergebnis (Rückgabe 1); der nächste Lauf bestand, die Ursache ist nicht geklärt. Die Aufgaben 11 bis 13 prüfen, was 2.69.0 und 2.70.0 hinzugefügt haben, und gibt es nur im letzten Lauf.</p>

<h2>Erkennung, Navigation, Tempo – was die Zahlen sagen und was nicht</h2>
<ul>
<li><strong>Erkennung.</strong> Fehlerseite, Anmeldeseite, Zustimmungswand und Adresse im eigenen Netz wurden in allen drei Läufen richtig eingestuft, jede mit eigenem Rückgabewert des Werkzeugs (6, 7, 5, 2). Auf der Agenten-Seite selbst erscheint eine Zustimmungswand als <code>code: consent_paywall</code>, eine Anmeldeseite nur mit <code>guard=1</code> (Code <code>sensitive</code>) und eine Bot-Prüfung als Warnung; das Werkzeug meldet sie als Schranke. Eine Zustimmungswand, die nur „zustimmen oder zahlen“ anbietet, wird gemeldet, nicht durchschritten; die Erweiterung ist so gebaut, dass sie nie „Zustimmen“ klickt.</li>
<li><strong>Navigation.</strong> Die Suche der Website wurde als Adressvorlage erkannt und lieferte 12 Treffer. Seit 2.69.0 (erstmals mit 2.70.0 veröffentlicht) kommt die nächste Seite auch aus nummerierten Seitenleisten und Bereichsleisten („1–50 | 51–100“), wenn es keinen „weiter“-Verweis gibt; an einer echten Listenseite fand sie so Seite 2. Im Textmodus lädt <code>more=N</code> Listen nach, die beim Scrollen wachsen: ohne 1.492 Zeichen, mit 12.181, in sechs Runden.</li>
<li><strong>Tempo.</strong> Dieselben zehn Aufgaben dauerten im Lauf mit 2.68.1 je 13 bis 64 s, mit 2.68.2 je 39 bis 90 s und mit 2.70.0 je 5 bis 21 s, alle am Abend des 26. November. Das ist keine kontrollierte Messung: je ein Lauf, Rechnerlast nicht erfasst, und der mittlere Lauf folgte direkt auf eine volle Abnahme. Den Unterschied schreiben wir nicht der Fassung zu. Messbar neu in 2.70.0 ist, Firefox zwischen zwei Aufrufen offen zu halten (<code>--session</code>): 11,7 s für den ersten und 3,5 s für den nächsten Aufruf am lokalen Testserver (eine Messung, Last etwa 4), 4,1 s und 2,3 s im Store-Lauf.</li>
<li><strong>Abstand.</strong> Seit 2.69.0 (erstmals mit 2.70.0 veröffentlicht) wartet das Werkzeug zwischen zwei Abrufen derselben Website mindestens zwei Sekunden (<code>--pace</code>). Ob Bot-Prüfungen dadurch seltener werden, ist nicht gemessen. Es schont die Website; es umgeht nichts.</li>
</ul>

<h2>Neu seit 2.70.0, jetzt im Firefox-Store</h2>
<p>2.71.0 liest sichtbare Listen, wenn eine Seite gar keine strukturierten Produktangaben trägt – mindestens drei gleichartige Zeilen mit genau einem Betrag samt Währung, gekennzeichnet mit <code>source: "list-dom"</code>: gelesen, was dasteht, keine Angabe des Händlers; durchgestrichene Altpreise zählen nicht. Eine Adresse, die selbst ein PDF ist, wird unverändert geladen. 2.73.0 bringt zwei Tastenkürzel für Menschen: Alt+Umschalt+J sichert die Seite und öffnet die nächste, Alt+Umschalt+M sichert eine Serie von bis zu N Seiten (Standard 5, höchstens 20) und hält an der letzten Seite, an einer schon gesicherten Seite, an einer Anmelde- oder Zahlungsseite oder bei einem Fehlschlag. 2.72.0 wurde mit Alt+Umschalt+N gebaut und nie hochgeladen, weil Chromium dieses Kürzel nicht vergibt. 2.73.0 bestand die Abnahme am 27. November (dritte Spalte oben) und kam am 1. Dezember 2026 (19:17 Uhr) in den Firefox-Store. Die Datei, die der Store ausliefert, entspricht dem abgenommenen Paket bis auf die Signaturdateien des Stores und die Formatierung des Manifests (geprüft am 1. Dezember); die Agenten-Aufgaben oben wurden an dieser Datei nicht erneut durchgeführt.</p>

<h2>Was bewusst nicht gebaut wurde</h2>
<ul>
<li>Es wird kein Preis aus dem Fließtext geraten. Eine Seite ohne strukturierte Angaben liefert in 2.70.0 keinen Preis; 2.71.0 liest nur Beträge, die eine Liste neben einer Bezeichnung zeigt. Ein geratener Preis ist kein Beleg.</li>
<li>Eine Zustimmungswand, die am 25. November 2026 nur „zustimmen oder zahlen“ anbot, wird als solche gemeldet, nicht umgangen.</li>
<li>Kein Native-Messaging-Host: Er bräuchte eine neue Berechtigung, und Firefox hält ein Update mit neuer Berechtigung an, bis jeder Nutzer zustimmt.</li>
<li>Keine Bestellungen, keine Warenkörbe, keine Anmeldungen im Namen anderer.</li>
</ul>

<h2>Grenzen</h2>
<p>Was diese Reihen nicht zeigen: das Verhalten auf Seiten, die wir nicht geprüft haben, in älteren Browsern als den verwendeten und in Firefox für Android. Ein gemeldeter Fehler – zwei gleichzeitige Aufträge, die auf einem anderen Rechner mit einem Fehler endeten – ließ sich hier nicht nachstellen; die Korrektur dafür ist deshalb unbestätigt. „Lagernd“ heißt: so stand es zum Zeitpunkt der Aufnahme auf der Seite. Ob eine Ware im Regal liegt, weiß nur der Händler. Der Leser für einen großen Marktplatz hängt am Seitenaufbau dieser Website und bricht, wenn er sich ändert. Bitte maßvoll und im Rahmen der Nutzungsbedingungen der besuchten Seiten verwenden.</p>
""",
    footer="Die Zahlen stammen aus den eigenen Testprotokollen des Projekts vom 25. bis 27. November 2026 und beschreiben die genannten Fassungen; die Rohdaten lassen Händlernamen und Preise bewusst weg. Seiten Dritter sind nur so beschrieben, wie sie am genannten Tag beobachtet wurden; sie ändern sich. Über Absichten eines Betreibers wird nichts ausgesagt. Korrekturen über den Kontakt auf der Seite „Offenlegung“ werden übernommen und hier vermerkt. Korrektur, 1. Dezember 2026: Die erste veröffentlichte Fassung nannte den 14. September 2026 als Abschaltdatum des Vektor-PDF-Wegs; laut Quellhistorie ist er seit 2.43.0 vom 27. September 2026 nicht mehr eingebunden. Ergänzt am 1. Dezember 2026 (später am selben Tag): die Store-Veröffentlichungen von 2.68.2 und 2.70.0 vor Ende ihrer vollen Abnahme, die genauen Kennzeichen der Agenten-Seite und die Veröffentlichung der 2.69.0-Funktionen mit 2.70.0 wurden ergänzt bzw. berichtigt.",
)

T["es"] = dict(
    title="Nueve errores que nuestras propias pruebas encontraron en dos días — y lo que mide ahora la versión de la tienda",
    short="Nueve errores que encontraron nuestras pruebas y lo que mide ahora la versión de la tienda",
    desc="Full Page PDF Snap 2.66 a 2.73: nueve errores que las propias baterías de pruebas encontraron en dos días, el bloqueo antes de publicar que surgió de ellos y el archivo de la tienda en 13 tareas de agente sobre páginas reales: antes 9 de 10, con 2.70.0 13 de 13.",
    standfirst="El 25 y 26 de noviembre de 2026 la extensión aprendió a entregar a un agente hechos en lugar de texto de página. Esta nota no trata de las funciones, sino de lo que las baterías de pruebas encontraron en ellas — y, ampliada hasta el 27 de noviembre, de lo que hace en páginas reales la versión de la tienda de Firefox.",
    meta="Medido del 25 al 27 de noviembre de 2026 · publicado el 1 de diciembre de 2026",
    rohdaten="datos brutos",
    figures=[("9", "errores encontrados antes o después de publicar"), ("13 de 13", "tareas de agente, archivo de tienda 2.70.0"), ("9 de 10", "las dos ejecuciones anteriores"), ("2,3 s", "llamada siguiente con Firefox abierto")],
    reihe=dict(hostile="Firefox, páginas y peticiones hostiles", agentpage="Firefox, página de agente sin ningún gesto", shortcut="Firefox, captura con atajo de teclado", cli="Firefox, herramienta de línea de comandos", chrome_hostile="Chrome, páginas hostiles con pulsación real", chrome_key="Chrome, pulsación y página de estado", unit="Pruebas unitarias: fallos nuevos / conocidos"),
    spalten=("Batería", "2.68.1 (anterior)", "2.70.0 (tienda de Firefox hasta el 1 dic)", "2.73.0 (tienda de Firefox desde el 1 dic)"),
    aufgabe=dict(product="Página de producto de un comercio como PDF probatorio, rechazar el banner", market="Producto de un marketplace en modo texto", search="Usar la búsqueda del sitio, devolver la lista de resultados", music="Producto de tienda de música como PDF con archivos adjuntos", article="Artículo académico como prueba citable", error="Página de error notificada como tal", login="Página de inicio de sesión no capturada sin pedirlo", consent="Muro de consentimiento (aceptar o pagar) notificado, no eludido", parallel="Dos páginas en paralelo", private="Dirección de la red local rechazada", range="Página siguiente sin enlace «siguiente»", more="Cargar más en una lista infinita", session="Firefox mantenido abierto y reutilizado"),
    aspalten=("Tarea", "2.68.1", "2.68.2", "2.70.0"),
    failed="fallida",
    total="Superadas",
    body="""
<h2>Qué se construyó</h2>
<p>A petición de la propia página de agente de la extensión, un resultado lleva ahora <code>products</code> (nombre, precio, moneda y disponibilidad desde schema.org en JSON-LD o Microdata, si no OpenGraph), por cada precio un objeto <code>evidence</code> (¿se ve el importe en la página y cómo está escrito?) y <code>navigation</code> (la búsqueda del sitio como plantilla de dirección, página siguiente y anterior). Una herramienta de línea de comandos añade el SHA-256 del PDF y comprueba cada precio contra la capa de texto del PDF. La captura por clic o atajo de teclado no ejecuta nada de esto.</p>

<h2>Qué encontraron las pruebas</h2>
<ol>
<li><em>Un precio hecho de basura.</em> El primer lector de precios eliminaba todo salvo los dígitos. La cadena <code>-1e999</code> se convertía en <code>1999</code>. Las pruebas lo detectaron; ahora el lector solo acepta un importe con, como mucho, un signo de moneda alrededor.</li>
<li><em>Una dirección de producto vacía se convertía en la dirección de la página.</em> Resolver una cadena vacía contra la URL de la página devuelve la URL de la página.</li>
<li><em>Las ofertas agregadas perdían el estado de existencias.</em> El precio estaba en el objeto exterior y la disponibilidad en el interior.</li>
<li><em>«Home» como nombre de producto.</em> En la página real de una tienda de música (25 de noviembre de 2026), el primer <code>name</code> de Microdata pertenecía a las migas de pan, no al producto. Ahora las propiedades solo cuentan si no hay otro ámbito en medio.</li>
<li><em>Un precio redondo contaba como invisible.</em> La página mostraba un importe sin céntimos; la comprobación solo buscaba importes con decimales. Un número suelto sigue sin aceptarse como prueba, solo junto con un signo de moneda.</li>
<li><em>La suma de comprobación desaparecía cuando fallaba la comprobación de texto.</em> Un patrón de sustitución defectuoso en la herramienta lanzaba un error y con él se perdía la suma.</li>
<li><em>La protección de inicio de sesión rechazaba páginas de tienda normales.</em> 2.67.0 trataba cualquier campo de contraseña como página de inicio de sesión. Muchas tiendas llevan un formulario de acceso en la cabecera de cada página. El paquete 2.67.0 compilado falló por ello su propia batería y nunca se subió; 2.67.1 exige un campo de contraseña visible en una página corta, un campo de tarjeta visible o una dirección de acceso o de pago.</li>
<li><em>Una página corta se clasificó como página de error.</em> El aviso «muy poco texto» se confundió con la advertencia de página de error.</li>
<li><em>Una llamada documentada no funcionaba.</em> <code>capture &lt;url&gt;</code> con opciones delante fallaba en el analizador de argumentos de la herramienta.</li>
</ol>
<p>Cada corrección está cubierta por un caso de prueba. Dos de los nueve los encontró la aceptación sobre el paquete compilado.</p>

<h2>Qué encontró una prueba externa</h2>
<p>Un segundo agente en otra máquina probó la 2.66.0 publicada e informó de dos cosas que se nos habían pasado: una página de producto que no devolvía producto y un banner de consentimiento que no se rechazó. Ambas eran ciertas. En la página probada el 25 de noviembre de 2026 el producto estaba anidado en una <code>BuyAction</code> y el botón de rechazo tenía una sola palabra que el patrón no cubría. Ambas están corregidas en 2.67.</p>

<h2>Qué hicimos mal nosotros</h2>
<p>La versión 2.66.0 se subió a ambas tiendas antes de que terminara la batería completa de Chrome sobre el paquete compilado. La batería de Chrome pasó después (34 de 34); la misma aceptación señaló el error de línea de comandos citado arriba. El orden era incorrecto. Ahora la aceptación va primero.</p>

<h2>Cómo se acepta ahora una versión</h2>
<p>Desde la versión 2.68.0, la comprobación del paquete se niega a decir «subir» sin un informe de aceptación en verde para exactamente esa compilación de Firefox. La propia 2.68.0 salió antes de que su aceptación hubiera pasado; esa ejecución falló después dos casos (un problema de orden en la batería, corregido en 2.68.1). Una batería que falla se ejecuta una vez más y se registra como inestable si entonces pasa; una batería que termina sin línea de resultado cuenta como fallida. La versión 2.68.1 fue la primera en superar el bloqueo antes de subirse. 2.68.2 y 2.70.0 no lo respetaron: el 26 de noviembre de 2026 ambas llegaron a la tienda (21:41 y 23:02, hora local) antes de que terminaran sus aceptaciones completas (informes a las 22:06 y 23:21). Ambas pasaron después, 2.70.0 solo en la repetición de la batería hostil (primera ejecución 59 de 86, luego 86 de 86); el archivo que sirve la tienda coincidía con el paquete aceptado.</p>

<h2>Las baterías, versión por versión</h2>
<p>Navegadores reales, sobre todo páginas de prueba locales y tres páginas públicas. La primera columna es el estado que esta nota daba en su primer borrador del 26 de noviembre; se mantiene como versión anterior en lugar de sobrescribirse.</p>
{TABELLE_REIHEN}
<p class="note">* Primera ejecución 59 de 86, repetición 86 de 86; la causa de la primera ejecución no se ha determinado. ** Un error de recuento en nuestro propio script de prueba informó «6 de 6» en lugar del total; ningún caso falló, pero esa ejecución no es un registro limpio. El contador se corrigió en 2.71.0; la batería completa pasó después 63 de 63 en la compilación 2.73.0. En 2.68.2 pasaron todas las baterías; la de pulsación en Chrome necesitó una repetición (4 de 5, luego 5 de 5) y figura como inestable.</p>
<p>Los dos fallos conocidos de pruebas unitarias aún esperan la ruta de PDF vectorial en Chrome, que no está conectada desde 2.43.0 (27 de septiembre de 2026); todavía no se han adaptado. Cualquier otra prueba en rojo bloquea la versión.</p>

<h2>Trece tareas como las pediría un agente, sobre el archivo que sirve la tienda</h2>
<p>Tras cada publicación se descargó el archivo firmado de la tienda de Firefox, se comparó su suma con la ficha y su contenido, archivo por archivo, con el paquete aceptado: en las tres ejecuciones ningún archivo difirió en contenido salvo los de firma de la tienda (la tienda reformatea el manifiesto; su contenido es idéntico). Después, la herramienta de línea de comandos resolvió las tareas siguientes en páginas públicas reales. Tiempos en segundos, una ejecución cada una.</p>
{TABELLE_AUFGABEN}
<p>Los dos fallos: en la ejecución con 2.68.1, la búsqueda del comercio mostró su comprobación anti-bots; la herramienta notificó una barrera y no la superó, tal como está diseñada. En la ejecución con 2.68.2 la página de producto no devolvió ningún resultado (código de salida 1); la siguiente ejecución pasó y la causa no se ha determinado. Las tareas 11 a 13 prueban lo que añadieron 2.69.0 y 2.70.0 y solo existen en la última ejecución.</p>

<h2>Reconocimiento, navegación, velocidad: lo que dicen las cifras y lo que no</h2>
<ul>
<li><strong>Reconocimiento.</strong> Página de error, página de inicio de sesión, muro de consentimiento y dirección local se clasificaron correctamente en las tres ejecuciones, cada una con su propio código de salida de la herramienta (6, 7, 5, 2). En la propia página de agente, un muro de consentimiento aparece como <code>code: consent_paywall</code>, una página de acceso solo con <code>guard=1</code> (código <code>sensitive</code>) y una comprobación anti-bots como advertencia; la herramienta la notifica como barrera. Un muro que solo ofrece «aceptar o pagar» se notifica, no se atraviesa; la extensión está hecha para no pulsar nunca «aceptar».</li>
<li><strong>Navegación.</strong> La búsqueda del sitio se reconoció como plantilla de dirección y devolvió 12 resultados. Desde 2.69.0 (publicada por primera vez con 2.70.0) la página siguiente también se toma de barras numeradas y barras de rangos («1–50 | 51–100») cuando no hay enlace «siguiente»; en una página de lista real encontró así la página 2. En modo texto, <code>more=N</code> carga listas que crecen al desplazarse: 1.492 caracteres sin ello, 12.181 con ello, en seis rondas.</li>
<li><strong>Velocidad.</strong> Las mismas diez tareas tardaron de 13 a 64 s en la ejecución con 2.68.1, de 39 a 90 s con 2.68.2 y de 5 a 21 s con 2.70.0, todas en la tarde del 26 de noviembre. No es una medición controlada: una ejecución cada una, carga de la máquina no registrada, y la ejecución intermedia siguió directamente a una aceptación completa. No atribuimos la diferencia a la versión. Lo que 2.70.0 añade de forma medible es mantener Firefox abierto entre llamadas (<code>--session</code>): 11,7 s la primera llamada y 3,5 s la siguiente en el servidor de pruebas local (una medición, carga en torno a 4), 4,1 s y 2,3 s en la ejecución de la tienda.</li>
<li><strong>Intervalo.</strong> Desde 2.69.0 (publicada por primera vez con 2.70.0) la herramienta espera al menos dos segundos entre dos peticiones al mismo sitio (<code>--pace</code>). No se ha medido si así las comprobaciones anti-bots son menos frecuentes. Protege al sitio; no elude nada.</li>
</ul>

<h2>Novedades desde 2.70.0, ya en la tienda de Firefox</h2>
<p>2.71.0 lee listas visibles cuando una página no lleva ningún dato estructurado de producto: al menos tres filas similares con exactamente un importe y moneda cada una, marcadas con <code>source: "list-dom"</code>: se lee lo mostrado, no es una declaración del vendedor; los precios antiguos tachados no cuentan. Una dirección que ya es un PDF se carga tal cual. 2.73.0 añade dos atajos para personas: Alt+Mayús+J guarda la página y abre la siguiente; Alt+Mayús+M guarda una serie de hasta N páginas (por defecto 5, como máximo 20) y se detiene en la última página, en una página ya guardada, en una página de acceso o de pago o ante un fallo. 2.72.0 se compiló con Alt+Mayús+N y nunca se subió, porque Chromium no asigna esa tecla. 2.73.0 superó su aceptación el 27 de noviembre (tercera columna arriba) y llegó a la tienda de Firefox el 1 de diciembre de 2026 (19:17, hora local). El archivo que sirve la tienda coincide con el paquete aceptado salvo los archivos de firma de la tienda y el formato del manifiesto (comprobado el 1 de diciembre); las tareas de agente de arriba no se repitieron con este archivo.</p>

<h2>Qué no se construyó a propósito</h2>
<ul>
<li>No se adivina ningún precio a partir del texto corrido. Una página sin datos estructurados no da precio en 2.70.0; 2.71.0 solo lee importes que una lista muestra junto a un nombre. Un precio adivinado no es una prueba.</li>
<li>Un muro de consentimiento que, según lo observado el 25 de noviembre de 2026, solo ofrecía «aceptar o pagar» se notifica como tal, no se elude.</li>
<li>Ningún host de mensajería nativa: necesitaría un permiso nuevo, y Firefox retiene una actualización con un permiso nuevo hasta que cada usuario lo acepta.</li>
<li>Ningún pedido, ningún carrito, ningún inicio de sesión en nombre de nadie.</li>
</ul>

<h2>Límites</h2>
<p>Lo que estas baterías no muestran: el comportamiento en páginas que no probamos, en navegadores más antiguos que los usados y en Firefox para Android. Un fallo notificado —dos peticiones simultáneas que terminaron en error en otra máquina— no pudo reproducirse aquí; su corrección, por tanto, no está confirmada. «En existencias» significa: así lo decía la página en el momento de la captura. Si un artículo está en la estantería solo lo sabe el vendedor. El lector de un gran marketplace depende de la estructura de ese sitio y se romperá cuando cambie. Úsese con mesura y dentro de las condiciones de los sitios que visite.</p>
""",
    footer="Las cifras proceden de los registros de prueba del propio proyecto del 25 al 27 de noviembre de 2026 y describen las versiones citadas; los datos brutos omiten a propósito nombres de comercios y precios. Las páginas de terceros se describen solo tal como se observaron en la fecha indicada; cambian. No se afirma nada sobre las intenciones de ningún operador. Las correcciones a través del contacto de la página About se recogen y se anotan aquí. Corrección, 1 de diciembre de 2026: la primera versión publicada daba el 14 de septiembre de 2026 como fecha de desactivación de la ruta de PDF vectorial; según el historial del código, no está conectada desde la 2.43.0 del 27 de septiembre de 2026. Ampliado el 1 de diciembre de 2026 (más tarde el mismo día): se añadieron o corrigieron las publicaciones en la tienda de 2.68.2 y 2.70.0 antes de terminar su aceptación completa, los códigos exactos de la página de agente y la publicación de las funciones de 2.69.0 con 2.70.0.",
)

T["fr"] = dict(
    title="Neuf erreurs que nos propres tests ont trouvées en deux jours — et ce que mesure désormais la version du store",
    short="Neuf erreurs trouvées par nos tests, et ce que mesure désormais la version du store",
    desc="Full Page PDF Snap 2.66 à 2.73 : neuf erreurs trouvées en deux jours par les propres séries de tests du projet, le verrou avant publication qui en est né, et le fichier du store soumis à 13 tâches d’agent sur de vraies pages — avant 9 sur 10, avec 2.70.0 13 sur 13.",
    standfirst="Les 25 et 26 novembre 2026, l’extension a appris à remettre à un agent des faits plutôt que du texte de page. Cette note ne parle pas des fonctions, mais de ce que les séries de tests y ont trouvé — et, complétée jusqu’au 27 novembre, de ce que fait sur de vraies pages la version du store Firefox.",
    meta="Mesuré du 25 au 27 novembre 2026 · publié le 1er décembre 2026",
    rohdaten="données brutes",
    figures=[("9", "erreurs trouvées avant ou après publication"), ("13 sur 13", "tâches d’agent, fichier du store 2.70.0"), ("9 sur 10", "les deux exécutions précédentes"), ("2,3 s", "appel suivant avec Firefox gardé ouvert")],
    reihe=dict(hostile="Firefox, pages et requêtes hostiles", agentpage="Firefox, page agent sans aucun geste", shortcut="Firefox, capture par raccourci clavier", cli="Firefox, outil en ligne de commande", chrome_hostile="Chrome, pages hostiles avec vraie frappe", chrome_key="Chrome, frappe et page d’état", unit="Tests unitaires : échecs nouveaux / connus"),
    spalten=("Série", "2.68.1 (précédente)", "2.70.0 (store Firefox jusqu’au 1er déc.)", "2.73.0 (store Firefox depuis le 1er déc.)"),
    aufgabe=dict(product="Page produit d’un commerçant en PDF de preuve, refuser la bannière", market="Produit d’une place de marché en mode texte", search="Utiliser la recherche du site, rendre la liste de résultats", music="Produit d’un magasin de musique en PDF avec fichiers annexes", article="Article scientifique comme preuve citable", error="Page d’erreur signalée comme telle", login="Page de connexion non capturée sans demande", consent="Mur de consentement (accepter ou payer) signalé, non contourné", parallel="Deux pages en parallèle", private="Adresse du réseau local refusée", range="Page suivante sans lien « suivant »", more="Charger plus sur une liste sans fin", session="Firefox gardé ouvert et réutilisé"),
    aspalten=("Tâche", "2.68.1", "2.68.2", "2.70.0"),
    failed="échec",
    total="Réussies",
    body="""
<h2>Ce qui a été construit</h2>
<p>À la demande de la page agent de l’extension, un résultat porte désormais <code>products</code> (nom, prix, devise, disponibilité issus de schema.org en JSON-LD ou Microdata, sinon OpenGraph), pour chaque prix un objet <code>evidence</code> (le montant est-il visible sur la page, comment y est-il écrit) et <code>navigation</code> (la recherche du site comme modèle d’adresse, page suivante et précédente). Un outil en ligne de commande ajoute le SHA-256 du PDF et vérifie chaque prix contre la couche texte du PDF. La capture par clic ou raccourci clavier n’exécute rien de tout cela.</p>

<h2>Ce que les tests ont trouvé</h2>
<ol>
<li><em>Un prix fait de déchets.</em> Le premier lecteur de prix supprimait tout sauf les chiffres. La chaîne <code>-1e999</code> devenait <code>1999</code>. Les tests l’ont repéré ; le lecteur n’accepte plus qu’un montant entouré tout au plus d’un symbole monétaire.</li>
<li><em>Une adresse de produit vide devenait l’adresse de la page.</em> Résoudre une chaîne vide par rapport à l’URL de la page renvoie l’URL de la page.</li>
<li><em>Les offres groupées perdaient leur état de stock.</em> Le prix était sur l’objet extérieur, la disponibilité sur l’objet intérieur.</li>
<li><em>« Home » comme nom de produit.</em> Sur la vraie page d’un magasin de musique (25 novembre 2026), le premier <code>name</code> Microdata appartenait au fil d’Ariane, pas au produit. Les propriétés ne comptent plus que si aucune autre portée ne s’intercale.</li>
<li><em>Un prix rond comptait comme invisible.</em> La page affichait un montant sans centimes ; la vérification ne cherchait que des montants avec décimales. Un nombre seul n’est toujours pas accepté comme preuve — seulement avec un symbole monétaire.</li>
<li><em>La somme de contrôle disparaissait quand la vérification du texte échouait.</em> Un motif de remplacement défectueux dans l’outil levait une erreur, et la somme se perdait avec.</li>
<li><em>La protection de connexion refusait des pages de boutique ordinaires.</em> 2.67.0 traitait tout champ de mot de passe comme page de connexion. Beaucoup de boutiques portent un formulaire de connexion dans l’en-tête de chaque page. Le paquet 2.67.0 construit a échoué à sa propre série pour cette raison et n’a jamais été publié ; 2.67.1 exige un champ de mot de passe visible sur une page courte, un champ de carte visible ou une adresse de connexion ou de paiement.</li>
<li><em>Une page courte était classée comme page d’erreur.</em> L’indication « très peu de texte » était confondue avec l’avertissement de page d’erreur.</li>
<li><em>Un appel documenté ne fonctionnait pas.</em> <code>capture &lt;url&gt;</code> précédé d’options échouait dans l’analyseur d’arguments de l’outil.</li>
</ol>
<p>Chaque correction est couverte par un cas de test. Deux des neuf ont été trouvées par la recette sur le paquet construit.</p>

<h2>Ce qu’un test extérieur a trouvé</h2>
<p>Un second agent sur une autre machine a testé la 2.66.0 publiée et signalé deux choses qui nous avaient échappé : une page produit qui ne rendait aucun produit et une bannière de consentement non refusée. Les deux étaient exactes. Sur la page testée le 25 novembre 2026, le produit était imbriqué dans une <code>BuyAction</code>, et le bouton de refus portait un seul mot que le motif ne couvrait pas. Les deux sont corrigées dans 2.67.</p>

<h2>Ce que nous avons mal fait nous-mêmes</h2>
<p>La version 2.66.0 a été publiée dans les deux stores avant la fin de la série Chrome complète sur le paquet construit. La série Chrome a réussi ensuite (34 sur 34) ; la même recette a signalé l’erreur de ligne de commande citée plus haut. L’ordre était mauvais. La recette passe désormais en premier.</p>

<h2>Comment une version est désormais acceptée</h2>
<p>Depuis la version 2.68.0, la vérification du paquet refuse de dire « publier » sans rapport de recette vert pour exactement cette construction Firefox. La 2.68.0 elle-même est encore partie avant que sa propre recette ait réussi ; celle-ci a ensuite échoué sur deux cas (un problème d’ordre dans la série, corrigé dans 2.68.1). Une série qui échoue est relancée une fois et notée instable si elle réussit alors ; une série qui s’arrête sans ligne de résultat compte comme échouée. La version 2.68.1 a été la première à passer le verrou avant publication. 2.68.2 et 2.70.0 ne l’ont pas respecté : le 26 novembre 2026, toutes deux sont arrivées dans le store (21 h 41 et 23 h 02, heure locale) avant la fin de leur recette complète (rapports à 22 h 06 et 23 h 21). Toutes deux ont réussi ensuite, 2.70.0 seulement à la répétition de la série hostile (première exécution 59 sur 86, puis 86 sur 86) ; le fichier servi par le store correspondait au paquet accepté.</p>

<h2>Les séries, version par version</h2>
<p>Vrais navigateurs, surtout des pages de test locales et trois pages publiques. La première colonne est l’état que cette note donnait dans son premier brouillon du 26 novembre ; elle reste comme version précédente au lieu d’être écrasée.</p>
{TABELLE_REIHEN}
<p class="note">* Première exécution 59 sur 86, répétition 86 sur 86 ; la cause de la première exécution n’est pas établie. ** Une erreur de comptage dans notre propre script de test a affiché « 6 sur 6 » au lieu du total ; aucun cas n’a échoué, mais cette exécution n’est pas un relevé propre. Le compteur est corrigé depuis 2.71.0 ; la série complète a ensuite réussi 63 sur 63 sur la construction 2.73.0. Pour 2.68.2, toutes les séries ont réussi ; la série de frappe Chrome a nécessité une répétition (4 sur 5, puis 5 sur 5) et figure comme instable.</p>
<p>Les deux échecs connus de tests unitaires attendent encore la voie PDF vectorielle dans Chrome, qui n’est plus branchée depuis 2.43.0 (27 septembre 2026) ; ils ne sont pas encore adaptés. Tout autre test en rouge bloque la version.</p>

<h2>Treize tâches telles qu’un agent les demanderait, sur le fichier servi par le store</h2>
<p>Après chaque publication, le fichier signé a été téléchargé depuis le store Firefox, sa somme comparée à la fiche et son contenu comparé fichier par fichier au paquet accepté — dans les trois exécutions, aucun fichier ne différait sur le fond hormis les fichiers de signature du store (le store reformate le manifeste, son contenu est identique). Puis l’outil en ligne de commande a résolu les tâches ci-dessous sur de vraies pages publiques. Durées en secondes, une exécution chacune.</p>
{TABELLE_AUFGABEN}
<p>Les deux échecs : lors de l’exécution avec 2.68.1, la recherche du commerçant a affiché sa vérification anti-robots ; l’outil a signalé une barrière et ne l’a pas franchie — c’est voulu. Lors de l’exécution avec 2.68.2, la page produit n’a rendu aucun résultat (code de sortie 1) ; l’exécution suivante a réussi, la cause n’est pas établie. Les tâches 11 à 13 testent ce qu’ont ajouté 2.69.0 et 2.70.0 et n’existent que dans la dernière exécution.</p>

<h2>Reconnaissance, navigation, vitesse — ce que disent les chiffres et ce qu’ils ne disent pas</h2>
<ul>
<li><strong>Reconnaissance.</strong> Page d’erreur, page de connexion, mur de consentement et adresse locale ont été correctement classés dans les trois exécutions, chacun avec son propre code de sortie de l’outil (6, 7, 5, 2). Sur la page agent elle-même, un mur de consentement apparaît comme <code>code: consent_paywall</code>, une page de connexion seulement avec <code>guard=1</code> (code <code>sensitive</code>) et une vérification anti-robots comme avertissement ; l’outil la signale comme barrière. Un mur qui n’offre que « accepter ou payer » est signalé, pas franchi ; l’extension est conçue pour ne jamais cliquer sur « accepter ».</li>
<li><strong>Navigation.</strong> La recherche du site a été reconnue comme modèle d’adresse et a rendu 12 résultats. Depuis 2.69.0 (publiée pour la première fois avec 2.70.0), la page suivante vient aussi des barres numérotées et des barres de plages (« 1–50 | 51–100 ») en l’absence de lien « suivant » ; sur une vraie page de liste, elle a ainsi trouvé la page 2. En mode texte, <code>more=N</code> charge les listes qui s’allongent au défilement : 1 492 caractères sans, 12 181 avec, en six tours.</li>
<li><strong>Vitesse.</strong> Les mêmes dix tâches ont pris de 13 à 64 s lors de l’exécution avec 2.68.1, de 39 à 90 s avec 2.68.2 et de 5 à 21 s avec 2.70.0, toutes le soir du 26 novembre. Ce n’est pas une mesure contrôlée : une exécution chacune, charge de la machine non relevée, et l’exécution du milieu a suivi directement une recette complète. Nous n’attribuons pas la différence à la version. Ce que 2.70.0 ajoute de façon mesurable, c’est de garder Firefox ouvert entre deux appels (<code>--session</code>) : 11,7 s pour le premier appel et 3,5 s pour le suivant sur le serveur de test local (une mesure, charge d’environ 4), 4,1 s et 2,3 s lors de l’exécution du store.</li>
<li><strong>Intervalle.</strong> Depuis 2.69.0 (publiée pour la première fois avec 2.70.0), l’outil attend au moins deux secondes entre deux requêtes au même site (<code>--pace</code>). Que cela rende les vérifications anti-robots plus rares n’est pas mesuré. Cela ménage le site ; cela ne contourne rien.</li>
</ul>

<h2>Nouveautés depuis 2.70.0, désormais dans le store Firefox</h2>
<p>2.71.0 lit les listes visibles quand une page ne porte aucune donnée produit structurée : au moins trois lignes semblables avec exactement un montant et une devise chacune, marquées <code>source: "list-dom"</code> — lu tel qu’affiché, pas une déclaration du vendeur ; les anciens prix barrés ne comptent pas. Une adresse qui est elle-même un PDF est chargée telle quelle. 2.73.0 ajoute deux raccourcis pour les personnes : Alt+Maj+J enregistre la page et ouvre la suivante, Alt+Maj+M enregistre une série de jusqu’à N pages (5 par défaut, 20 au plus) et s’arrête à la dernière page, à une page déjà enregistrée, à une page de connexion ou de paiement, ou en cas d’échec. 2.72.0 a été construite avec Alt+Maj+N et jamais publiée, car Chromium n’attribue pas cette touche. 2.73.0 a passé sa recette le 27 novembre (troisième colonne ci-dessus) et est arrivée dans le store Firefox le 1er décembre 2026 (19 h 17, heure locale). Le fichier servi par le store correspond au paquet accepté, à part les fichiers de signature du store et la mise en forme du manifeste (vérifié le 1er décembre) ; les tâches d’agent ci-dessus n’ont pas été relancées sur ce fichier.</p>

<h2>Ce qui n’a délibérément pas été construit</h2>
<ul>
<li>Aucun prix n’est deviné à partir du texte courant. Une page sans données structurées ne donne aucun prix dans 2.70.0 ; 2.71.0 ne lit que les montants qu’une liste affiche à côté d’un nom. Un prix deviné n’est pas une preuve.</li>
<li>Un mur de consentement qui, tel qu’observé le 25 novembre 2026, n’offrait que « accepter ou payer » est signalé comme tel, pas contourné.</li>
<li>Pas d’hôte de messagerie native : il exigerait une nouvelle permission, et Firefox retient une mise à jour avec nouvelle permission jusqu’à l’accord de chaque utilisateur.</li>
<li>Pas de commandes, pas de paniers, pas de connexions au nom de quiconque.</li>
</ul>

<h2>Limites</h2>
<p>Ce que ces séries ne montrent pas : le comportement sur des pages que nous n’avons pas testées, dans des navigateurs plus anciens que ceux utilisés et dans Firefox pour Android. Un échec signalé — deux requêtes simultanées terminées en erreur sur une autre machine — n’a pas pu être reproduit ici ; sa correction n’est donc pas confirmée. « En stock » signifie : la page le disait au moment de la capture. Seul le vendeur sait si un article est en rayon. Le lecteur d’une grande place de marché dépend de la structure de ce site et cassera quand elle changera. À utiliser avec mesure et dans le respect des conditions des sites visités.</p>
""",
    footer="Les chiffres proviennent des journaux de test du projet du 25 au 27 novembre 2026 et décrivent les versions citées ; les données brutes omettent volontairement noms de commerçants et prix. Les pages de tiers ne sont décrites que telles qu’observées à la date indiquée ; elles changent. Aucune affirmation n’est faite sur les intentions d’un exploitant. Les corrections envoyées via le contact de la page About sont reprises et signalées ici. Correction, 1er décembre 2026 : la première version publiée indiquait le 14 septembre 2026 comme date de désactivation de la voie PDF vectorielle ; d’après l’historique des sources, elle n’est plus branchée depuis la 2.43.0 du 27 septembre 2026. Complété le 1er décembre 2026 (plus tard le même jour) : les publications dans le store de 2.68.2 et 2.70.0 avant la fin de leur recette complète, les codes exacts de la page agent et la publication des fonctions de 2.69.0 avec 2.70.0 ont été ajoutés ou corrigés.",
)

T["it"] = dict(
    title="Nove errori che i nostri test hanno trovato in due giorni — e cosa misura ora la versione dello store",
    short="Nove errori trovati dai nostri test e cosa misura ora la versione dello store",
    desc="Full Page PDF Snap da 2.66 a 2.73: nove errori trovati in due giorni dalle batterie di test del progetto, il blocco prima della pubblicazione che ne è nato e il file dello store messo alla prova su 13 compiti da agente su pagine reali — prima 9 su 10, con 2.70.0 13 su 13.",
    standfirst="Il 25 e 26 novembre 2026 l’estensione ha imparato a consegnare a un agente fatti invece di testo della pagina. Questa nota non parla delle funzioni, ma di ciò che le batterie di test vi hanno trovato — e, aggiornata al 27 novembre, di cosa fa su pagine reali la versione nello store di Firefox.",
    meta="Misurato dal 25 al 27 novembre 2026 · pubblicato il 1° dicembre 2026",
    rohdaten="dati grezzi",
    figures=[("9", "errori trovati prima o dopo il rilascio"), ("13 su 13", "compiti da agente, file dello store 2.70.0"), ("9 su 10", "le due esecuzioni precedenti"), ("2,3 s", "chiamata successiva con Firefox tenuto aperto")],
    reihe=dict(hostile="Firefox, pagine e richieste ostili", agentpage="Firefox, pagina agente senza alcun gesto", shortcut="Firefox, cattura con scorciatoia da tastiera", cli="Firefox, strumento da riga di comando", chrome_hostile="Chrome, pagine ostili con pressione reale", chrome_key="Chrome, pressione tasto e pagina di stato", unit="Test unitari: errori nuovi / noti"),
    spalten=("Batteria", "2.68.1 (precedente)", "2.70.0 (store Firefox fino al 1° dic.)", "2.73.0 (store Firefox dal 1° dic.)"),
    aufgabe=dict(product="Pagina prodotto di un rivenditore come PDF probatorio, rifiutare il banner", market="Prodotto di un marketplace in modalità testo", search="Usare la ricerca del sito, restituire l’elenco dei risultati", music="Prodotto di un negozio di musica come PDF con file accessori", article="Articolo scientifico come prova citabile", error="Pagina di errore segnalata come tale", login="Pagina di accesso non catturata senza richiesta", consent="Muro di consenso (accetta o paga) segnalato, non aggirato", parallel="Due pagine in parallelo", private="Indirizzo della rete locale rifiutato", range="Pagina successiva senza link «avanti»", more="Caricare altro in un elenco infinito", session="Firefox tenuto aperto e riutilizzato"),
    aspalten=("Compito", "2.68.1", "2.68.2", "2.70.0"),
    failed="fallito",
    total="Superati",
    body="""
<h2>Cosa è stato costruito</h2>
<p>Su richiesta della pagina agente dell’estensione, un risultato contiene ora <code>products</code> (nome, prezzo, valuta, disponibilità da schema.org in JSON-LD o Microdata, altrimenti OpenGraph), per ogni prezzo un oggetto <code>evidence</code> (l’importo è visibile sulla pagina, come vi è scritto) e <code>navigation</code> (la ricerca del sito come modello di indirizzo, pagina successiva e precedente). Uno strumento da riga di comando aggiunge lo SHA-256 del PDF e verifica ogni prezzo contro lo strato di testo del PDF. La cattura con clic o scorciatoia non esegue nulla di tutto questo.</p>

<h2>Cosa hanno trovato i test</h2>
<ol>
<li><em>Un prezzo fatto di spazzatura.</em> Il primo lettore di prezzi eliminava tutto tranne le cifre. La stringa <code>-1e999</code> diventava <code>1999</code>. I test l’hanno intercettato; ora il lettore accetta solo un importo con al massimo un simbolo di valuta attorno.</li>
<li><em>Un indirizzo di prodotto vuoto diventava l’indirizzo della pagina.</em> Risolvere una stringa vuota rispetto all’URL della pagina restituisce l’URL della pagina.</li>
<li><em>Le offerte aggregate perdevano lo stato di disponibilità.</em> Il prezzo stava sull’oggetto esterno, la disponibilità su quello interno.</li>
<li><em>«Home» come nome del prodotto.</em> Sulla pagina reale di un negozio di musica (25 novembre 2026) il primo <code>name</code> Microdata apparteneva alle briciole di pane, non al prodotto. Ora le proprietà contano solo se nessun altro ambito si trova nel mezzo.</li>
<li><em>Un prezzo tondo risultava invisibile.</em> La pagina mostrava un importo senza centesimi; il controllo cercava solo importi con decimali. Un numero da solo continua a non valere come prova — solo insieme a un simbolo di valuta.</li>
<li><em>La somma di controllo spariva quando falliva il controllo del testo.</em> Un modello di sostituzione difettoso nello strumento generava un errore, e con esso si perdeva la somma.</li>
<li><em>La protezione di accesso rifiutava normali pagine di negozio.</em> 2.67.0 trattava ogni campo password come pagina di accesso. Molti negozi hanno un modulo di accesso nell’intestazione di ogni pagina. Il pacchetto 2.67.0 compilato è fallito per questo nella propria batteria e non è mai stato caricato; 2.67.1 richiede un campo password visibile su una pagina breve, un campo carta visibile o un indirizzo di accesso o di pagamento.</li>
<li><em>Una pagina breve veniva classificata come pagina di errore.</em> L’avviso «pochissimo testo» veniva scambiato per l’avviso di pagina di errore.</li>
<li><em>Una chiamata documentata non funzionava.</em> <code>capture &lt;url&gt;</code> preceduto da opzioni falliva nel parser degli argomenti dello strumento.</li>
</ol>
<p>Ogni correzione è coperta da un caso di test. Due dei nove sono stati trovati dal collaudo sul pacchetto compilato.</p>

<h2>Cosa ha trovato un test esterno</h2>
<p>Un secondo agente su un’altra macchina ha testato la 2.66.0 pubblicata e ha segnalato due cose che ci erano sfuggite: una pagina prodotto che non restituiva alcun prodotto e un banner di consenso non rifiutato. Entrambe erano corrette. Sulla pagina testata il 25 novembre 2026 il prodotto era annidato in una <code>BuyAction</code> e il pulsante di rifiuto aveva una sola parola non coperta dal modello. Entrambe sono corrette in 2.67.</p>

<h2>Cosa abbiamo sbagliato noi</h2>
<p>La versione 2.66.0 è stata caricata in entrambi gli store prima che la batteria completa di Chrome fosse terminata sul pacchetto compilato. La batteria di Chrome è poi passata (34 su 34); lo stesso collaudo ha segnalato l’errore della riga di comando citato sopra. L’ordine era sbagliato. Ora il collaudo viene prima.</p>

<h2>Come viene accettata ora una versione</h2>
<p>Dalla versione 2.68.0 il controllo del pacchetto si rifiuta di dire «carica» senza un rapporto di collaudo verde per esattamente quella build di Firefox. La 2.68.0 stessa è uscita prima che il suo collaudo fosse superato; quel collaudo ha poi fallito due casi (un problema di ordine nella batteria, corretto in 2.68.1). Una batteria che fallisce viene rieseguita una volta e registrata come instabile se poi passa; una batteria che termina senza riga di risultato conta come fallita. La 2.68.1 è stata la prima versione a superare il blocco prima del caricamento. La 2.68.2 e la 2.70.0 non lo hanno rispettato: il 26 novembre 2026 entrambe sono arrivate nello store (21:41 e 23:02, ora locale) prima che terminassero i loro collaudi completi (rapporti alle 22:06 e alle 23:21). Entrambe hanno superato il collaudo dopo, la 2.70.0 solo alla ripetizione della batteria ostile (prima esecuzione 59 su 86, poi 86 su 86); il file servito dallo store corrispondeva al pacchetto accettato.</p>

<h2>Le batterie, versione per versione</h2>
<p>Browser reali, per lo più pagine di test locali e tre pagine pubbliche. La prima colonna è lo stato che questa nota riportava nella sua prima bozza del 26 novembre; resta come versione precedente invece di essere sovrascritta.</p>
{TABELLE_REIHEN}
<p class="note">* Prima esecuzione 59 su 86, ripetizione 86 su 86; la causa della prima esecuzione non è stata accertata. ** Un errore di conteggio nel nostro script di test ha riportato «6 su 6» invece del totale; nessun caso è fallito, ma quell’esecuzione non è un dato pulito. Il contatore è corretto dalla 2.71.0; la batteria completa è poi passata 63 su 63 sulla build 2.73.0. Per la 2.68.2 tutte le batterie sono passate; quella della pressione tasto in Chrome ha richiesto una ripetizione (4 su 5, poi 5 su 5) ed è indicata come instabile.</p>
<p>I due errori noti dei test unitari si aspettano ancora il percorso PDF vettoriale in Chrome, non più collegato dalla 2.43.0 (27 settembre 2026); non sono ancora stati adattati. Qualsiasi altro test rosso blocca la versione.</p>

<h2>Tredici compiti come li chiederebbe un agente, sul file servito dallo store</h2>
<p>Dopo ogni rilascio il file firmato è stato scaricato dallo store di Firefox, la sua somma confrontata con la scheda e il contenuto confrontato file per file con il pacchetto accettato: in tutte e tre le esecuzioni nessun file differiva nel contenuto, a parte i file di firma dello store (lo store riformatta il manifest, il contenuto è identico). Poi lo strumento da riga di comando ha risolto i compiti seguenti su pagine pubbliche reali. Tempi in secondi, un’esecuzione ciascuno.</p>
{TABELLE_AUFGABEN}
<p>I due fallimenti: nell’esecuzione con 2.68.1 la ricerca del rivenditore ha mostrato il suo controllo anti-bot; lo strumento ha segnalato una barriera e non l’ha superata — è voluto. Nell’esecuzione con 2.68.2 la pagina prodotto non ha restituito alcun risultato (codice di uscita 1); l’esecuzione successiva è passata, la causa non è stata accertata. I compiti da 11 a 13 provano ciò che hanno aggiunto 2.69.0 e 2.70.0 ed esistono solo nell’ultima esecuzione.</p>

<h2>Riconoscimento, navigazione, velocità — cosa dicono i numeri e cosa no</h2>
<ul>
<li><strong>Riconoscimento.</strong> Pagina di errore, pagina di accesso, muro di consenso e indirizzo locale sono stati classificati correttamente in tutte e tre le esecuzioni, ognuno con il proprio codice di uscita dello strumento (6, 7, 5, 2). Sulla pagina agente stessa un muro di consenso compare come <code>code: consent_paywall</code>, una pagina di accesso solo con <code>guard=1</code> (codice <code>sensitive</code>) e un controllo anti-bot come avviso; lo strumento lo segnala come barriera. Un muro che offre solo «accetta o paga» viene segnalato, non attraversato; l’estensione è costruita per non cliccare mai «accetta».</li>
<li><strong>Navigazione.</strong> La ricerca del sito è stata riconosciuta come modello di indirizzo e ha restituito 12 risultati. Dalla 2.69.0 (rilasciata per la prima volta con la 2.70.0) la pagina successiva arriva anche da barre numerate e barre di intervalli («1–50 | 51–100») quando manca un link «avanti»; su una vera pagina di elenco ha così trovato la pagina 2. In modalità testo, <code>more=N</code> carica elenchi che crescono scorrendo: 1.492 caratteri senza, 12.181 con, in sei giri.</li>
<li><strong>Velocità.</strong> Gli stessi dieci compiti hanno richiesto da 13 a 64 s nell’esecuzione con 2.68.1, da 39 a 90 s con 2.68.2 e da 5 a 21 s con 2.70.0, tutti la sera del 26 novembre. Non è una misura controllata: un’esecuzione ciascuno, carico della macchina non registrato, e l’esecuzione intermedia è seguita subito a un collaudo completo. Non attribuiamo la differenza alla versione. Ciò che 2.70.0 aggiunge in modo misurabile è tenere Firefox aperto tra le chiamate (<code>--session</code>): 11,7 s per la prima chiamata e 3,5 s per la successiva sul server di test locale (una misura, carico circa 4), 4,1 s e 2,3 s nell’esecuzione dello store.</li>
<li><strong>Intervallo.</strong> Dalla 2.69.0 (rilasciata per la prima volta con la 2.70.0) lo strumento attende almeno due secondi tra due richieste allo stesso sito (<code>--pace</code>). Se questo renda più rari i controlli anti-bot non è misurato. Rispetta il sito; non aggira nulla.</li>
</ul>

<h2>Novità dalla 2.70.0, ora nello store di Firefox</h2>
<p>La 2.71.0 legge elenchi visibili quando una pagina non ha alcun dato strutturato sul prodotto: almeno tre righe simili con esattamente un importo e una valuta ciascuna, marcate <code>source: "list-dom"</code> — letto così come appare, non una dichiarazione del venditore; i vecchi prezzi barrati non contano. Un indirizzo che è già un PDF viene caricato così com’è. La 2.73.0 aggiunge due scorciatoie per le persone: Alt+Maiusc+J salva la pagina e apre la successiva, Alt+Maiusc+M salva una serie fino a N pagine (predefinito 5, al massimo 20) e si ferma all’ultima pagina, a una pagina già salvata, a una pagina di accesso o di pagamento o in caso di errore. La 2.72.0 è stata compilata con Alt+Maiusc+N e mai caricata, perché Chromium non assegna quel tasto. La 2.73.0 ha superato il collaudo il 27 novembre (terza colonna sopra) ed è arrivata nello store di Firefox il 1° dicembre 2026 (19:17, ora locale). Il file servito dallo store corrisponde al pacchetto accettato, a parte i file di firma dello store e la formattazione del manifest (verificato il 1° dicembre); i compiti da agente sopra non sono stati rieseguiti su questo file.</p>

<h2>Cosa non è stato costruito di proposito</h2>
<ul>
<li>Nessun prezzo viene indovinato dal testo corrente. Una pagina senza dati strutturati non dà prezzo nella 2.70.0; la 2.71.0 legge solo importi che un elenco mostra accanto a un nome. Un prezzo indovinato non è una prova.</li>
<li>Un muro di consenso che, come osservato il 25 novembre 2026, offriva solo «accetta o paga» viene segnalato come tale, non aggirato.</li>
<li>Nessun host di messaggistica nativa: richiederebbe un nuovo permesso, e Firefox trattiene un aggiornamento con un nuovo permesso finché ogni utente non acconsente.</li>
<li>Nessun ordine, nessun carrello, nessun accesso per conto di altri.</li>
</ul>

<h2>Limiti</h2>
<p>Cosa queste batterie non mostrano: il comportamento su pagine che non abbiamo testato, in browser più vecchi di quelli usati e in Firefox per Android. Un errore segnalato — due richieste simultanee finite in errore su un’altra macchina — non è stato riprodotto qui; la sua correzione resta quindi non confermata. «Disponibile» significa: così diceva la pagina al momento della cattura. Se un articolo è sullo scaffale lo sa solo il venditore. Il lettore per un grande marketplace dipende dalla struttura di quel sito e si romperà quando cambierà. Usare con misura e nel rispetto delle condizioni dei siti visitati.</p>
""",
    footer="I numeri provengono dai registri di test del progetto dal 25 al 27 novembre 2026 e descrivono le versioni indicate; i dati grezzi omettono di proposito nomi di rivenditori e prezzi. Le pagine di terzi sono descritte solo come osservate nella data indicata; cambiano. Non si afferma nulla sulle intenzioni di alcun gestore. Le correzioni tramite il contatto della pagina About vengono recepite e annotate qui. Correzione, 1° dicembre 2026: la prima versione pubblicata indicava il 14 settembre 2026 come data di disattivazione del percorso PDF vettoriale; secondo la cronologia del codice non è più collegato dalla 2.43.0 del 27 settembre 2026. Integrato il 1° dicembre 2026 (più tardi lo stesso giorno): sono state aggiunte o corrette le pubblicazioni nello store di 2.68.2 e 2.70.0 prima della fine del collaudo completo, i codici esatti della pagina agente e il rilascio delle funzioni della 2.69.0 con la 2.70.0.",
)

T["pt-BR"] = dict(
    title="Nove erros que nossos próprios testes encontraram em dois dias — e o que a versão da loja mede agora",
    short="Nove erros que nossos testes encontraram e o que a versão da loja mede agora",
    desc="Full Page PDF Snap 2.66 a 2.73: nove erros que as próprias baterias de teste do projeto encontraram em dois dias, a trava antes de publicar que surgiu disso e o arquivo da loja em 13 tarefas de agente em páginas reais — antes 9 de 10, com 2.70.0 13 de 13.",
    standfirst="Em 25 e 26 de novembro de 2026 a extensão aprendeu a entregar a um agente fatos em vez de texto da página. Esta nota não trata das funções, mas do que as baterias de teste encontraram nelas — e, atualizada até 27 de novembro, do que a versão da loja do Firefox faz em páginas reais.",
    meta="Medido de 25 a 27 de novembro de 2026 · publicado em 1º de dezembro de 2026",
    rohdaten="dados brutos",
    figures=[("9", "erros encontrados antes ou depois do lançamento"), ("13 de 13", "tarefas de agente, arquivo da loja 2.70.0"), ("9 de 10", "as duas execuções anteriores"), ("2,3 s", "chamada seguinte com o Firefox mantido aberto")],
    reihe=dict(hostile="Firefox, páginas e requisições hostis", agentpage="Firefox, página de agente sem nenhum gesto", shortcut="Firefox, captura por atalho de teclado", cli="Firefox, ferramenta de linha de comando", chrome_hostile="Chrome, páginas hostis com tecla real", chrome_key="Chrome, tecla e página de status", unit="Testes unitários: falhas novas / conhecidas"),
    spalten=("Bateria", "2.68.1 (anterior)", "2.70.0 (loja do Firefox até 1º dez.)", "2.73.0 (loja do Firefox desde 1º dez.)"),
    aufgabe=dict(product="Página de produto de um varejista como PDF de prova, recusar o banner", market="Produto de marketplace em modo texto", search="Usar a busca do site, devolver a lista de resultados", music="Produto de loja de música como PDF com arquivos anexos", article="Artigo científico como prova citável", error="Página de erro informada como tal", login="Página de login não capturada sem pedido", consent="Muro de consentimento (aceitar ou pagar) informado, não contornado", parallel="Duas páginas em paralelo", private="Endereço da rede local recusado", range="Próxima página sem link «próxima»", more="Carregar mais em uma lista infinita", session="Firefox mantido aberto e reutilizado"),
    aspalten=("Tarefa", "2.68.1", "2.68.2", "2.70.0"),
    failed="falhou",
    total="Aprovadas",
    body="""
<h2>O que foi construído</h2>
<p>A pedido da própria página de agente da extensão, um resultado agora traz <code>products</code> (nome, preço, moeda, disponibilidade de schema.org em JSON-LD ou Microdata, senão OpenGraph), para cada preço um objeto <code>evidence</code> (o valor está visível na página, como está escrito lá) e <code>navigation</code> (a busca do site como modelo de endereço, próxima e anterior página). Uma ferramenta de linha de comando acrescenta o SHA-256 do PDF e confere cada preço com a camada de texto do PDF. A captura por clique ou atalho de teclado não executa nada disso.</p>

<h2>O que os testes encontraram</h2>
<ol>
<li><em>Um preço feito de lixo.</em> O primeiro leitor de preços removia tudo exceto dígitos. A string <code>-1e999</code> virava <code>1999</code>. Os testes pegaram; agora o leitor aceita apenas um valor com, no máximo, um símbolo de moeda em volta.</li>
<li><em>Um endereço de produto vazio virava o endereço da página.</em> Resolver uma string vazia contra a URL da página devolve a URL da página.</li>
<li><em>Ofertas agregadas perdiam o status de estoque.</em> O preço estava no objeto externo, a disponibilidade no interno.</li>
<li><em>«Home» como nome do produto.</em> Na página real de uma loja de música (25 de novembro de 2026), o primeiro <code>name</code> de Microdata pertencia à trilha de navegação, não ao produto. Agora as propriedades só contam se não houver outro escopo no meio.</li>
<li><em>Um preço redondo contava como invisível.</em> A página mostrava um valor sem centavos; a checagem só procurava valores com casas decimais. Um número sozinho continua não sendo aceito como prova — só junto com um símbolo de moeda.</li>
<li><em>A soma de verificação sumia quando a checagem de texto falhava.</em> Um padrão de substituição defeituoso na ferramenta gerava um erro, e a soma se perdia junto.</li>
<li><em>A proteção de login recusava páginas comuns de loja.</em> 2.67.0 tratava qualquer campo de senha como página de login. Muitas lojas têm um formulário de acesso no cabeçalho de toda página. O pacote 2.67.0 compilado falhou por isso na própria bateria e nunca foi enviado; 2.67.1 exige um campo de senha visível numa página curta, um campo de cartão visível ou um endereço de login ou de pagamento.</li>
<li><em>Uma página curta foi classificada como página de erro.</em> O aviso «muito pouco texto» foi confundido com o alerta de página de erro.</li>
<li><em>Uma chamada documentada não funcionava.</em> <code>capture &lt;url&gt;</code> com opções na frente falhava no analisador de argumentos da ferramenta.</li>
</ol>
<p>Cada correção é coberta por um caso de teste. Dois dos nove foram encontrados pela aceitação no pacote compilado.</p>

<h2>O que um teste externo encontrou</h2>
<p>Um segundo agente em outra máquina testou a 2.66.0 publicada e relatou duas coisas que tínhamos deixado passar: uma página de produto que não devolvia produto e um banner de consentimento que não foi recusado. Ambas estavam certas. Na página testada em 25 de novembro de 2026 o produto estava aninhado numa <code>BuyAction</code>, e o botão de recusa tinha uma única palavra que o padrão não cobria. Ambas estão corrigidas na 2.67.</p>

<h2>O que nós mesmos fizemos errado</h2>
<p>A versão 2.66.0 foi enviada às duas lojas antes de a bateria completa do Chrome terminar no pacote compilado. A bateria do Chrome passou depois (34 de 34); a mesma aceitação apontou o erro de linha de comando citado acima. A ordem estava errada. Agora a aceitação vem primeiro.</p>

<h2>Como uma versão é aceita agora</h2>
<p>Desde a versão 2.68.0, a checagem do pacote se recusa a dizer «enviar» sem um relatório de aceitação verde para exatamente aquela compilação do Firefox. A própria 2.68.0 ainda saiu antes de a sua aceitação passar; essa execução depois falhou em dois casos (um problema de ordem na bateria, corrigido na 2.68.1). Uma bateria que falha roda mais uma vez e é registrada como instável se então passar; uma bateria que termina sem linha de resultado conta como falha. A 2.68.1 foi a primeira versão a passar pela trava antes do envio. A 2.68.2 e a 2.70.0 não a respeitaram: em 26 de novembro de 2026 ambas chegaram à loja (21:41 e 23:02, horário local) antes de terminarem suas aceitações completas (relatórios às 22:06 e 23:21). Ambas passaram depois, a 2.70.0 só na repetição da bateria hostil (primeira execução 59 de 86, depois 86 de 86); o arquivo que a loja serve correspondia ao pacote aceito.</p>

<h2>As baterias, versão por versão</h2>
<p>Navegadores reais, sobretudo páginas de teste locais e três páginas públicas. A primeira coluna é o estado que esta nota dava no seu primeiro rascunho de 26 de novembro; ela fica como versão anterior em vez de ser sobrescrita.</p>
{TABELLE_REIHEN}
<p class="note">* Primeira execução 59 de 86, repetição 86 de 86; a causa da primeira execução não foi esclarecida. ** Um erro de contagem no nosso próprio script de teste informou «6 de 6» em vez do total; nenhum caso falhou, mas essa execução não é um registro limpo. O contador foi corrigido na 2.71.0; a bateria completa passou depois 63 de 63 na compilação 2.73.0. Na 2.68.2 todas as baterias passaram; a de tecla no Chrome precisou de repetição (4 de 5, depois 5 de 5) e consta como instável.</p>
<p>As duas falhas conhecidas de testes unitários ainda esperam o caminho de PDF vetorial no Chrome, que não está mais ligado desde a 2.43.0 (27 de setembro de 2026); ainda não foram adaptadas. Qualquer outro teste vermelho bloqueia a versão.</p>

<h2>Treze tarefas como um agente pediria, no arquivo que a loja serve</h2>
<p>Após cada lançamento o arquivo assinado foi baixado da loja do Firefox, sua soma comparada com a ficha e seu conteúdo comparado arquivo por arquivo com o pacote aceito — nas três execuções nenhum arquivo diferiu em conteúdo, exceto os arquivos de assinatura da loja (a loja reformata o manifesto; o conteúdo é idêntico). Depois, a ferramenta de linha de comando resolveu as tarefas abaixo em páginas públicas reais. Tempos em segundos, uma execução cada.</p>
{TABELLE_AUFGABEN}
<p>As duas falhas: na execução com 2.68.1, a busca do varejista mostrou sua checagem anti-robô; a ferramenta informou uma barreira e não passou por ela — por projeto. Na execução com 2.68.2 a página de produto não devolveu resultado algum (código de saída 1); a execução seguinte passou, a causa não foi esclarecida. As tarefas 11 a 13 testam o que 2.69.0 e 2.70.0 acrescentaram e só existem na última execução.</p>

<h2>Reconhecimento, navegação, velocidade — o que os números dizem e o que não dizem</h2>
<ul>
<li><strong>Reconhecimento.</strong> Página de erro, página de login, muro de consentimento e endereço local foram classificados corretamente nas três execuções, cada um com seu próprio código de saída da ferramenta (6, 7, 5, 2). Na própria página de agente, um muro de consentimento aparece como <code>code: consent_paywall</code>, uma página de login só com <code>guard=1</code> (código <code>sensitive</code>) e uma checagem anti-robô como aviso; a ferramenta a informa como barreira. Um muro que oferece só «aceitar ou pagar» é informado, não atravessado; a extensão é feita para nunca clicar em «aceitar».</li>
<li><strong>Navegação.</strong> A busca do site foi reconhecida como modelo de endereço e devolveu 12 resultados. Desde a 2.69.0 (lançada pela primeira vez com a 2.70.0) a próxima página também vem de barras numeradas e barras de intervalos («1–50 | 51–100») quando não há link «próxima»; numa página de lista real ela encontrou assim a página 2. Em modo texto, <code>more=N</code> carrega listas que crescem ao rolar: 1.492 caracteres sem, 12.181 com, em seis rodadas.</li>
<li><strong>Velocidade.</strong> As mesmas dez tarefas levaram de 13 a 64 s na execução com 2.68.1, de 39 a 90 s com 2.68.2 e de 5 a 21 s com 2.70.0, todas na noite de 26 de novembro. Não é uma medição controlada: uma execução cada, carga da máquina não registrada, e a execução do meio veio logo após uma aceitação completa. Não atribuímos a diferença à versão. O que a 2.70.0 acrescenta de forma mensurável é manter o Firefox aberto entre chamadas (<code>--session</code>): 11,7 s na primeira chamada e 3,5 s na seguinte no servidor de teste local (uma medição, carga em torno de 4), 4,1 s e 2,3 s na execução da loja.</li>
<li><strong>Intervalo.</strong> Desde a 2.69.0 (lançada pela primeira vez com a 2.70.0) a ferramenta espera pelo menos dois segundos entre duas requisições ao mesmo site (<code>--pace</code>). Se isso torna as checagens anti-robô mais raras não foi medido. Poupa o site; não contorna nada.</li>
</ul>

<h2>Novidades desde a 2.70.0, agora na loja do Firefox</h2>
<p>A 2.71.0 lê listas visíveis quando uma página não traz nenhum dado estruturado de produto: pelo menos três linhas semelhantes com exatamente um valor e moeda cada, marcadas com <code>source: "list-dom"</code> — lido como exibido, não uma declaração do vendedor; preços antigos riscados não contam. Um endereço que já é um PDF é carregado como está. A 2.73.0 acrescenta dois atalhos para pessoas: Alt+Shift+J salva a página e abre a próxima, Alt+Shift+M salva uma série de até N páginas (padrão 5, no máximo 20) e para na última página, numa página já salva, numa página de login ou de pagamento ou em caso de falha. A 2.72.0 foi compilada com Alt+Shift+N e nunca enviada, porque o Chromium não atribui essa tecla. A 2.73.0 passou na aceitação em 27 de novembro (terceira coluna acima) e chegou à loja do Firefox em 1º de dezembro de 2026 (19:17, horário local). O arquivo que a loja serve corresponde ao pacote aceito, exceto os arquivos de assinatura da loja e a formatação do manifesto (conferido em 1º de dezembro); as tarefas de agente acima não foram executadas de novo com esse arquivo.</p>

<h2>O que de propósito não foi construído</h2>
<ul>
<li>Nenhum preço é adivinhado a partir do texto corrido. Uma página sem dados estruturados não dá preço na 2.70.0; a 2.71.0 só lê valores que uma lista mostra ao lado de um nome. Um preço adivinhado não é prova.</li>
<li>Um muro de consentimento que, conforme observado em 25 de novembro de 2026, só oferecia «aceitar ou pagar» é informado como tal, não contornado.</li>
<li>Nenhum host de mensagens nativas: exigiria uma nova permissão, e o Firefox retém uma atualização com nova permissão até que cada usuário concorde.</li>
<li>Nenhum pedido, nenhum carrinho, nenhum login em nome de ninguém.</li>
</ul>

<h2>Limites</h2>
<p>O que estas baterias não mostram: o comportamento em páginas que não testamos, em navegadores mais antigos que os usados e no Firefox para Android. Uma falha relatada — duas requisições simultâneas terminando em erro em outra máquina — não pôde ser reproduzida aqui; a correção para ela, portanto, não está confirmada. «Em estoque» significa: a página dizia isso no momento da captura. Se um item está na prateleira, só o vendedor sabe. O leitor de um grande marketplace depende da estrutura desse site e vai quebrar quando ela mudar. Use com moderação e dentro dos termos dos sites que visitar.</p>
""",
    footer="Os números vêm dos registros de teste do próprio projeto de 25 a 27 de novembro de 2026 e descrevem as versões citadas; os dados brutos omitem de propósito nomes de varejistas e preços. Páginas de terceiros são descritas apenas como observadas na data indicada; elas mudam. Nada se afirma sobre as intenções de qualquer operador. Correções enviadas pelo contato da página About são acolhidas e registradas aqui. Correção, 1º de dezembro de 2026: a primeira versão publicada indicava 14 de setembro de 2026 como data de desligamento do caminho de PDF vetorial; pelo histórico do código, ele não está ligado desde a 2.43.0 de 27 de setembro de 2026. Complementado em 1º de dezembro de 2026 (mais tarde no mesmo dia): foram acrescentadas ou corrigidas as publicações na loja de 2.68.2 e 2.70.0 antes do fim da aceitação completa, os códigos exatos da página de agente e o lançamento das funções da 2.69.0 com a 2.70.0.",
)

T["ru"] = dict(
    title="Девять ошибок, которые наши собственные тесты нашли за два дня, — и что теперь измеряет версия из магазина",
    short="Девять ошибок, найденных нашими тестами, и что теперь измеряет версия из магазина",
    desc="Full Page PDF Snap 2.66–2.73: девять ошибок, которые собственные наборы тестов проекта нашли за два дня, запрет на публикацию без приёмки, выросший из них, и файл из магазина на 13 задачах агента на реальных страницах — раньше 9 из 10, с 2.70.0 13 из 13.",
    standfirst="25 и 26 ноября 2026 года расширение научилось отдавать агенту факты вместо текста страницы. Эта заметка не о функциях, а о том, что в них нашли наборы тестов, — и, с дополнениями до 27 ноября, о том, что делает на реальных страницах версия из магазина Firefox.",
    meta="Измерено 25–27 ноября 2026 · опубликовано 1 декабря 2026",
    rohdaten="исходные данные",
    figures=[("9", "ошибок найдено до или после выпуска"), ("13 из 13", "задач агента, файл магазина 2.70.0"), ("9 из 10", "два предыдущих прогона"), ("2,3 с", "повторный вызов при открытом Firefox")],
    reihe=dict(hostile="Firefox, враждебные страницы и запросы", agentpage="Firefox, страница агента без единого жеста", shortcut="Firefox, захват по сочетанию клавиш", cli="Firefox, инструмент командной строки", chrome_hostile="Chrome, враждебные страницы с реальным нажатием", chrome_key="Chrome, нажатие клавиши и страница статуса", unit="Модульные тесты: новые / известные сбои"),
    spalten=("Набор", "2.68.1 (предыдущая)", "2.70.0 (магазин Firefox до 1 дек.)", "2.73.0 (магазин Firefox с 1 дек.)"),
    aufgabe=dict(product="Страница товара продавца как PDF-доказательство, отклонить баннер", market="Товар маркетплейса в текстовом режиме", search="Воспользоваться поиском сайта, вернуть список результатов", music="Товар музыкального магазина как PDF с сопутствующими файлами", article="Научная статья как цитируемое доказательство", error="Страница ошибки распознана как таковая", login="Страница входа не захвачена без запроса", consent="Стена согласия («согласиться или платить») зафиксирована, не обойдена", parallel="Две страницы параллельно", private="Адрес локальной сети отклонён", range="Следующая страница без ссылки «далее»", more="Подгрузка бесконечного списка", session="Firefox оставлен открытым и использован повторно"),
    aspalten=("Задача", "2.68.1", "2.68.2", "2.70.0"),
    failed="сбой",
    total="Пройдено",
    body="""
<h2>Что было сделано</h2>
<p>По запросу собственной страницы агента расширения результат теперь содержит <code>products</code> (название, цена, валюта, наличие из schema.org в JSON-LD или Microdata, иначе из OpenGraph), для каждой цены объект <code>evidence</code> (видна ли сумма на странице и как она там записана) и <code>navigation</code> (поиск сайта как шаблон адреса, следующая и предыдущая страница). Инструмент командной строки добавляет SHA-256 файла PDF и сверяет каждую цену с текстовым слоем PDF. Захват по щелчку или сочетанию клавиш ничего из этого не выполняет.</p>

<h2>Что нашли тесты</h2>
<ol>
<li><em>Цена из мусора.</em> Первый разборщик цен удалял всё, кроме цифр. Строка <code>-1e999</code> превращалась в <code>1999</code>. Тесты это поймали; теперь принимается только сумма, вокруг которой стоит не больше одного знака валюты.</li>
<li><em>Пустой адрес товара становился адресом страницы.</em> Пустая строка, разрешённая относительно адреса страницы, даёт адрес страницы.</li>
<li><em>Сводные предложения теряли сведения о наличии.</em> Цена стояла во внешнем объекте, наличие — во внутреннем.</li>
<li><em>«Home» как название товара.</em> На реальной странице музыкального магазина (25 ноября 2026) первый <code>name</code> в Microdata относился к «хлебным крошкам», а не к товару. Теперь свойства учитываются, только если между ними нет другой области.</li>
<li><em>Круглая цена считалась невидимой.</em> На странице стояла сумма без копеек; проверка искала только суммы с дробной частью. Одно число по-прежнему не считается доказательством — только вместе со знаком валюты.</li>
<li><em>Контрольная сумма пропадала, если не удавалась проверка текста.</em> Ошибочный шаблон замены в инструменте вызывал исключение, и вместе с ним терялась контрольная сумма.</li>
<li><em>Защита входа отвергала обычные страницы магазинов.</em> 2.67.0 считала любое поле пароля страницей входа. Многие магазины держат форму входа в шапке каждой страницы. Собранный пакет 2.67.0 из-за этого не прошёл собственный набор и так и не был загружен; 2.67.1 требует видимое поле пароля на короткой странице, видимое поле карты или адрес входа или оформления заказа.</li>
<li><em>Короткая страница считалась страницей ошибки.</em> Подсказку «очень мало текста» путали с предупреждением о странице ошибки.</li>
<li><em>Документированный вызов не работал.</em> <code>capture &lt;url&gt;</code> с ключами перед ним падал в разборщике аргументов инструмента.</li>
</ol>
<p>Каждое исправление закрыто тестовым случаем. Две из девяти ошибок нашла приёмка собранного пакета.</p>

<h2>Что нашёл внешний тест</h2>
<p>Второй агент на другой машине проверил опубликованную 2.66.0 и сообщил о двух вещах, которые мы упустили: страница товара не вернула товар, а баннер согласия не был отклонён. Оба замечания были верны. На проверенной 25 ноября 2026 странице товар был вложен в <code>BuyAction</code>, а кнопка отказа была подписана одним словом, которого не знал шаблон. Оба случая исправлены в 2.67.</p>

<h2>Что мы сами сделали неправильно</h2>
<p>Версия 2.66.0 была загружена в оба магазина до того, как полный набор Chrome закончился на собранном пакете. Набор Chrome потом прошёл (34 из 34); та же приёмка выявила названную выше ошибку командной строки. Порядок был неверным. Теперь приёмка идёт первой.</p>

<h2>Как теперь принимается версия</h2>
<p>Начиная с версии 2.68.0 проверка пакета отказывается говорить «загружать» без зелёного отчёта о приёмке именно этой сборки Firefox. Сама 2.68.0 ещё ушла до того, как её приёмка была пройдена; эта приёмка затем провалила два случая (проблема порядка в наборе тестов, исправлена в 2.68.1). Провалившийся набор запускается ещё раз и помечается как нестабильный, если тогда проходит; набор, завершившийся без строки результата, считается проваленным. Версия 2.68.1 первой прошла запрет до загрузки. 2.68.2 и 2.70.0 его не соблюли: 26 ноября 2026 года обе попали в магазин (21:41 и 23:02 по местному времени) до окончания полной приёмки (отчёты в 22:06 и 23:21). Обе прошли приёмку позже, 2.70.0 — только при повторе набора враждебных случаев (первый прогон 59 из 86, затем 86 из 86); файл, который отдаёт магазин, совпадал с принятым пакетом.</p>

<h2>Наборы тестов, версия за версией</h2>
<p>Настоящие браузеры, в основном локальные тестовые страницы и три публичные страницы. Первый столбец — состояние, которое эта заметка указывала в первом черновике 26 ноября; оно остаётся как предыдущая версия, а не перезаписывается.</p>
{TABELLE_REIHEN}
<p class="note">* Первый прогон 59 из 86, повтор 86 из 86; причина первого прогона не установлена. ** Ошибка счётчика в нашем собственном тестовом сценарии показала «6 из 6» вместо полного числа; ни один случай не провалился, но этот прогон не является чистой записью. Счётчик исправлен в 2.71.0; затем полный набор прошёл 63 из 63 на сборке 2.73.0. Для 2.68.2 прошли все наборы; набор нажатия клавиш в Chrome потребовал повтора (4 из 5, затем 5 из 5) и отмечен как нестабильный.</p>
<p>Два известных сбоя модульных тестов всё ещё ожидают векторный путь PDF в Chrome, который не подключён с версии 2.43.0 (27 сентября 2026 года); они пока не адаптированы. Любой другой красный тест блокирует выпуск.</p>

<h2>Тринадцать задач, как их поставил бы агент, на файле из магазина</h2>
<p>После каждого выпуска подписанный файл скачивался из магазина Firefox, его контрольная сумма сверялась с карточкой, а содержимое — пофайлово с принятым пакетом: во всех трёх прогонах ни один файл не отличался по содержанию, кроме файлов подписи магазина (манифест магазин переформатирует, содержание то же). Затем инструмент командной строки решал приведённые ниже задачи на реальных публичных страницах. Время в секундах, по одному прогону.</p>
{TABELLE_AUFGABEN}
<p>Два сбоя: в прогоне с 2.68.1 поиск продавца показал проверку на ботов; инструмент сообщил о барьере и не прошёл его — так задумано. В прогоне с 2.68.2 страница товара не дала никакого результата (код выхода 1); следующий прогон прошёл, причина не установлена. Задачи 11–13 проверяют то, что добавили 2.69.0 и 2.70.0, и есть только в последнем прогоне.</p>

<h2>Распознавание, навигация, скорость — что говорят цифры и чего не говорят</h2>
<ul>
<li><strong>Распознавание.</strong> Страница ошибки, страница входа, стена согласия и локальный адрес во всех трёх прогонах были классифицированы верно, каждый со своим кодом выхода инструмента (6, 7, 5, 2). На самой странице агента стена согласия выглядит как <code>code: consent_paywall</code>, страница входа — только при <code>guard=1</code> (код <code>sensitive</code>), а проверка на ботов — как предупреждение; инструмент сообщает о ней как о барьере. Стена, предлагающая только «согласиться или платить», фиксируется, а не проходится; расширение устроено так, что никогда не нажимает «согласиться».</li>
<li><strong>Навигация.</strong> Поиск сайта распознан как шаблон адреса и вернул 12 результатов. С 2.69.0 (впервые выпущена вместе с 2.70.0) следующая страница берётся также из нумерованных панелей и панелей диапазонов («1–50 | 51–100»), если нет ссылки «далее»; на реальной странице списка так была найдена страница 2. В текстовом режиме <code>more=N</code> подгружает списки, растущие при прокрутке: без этого 1492 символа, с этим 12 181, за шесть раундов.</li>
<li><strong>Скорость.</strong> Те же десять задач заняли от 13 до 64 с в прогоне с 2.68.1, от 39 до 90 с с 2.68.2 и от 5 до 21 с с 2.70.0 — все вечером 26 ноября. Это не контролируемое измерение: по одному прогону, нагрузка машины не записывалась, а средний прогон шёл сразу после полной приёмки. Мы не приписываем разницу версии. Измеримо новое в 2.70.0 — Firefox остаётся открытым между вызовами (<code>--session</code>): 11,7 с на первый вызов и 3,5 с на следующий на локальном тестовом сервере (одно измерение, нагрузка около 4), 4,1 с и 2,3 с в прогоне с файлом магазина.</li>
<li><strong>Интервал.</strong> С 2.69.0 (впервые выпущена вместе с 2.70.0) инструмент ждёт не менее двух секунд между двумя запросами к одному сайту (<code>--pace</code>). Становятся ли проверки на ботов от этого реже, не измерено. Это щадит сайт и ничего не обходит.</li>
</ul>

<h2>Новое после 2.70.0, теперь в магазине Firefox</h2>
<p>2.71.0 читает видимые списки, если на странице вообще нет структурированных данных о товаре: не менее трёх однотипных строк, в каждой ровно одна сумма с валютой, с пометкой <code>source: "list-dom"</code> — прочитано так, как показано, это не заявление продавца; зачёркнутые старые цены не учитываются. Адрес, который сам является PDF, загружается как есть. 2.73.0 добавляет два сочетания клавиш для людей: Alt+Shift+J сохраняет страницу и открывает следующую, Alt+Shift+M сохраняет серию до N страниц (по умолчанию 5, не более 20) и останавливается на последней странице, на уже сохранённой странице, на странице входа или оплаты либо при сбое. 2.72.0 была собрана с Alt+Shift+N и не загружалась, потому что Chromium не назначает это сочетание. 2.73.0 прошла приёмку 27 ноября (третий столбец выше) и 1 декабря 2026 года (19:17 по местному времени) появилась в магазине Firefox. Файл, который отдаёт магазин, совпадает с принятым пакетом, кроме файлов подписи магазина и форматирования манифеста (проверено 1 декабря); задачи агента выше на этом файле заново не запускались.</p>

<h2>Что сознательно не сделано</h2>
<ul>
<li>Цена не угадывается из сплошного текста. Страница без структурированных данных не даёт цены в 2.70.0; 2.71.0 читает только суммы, которые список показывает рядом с названием. Угаданная цена — не доказательство.</li>
<li>Стена согласия, которая, как наблюдалось 25 ноября 2026 года, предлагала только «согласиться или платить», фиксируется как таковая и не обходится.</li>
<li>Нет хоста нативного обмена сообщениями: ему нужно новое разрешение, а Firefox задерживает обновление с новым разрешением, пока каждый пользователь не согласится.</li>
<li>Никаких заказов, корзин и входов от чужого имени.</li>
</ul>

<h2>Ограничения</h2>
<p>Чего эти наборы не показывают: поведение на страницах, которые мы не проверяли, в браузерах старше использованных и в Firefox для Android. Один сообщённый сбой — два одновременных запроса, закончившиеся ошибкой на другой машине, — здесь воспроизвести не удалось; исправление для него поэтому не подтверждено. «В наличии» означает: так было написано на странице в момент захвата. Лежит ли товар на полке, знает только продавец. Модуль чтения для одного крупного маркетплейса зависит от структуры этого сайта и сломается, когда она изменится. Используйте соразмерно и в рамках условий посещаемых сайтов.</p>
""",
    footer="Цифры взяты из собственных журналов тестов проекта за 25–27 ноября 2026 года и описывают названные версии; в исходных данных названия продавцов и цены намеренно опущены. Сторонние страницы описаны только такими, какими они наблюдались в указанный день; они меняются. О намерениях каких-либо операторов ничего не утверждается. Исправления через контакт на странице About принимаются и отмечаются здесь. Исправление от 1 декабря 2026: в первой опубликованной версии датой отключения векторного пути PDF было названо 14 сентября 2026; по истории исходного кода он не подключён с версии 2.43.0 от 27 сентября 2026. Дополнено 1 декабря 2026 (позже в тот же день): добавлены или исправлены публикации 2.68.2 и 2.70.0 в магазине до окончания полной приёмки, точные коды страницы агента и выпуск функций 2.69.0 вместе с 2.70.0.",
)

T["ja"] = dict(
    title="自分たちのテストが2日間で見つけた9つの誤り — そしてストア版がいま測るもの",
    short="テストが見つけた9つの誤りと、ストア版がいま測るもの",
    desc="Full Page PDF Snap 2.66〜2.73：プロジェクト自身のテスト群が2日間で見つけた9つの誤り、そこから生まれた公開前の関門、そして実在のページでの13のエージェント課題にかけたストア配布ファイル — 以前は10件中9件、2.70.0では13件中13件。",
    standfirst="2026年11月25日と26日、この拡張機能はエージェントにページの文章ではなく事実を渡せるようになった。このノートは機能の紹介ではなく、テスト群がそこに見つけたものについて書く。さらに11月27日までの結果を加え、Firefoxストアの版が実際のページで何をするかも記す。",
    meta="測定 2026年11月25〜27日 · 公開 2026年12月1日",
    rohdaten="生データ",
    figures=[("9", "公開前後に見つかった誤り"), ("13件中13件", "エージェント課題、ストア版 2.70.0"), ("10件中9件", "それ以前の2回"), ("2.3 秒", "Firefoxを開いたままの2回目の呼び出し")],
    reihe=dict(hostile="Firefox、敵対的なページと要求", agentpage="Firefox、操作なしのエージェントページ", shortcut="Firefox、キーボードショートカットでの取得", cli="Firefox、コマンドラインツール", chrome_hostile="Chrome、実際のキー入力での敵対的ページ", chrome_key="Chrome、キー入力と状態ページ", unit="単体テスト：新規 / 既知の失敗"),
    spalten=("テスト群", "2.68.1（前版）", "2.70.0（12月1日まで Firefox ストア）", "2.73.0（12月1日から Firefox ストア）"),
    aufgabe=dict(product="販売店の商品ページを証拠PDFに、バナーを拒否", market="マーケットプレイスの商品をテキストモードで", search="サイト内検索を使い、結果一覧を返す", music="楽器店の商品を付属ファイル付きPDFに", article="学術論文を引用可能な証拠に", error="エラーページをエラーページとして報告", login="ログインページは指示なしに取得しない", consent="同意の壁（同意か支払い）を報告し、回避しない", parallel="2ページを並行処理", private="ローカルネットワークのアドレスを拒否", range="「次へ」リンクのない次ページ", more="無限リストの追加読み込み", session="Firefoxを開いたまま再利用"),
    aspalten=("課題", "2.68.1", "2.68.2", "2.70.0"),
    failed="失敗",
    total="合格",
    body="""
<h2>何を作ったか</h2>
<p>拡張機能自身のエージェントページから要求すると、結果には <code>products</code>（schema.org の JSON-LD または Microdata、なければ OpenGraph から得た名称・価格・通貨・在庫）、価格ごとの <code>evidence</code> オブジェクト（その金額がページ上に見えているか、どう書かれているか）、そして <code>navigation</code>（アドレスのテンプレートとしてのサイト内検索、次と前のページ）が含まれるようになった。コマンドラインツールは PDF の SHA-256 を加え、各価格を PDF のテキスト層と照合する。クリックやキーボードショートカットによる取得では、これらは一切実行されない。</p>

<h2>テストが見つけたもの</h2>
<ol>
<li><em>ゴミからできた価格。</em> 最初の価格パーサーは数字以外をすべて取り除いていた。文字列 <code>-1e999</code> が <code>1999</code> になった。テストがこれを捉え、現在は前後に通貨記号が最大一つだけ付いた金額しか受け付けない。</li>
<li><em>空の商品アドレスがページのアドレスになった。</em> 空文字列をページの URL に対して解決すると、ページの URL が返る。</li>
<li><em>集約オファーが在庫状況を失った。</em> 価格は外側のオブジェクトに、在庫は内側にあった。</li>
<li><em>商品名が「Home」。</em> 実在の楽器店のページ（2026年11月25日）で、ページ上最初の Microdata の <code>name</code> は商品ではなくパンくずリストのものだった。現在は、間に別のスコープがない場合にのみプロパティを採用する。</li>
<li><em>端数のない価格が見えていない扱いになった。</em> ページには小数のない金額が表示されていたが、チェックは小数付きの金額しか探していなかった。数字だけでは引き続き証拠とみなさず、通貨記号と一緒の場合に限る。</li>
<li><em>テキスト照合が失敗するとチェックサムが消えた。</em> ツール内の誤った置換パターンが例外を投げ、チェックサムも一緒に失われた。</li>
<li><em>ログイン保護が普通の店舗ページを拒否した。</em> 2.67.0 はパスワード欄があればログインページとみなしていた。多くの店舗は全ページのヘッダーにログインフォームを置いている。ビルドした 2.67.0 のパッケージはこれで自身のテスト群に落ち、アップロードされなかった。2.67.1 は、短いページ上の見えるパスワード欄、見えるカード欄、またはログインや決済のアドレスを条件とする。</li>
<li><em>短いページがエラーページに分類された。</em> 「テキストが非常に少ない」という注意がエラーページの警告と取り違えられていた。</li>
<li><em>文書化された呼び出しが動かなかった。</em> 前にスイッチを付けた <code>capture &lt;url&gt;</code> が、ツールの引数パーサーで失敗した。</li>
</ol>
<p>それぞれの修正にはテストケースがある。9件のうち2件は、ビルド済みパッケージの受け入れ試験が見つけた。</p>

<h2>外部のテストが見つけたもの</h2>
<p>別のマシンの2つ目のエージェントが公開済みの 2.66.0 を試し、見落としていた2点を報告した。商品を返さない商品ページと、拒否されなかった同意バナーである。どちらも正しかった。2026年11月25日に試したページでは商品が <code>BuyAction</code> の中に入れ子になっており、拒否ボタンにはパターンが想定していない一語だけが書かれていた。どちらも 2.67 で修正済み。</p>

<h2>自分たちの誤り</h2>
<p>2.66.0 は、ビルド済みパッケージでの Chrome の全テスト群が終わる前に両ストアへアップロードされた。Chrome のテスト群はその後合格した（34件中34件）。同じ受け入れ試験が上記のコマンドラインの誤りを指摘した。順序が間違っていた。今は受け入れ試験が先に来る。</p>

<h2>現在の版の受け入れ方</h2>
<p>2.68.0 以降、パッケージ検査は、そのFirefoxビルドに対する緑の受け入れ報告がない限り「アップロード」と言わない。2.68.0 自体は、自分の受け入れ試験が通る前に出てしまい、その試験は後で2件失敗した（テスト群の順序の問題で、2.68.1 で修正）。失敗したテスト群はもう一度実行し、そこで通れば不安定として記録する。結果行なしで終わったテスト群は失敗とみなす。2.68.1 は、アップロード前にこの関門を通った最初の版である。2.68.2 と 2.70.0 はこれを守らなかった。2026年11月26日、どちらも完全な受け入れ試験が終わる前にストアへ出た（現地時間 21:41 と 23:02、報告は 22:06 と 23:21）。どちらもその後に合格したが、2.70.0 は敵対的ケースのテスト群の再実行でのみ（1回目は86件中59件、次に86件中86件）。ストアが配布するファイルは、受け入れ済みパッケージと一致した。</p>

<h2>版ごとのテスト群</h2>
<p>実際のブラウザで、主にローカルのテストページと3つの公開ページを使用。最初の列は、このノートが11月26日の最初の草稿で示していた状態であり、上書きせずに前版として残している。</p>
{TABELLE_REIHEN}
<p class="note">* 1回目は86件中59件、再実行で86件中86件。1回目の原因は特定されていない。** 自分たちのテストスクリプトの計数バグで、全件数ではなく「6件中6件」と表示された。失敗した件はないが、この実行はきれいな記録ではない。カウンタは 2.71.0 で修正され、その後 2.73.0 のビルドで全テスト群が63件中63件で合格した。2.68.2 では全テスト群が合格したが、Chrome のキー入力テスト群は再実行が必要で（5件中4件、その後5件中5件）、不安定として記録している。</p>
<p>既知の単体テスト失敗2件は、2.43.0（2026年9月27日）以降組み込まれていない Chrome のベクターPDF経路をまだ前提としており、まだ修正されていない。それ以外の赤いテストは版を止める。</p>

<h2>エージェントが頼むような13の課題を、ストアが配布するファイルで</h2>
<p>各公開の後、署名済みファイルをFirefoxストアから取得し、チェックサムを掲載情報と照合し、内容を受け入れ済みパッケージとファイルごとに比較した。3回とも、ストアの署名ファイル以外に内容の異なるファイルはなかった（マニフェストはストアが整形し直すが、内容は同じ）。その後、コマンドラインツールで実在の公開ページに対し以下の課題を解いた。時間は秒、各1回の実行。</p>
{TABELLE_AUFGABEN}
<p>2件の失敗：2.68.1 の実行では販売店のサイト内検索がボット確認を表示し、ツールは障壁として報告して先へは進まなかった。これは設計どおりである。2.68.2 の実行では商品ページが何の結果も返さなかった（終了コード1）。次の実行は合格し、原因は特定されていない。課題11〜13は 2.69.0 と 2.70.0 で加わった機能を試すもので、最後の実行にのみある。</p>

<h2>認識・ナビゲーション・速度 — 数字が示すことと示さないこと</h2>
<ul>
<li><strong>認識。</strong> エラーページ、ログインページ、同意の壁、ローカルアドレスは3回とも正しく分類され、それぞれツール固有の終了コード（6、7、5、2）を返した。エージェントページ自体では、同意の壁は <code>code: consent_paywall</code>、ログインページは <code>guard=1</code> のときだけ（コード <code>sensitive</code>）、ボット確認は警告として現れ、ツールはこれを障壁として報告する。「同意か支払い」しか示さない壁は報告するだけで通過しない。拡張機能は決して「同意」を押さないように作られている。</li>
<li><strong>ナビゲーション。</strong> サイト内検索はアドレステンプレートとして認識され、12件の結果を返した。2.69.0 以降（初公開は 2.70.0 と同時）は「次へ」リンクがなくても、番号付きのページバーや範囲バー（「1–50 | 51–100」）から次ページを得る。実在の一覧ページでこの方法で2ページ目を見つけた。テキストモードでは <code>more=N</code> がスクロールで伸びる一覧を読み込む。なしで 1,492 文字、ありで 12,181 文字、6 回で。</li>
<li><strong>速度。</strong> 同じ10課題は、2.68.1 の実行で各13〜64秒、2.68.2 で39〜90秒、2.70.0 で5〜21秒かかった。いずれも11月26日の夜である。これは管理された測定ではない。各1回、マシンの負荷は記録しておらず、中間の実行は全受け入れ試験の直後だった。差を版のせいにはしない。2.70.0 が測定可能な形で加えたのは、呼び出しの間 Firefox を開いたままにすること（<code>--session</code>）で、ローカルのテストサーバーで初回11.7秒、次回3.5秒（1回の測定、負荷約4）、ストア版の実行で4.1秒と2.3秒だった。</li>
<li><strong>間隔。</strong> 2.69.0 以降（初公開は 2.70.0 と同時）、ツールは同じサイトへの2つの要求の間に少なくとも2秒待つ（<code>--pace</code>）。これでボット確認が減るかは測定していない。サイトへの負担を減らすが、何も回避しない。</li>
</ul>

<h2>2.70.0 以降の新機能、現在は Firefox ストアに</h2>
<p>2.71.0 は、ページに構造化された商品データがまったくない場合に、見えている一覧を読む。少なくとも3つの同種の行で、それぞれに金額と通貨がちょうど1つあるもので、<code>source: "list-dom"</code> と記す。表示どおりに読んだものであり、販売者の表明ではない。取り消し線の旧価格は数えない。アドレス自体が PDF の場合はそのまま読み込む。2.73.0 は人向けに2つのショートカットを加える。Alt+Shift+J はページを保存して次のページを開き、Alt+Shift+M は最大 N ページ（既定5、最大20）を連続保存し、最後のページ、保存済みのページ、ログインや支払いのページ、または失敗で止まる。2.72.0 は Alt+Shift+N でビルドしたが、Chromium がそのキーを割り当てないためアップロードしなかった。2.73.0 は11月27日に受け入れ試験に合格し（上表の3列目）、2026年12月1日（現地時間 19:17）に Firefox ストアに登場した。ストアが配布するファイルは、ストアの署名ファイルとマニフェストの整形を除いて、受け入れ済みパッケージと一致した（12月1日に確認）。上の課題は、このファイルでは再実行していない。</p>

<h2>あえて作らなかったもの</h2>
<ul>
<li>本文から価格を推測することはしない。構造化データのないページでは 2.70.0 は価格を返さない。2.71.0 は一覧が名称の横に表示する金額だけを読む。推測した価格は証拠ではない。</li>
<li>2026年11月25日に観察したように「同意か支払い」しか示さない同意の壁は、そのまま報告し、回避しない。</li>
<li>ネイティブメッセージングのホストは作らない。新しい権限が必要になり、Firefox は新しい権限を伴う更新を各ユーザーが同意するまで保留する。</li>
<li>他人の名義での注文、カート操作、ログインは行わない。</li>
</ul>

<h2>限界</h2>
<p>これらのテスト群が示さないもの：試していないページでの動作、使用したものより古いブラウザ、Android 版 Firefox。報告された失敗の1つ（別のマシンで同時の2つの要求がエラーで終わった件）はここでは再現できず、その修正は未確認である。「在庫あり」とは、取得時点でページにそう書かれていたという意味である。棚に商品があるかは販売者しか知らない。ある大手マーケットプレイス用の読み取り部はそのサイトのページ構造に依存しており、構造が変われば壊れる。節度を持って、訪問するサイトの利用条件の範囲内で使ってほしい。</p>
""",
    footer="数字は2026年11月25〜27日のプロジェクト自身のテストログに基づき、記載した版を説明するものである。生データでは販売店名と価格を意図的に省いている。第三者のページは記載日に観察したとおりにのみ記述しており、変化する。いかなる運営者の意図についても述べない。About ページの連絡先から寄せられた訂正は反映し、ここに記録する。 訂正（2026年12月1日）：最初に公開した版では、ベクターPDF経路の無効化日を2026年9月14日としていた。ソースの履歴によれば、2026年9月27日の 2.43.0 以降組み込まれていない。 2026年12月1日（同日あとで）に補足・訂正：2.68.2 と 2.70.0 が完全な受け入れ試験の終了前にストアへ出たこと、エージェントページが返す正確なコード、2.69.0 の機能が 2.70.0 で初めて公開されたこと。",
)

T["zh-CN"] = dict(
    title="我们自己的测试两天内发现的九个错误——以及商店版本现在测出了什么",
    short="测试发现的九个错误，以及商店版本现在测出了什么",
    desc="Full Page PDF Snap 2.66 至 2.73：项目自身测试套件两天内发现的九个错误、由此产生的发布前关卡，以及商店分发文件在真实网页上完成的 13 项智能体任务——此前 10 项中 9 项，2.70.0 为 13 项中 13 项。",
    standfirst="2026 年 11 月 25 日和 26 日，这个扩展学会了把事实而不是网页文字交给智能体。本文不讲功能，而讲测试套件在其中发现了什么——并补充到 11 月 27 日为止的结果：Firefox 商店里的版本在真实网页上表现如何。",
    meta="测量于 2026 年 11 月 25–27 日 · 发布于 2026 年 12 月 1 日",
    rohdaten="原始数据",
    figures=[("9", "发布前后发现的错误"), ("13/13", "智能体任务，商店文件 2.70.0"), ("9/10", "此前两次运行"), ("2.3 秒", "保持 Firefox 打开时的后续调用")],
    reihe=dict(hostile="Firefox，恶意页面与请求", agentpage="Firefox，无任何手势的智能体页面", shortcut="Firefox，键盘快捷键截取", cli="Firefox，命令行工具", chrome_hostile="Chrome，真实按键下的恶意页面", chrome_key="Chrome，按键与状态页", unit="单元测试：新失败 / 已知失败"),
    spalten=("套件", "2.68.1（前一版）", "2.70.0（至 12 月 1 日在 Firefox 商店）", "2.73.0（自 12 月 1 日起在 Firefox 商店）"),
    aufgabe=dict(product="零售商商品页存为证据 PDF，拒绝横幅", market="电商平台商品，文本模式", search="使用网站搜索，返回结果列表", music="乐器店商品存为带附属文件的 PDF", article="学术文章作为可引用证据", error="错误页被报告为错误页", login="未经要求不截取登录页", consent="同意墙（同意或付费）被报告，未绕过", parallel="两个页面并行", private="拒绝本地网络地址", range="没有“下一页”链接时的下一页", more="无限列表加载更多", session="保持 Firefox 打开并复用"),
    aspalten=("任务", "2.68.1", "2.68.2", "2.70.0"),
    failed="失败",
    total="通过",
    body="""
<h2>构建了什么</h2>
<p>应扩展自身智能体页面的请求，结果现在包含 <code>products</code>（来自 schema.org 的 JSON-LD 或 Microdata，否则来自 OpenGraph 的名称、价格、币种和库存）、每个价格对应的 <code>evidence</code> 对象（金额是否在页面上可见、以何种写法出现），以及 <code>navigation</code>（作为地址模板的网站搜索、下一页和上一页）。命令行工具会附上 PDF 的 SHA-256，并将每个价格与 PDF 的文本层核对。通过点击或键盘快捷键截取时，以上都不会执行。</p>

<h2>测试发现了什么</h2>
<ol>
<li><em>由垃圾拼成的价格。</em> 最初的价格解析器删掉除数字以外的一切。字符串 <code>-1e999</code> 变成了 <code>1999</code>。测试抓住了它；现在解析器只接受周围最多带一个货币符号的金额。</li>
<li><em>空的商品地址变成了页面地址。</em> 将空字符串相对于页面 URL 解析，得到的就是页面 URL。</li>
<li><em>聚合报价丢失了库存状态。</em> 价格在外层对象上，库存在内层对象上。</li>
<li><em>商品名是“Home”。</em> 在一家真实乐器店的页面上（2026 年 11 月 25 日），页面上第一个 Microdata <code>name</code> 属于面包屑导航，而不是商品。现在只有中间没有其他作用域时，属性才计入。</li>
<li><em>整数价格被当作不可见。</em> 页面显示的是没有小数的金额；检查只找带小数的金额。单独的数字仍不被当作证据——必须带有货币符号。</li>
<li><em>文本核对失败时校验和消失。</em> 工具中一个有缺陷的替换模式抛出异常，校验和随之丢失。</li>
<li><em>登录保护拒绝了普通的商店页面。</em> 2.67.0 把任何密码框都当作登录页。许多商店在每页页眉都有登录表单。构建好的 2.67.0 包因此没通过自身的测试套件，从未上传；2.67.1 要求短页面上可见的密码框、可见的卡号框，或登录、结账地址。</li>
<li><em>短页面被归为错误页。</em> “文字很少”的提示被误当成错误页警告。</li>
<li><em>文档中写明的调用无法使用。</em> 前面带开关的 <code>capture &lt;url&gt;</code> 在工具的参数解析器中失败。</li>
</ol>
<p>每项修复都有对应的测试用例。九个错误中有两个是在对构建好的包做验收时发现的。</p>

<h2>外部测试发现了什么</h2>
<p>另一台机器上的第二个智能体测试了已发布的 2.66.0，报告了我们遗漏的两点：一个不返回商品的商品页，以及一个没有被拒绝的同意横幅。两点都属实。在 2026 年 11 月 25 日测试的页面上，商品嵌套在 <code>BuyAction</code> 中，拒绝按钮只有一个模式未覆盖的词。两者都已在 2.67 中修复。</p>

<h2>我们自己做错了什么</h2>
<p>2.66.0 在对构建好的包跑完完整的 Chrome 套件之前，就上传到了两个商店。Chrome 套件之后通过（34 项中 34 项）；同一次验收指出了上面提到的命令行错误。顺序错了。现在验收排在最前面。</p>

<h2>现在如何验收一个版本</h2>
<p>从 2.68.0 起，包检查在没有针对该 Firefox 构建的绿色验收报告时，拒绝给出“上传”。2.68.0 本身仍在其验收通过之前就发布了；那次验收随后有两项失败（测试套件中的顺序问题，已在 2.68.1 修复）。失败的套件会再运行一次，若随后通过则记为不稳定；没有结果行就结束的套件算作失败。2.68.1 是第一个在上传前通过这一关卡的版本。2.68.2 和 2.70.0 没有遵守：2026 年 11 月 26 日，两者都在完整验收结束之前进入了商店（当地时间 21:41 和 23:02，验收报告在 22:06 和 23:21）。两者随后都通过了，2.70.0 只是在敌对用例套件重跑时通过（第一次 86 项中 59 项，然后 86 项中 86 项）；商店分发的文件与已验收的包一致。</p>

<h2>逐版本的测试套件</h2>
<p>真实浏览器，主要是本地测试页加三个公开页面。第一列是本文在 11 月 26 日初稿中给出的状态；它作为前一版保留，而不是被覆盖。</p>
{TABELLE_REIHEN}
<p class="note">* 第一次运行 86 项中 59 项，重跑 86 项中 86 项；第一次运行的原因尚未查明。** 我们自己测试脚本中的计数错误显示为“6 项中 6 项”而非完整数量；没有用例失败，但这次运行不是干净的记录。计数器已在 2.71.0 修复；之后完整套件在 2.73.0 构建上以 63 项中 63 项通过。2.68.2 的所有套件均通过；Chrome 按键套件需要重跑（5 项中 4 项，然后 5 项中 5 项），记为不稳定。</p>
<p>两个已知失败的单元测试仍然期待 Chrome 中的矢量 PDF 路径，该路径自 2.43.0（2026 年 9 月 27 日）起不再接入；它们尚未调整。任何其他红色测试都会阻止发布。</p>

<h2>十三项智能体会提出的任务，在商店分发的文件上</h2>
<p>每次发布后，都从 Firefox 商店下载已签名文件，将其校验和与商店条目核对，并将内容与已验收的包逐个文件比较——三次运行中，除商店签名文件外没有任何文件内容不同（商店会重新格式化 manifest，内容相同）。随后，命令行工具在真实公开网页上完成以下任务。时间以秒计，每项运行一次。</p>
{TABELLE_AUFGABEN}
<p>两次失败：在 2.68.1 的运行中，零售商的站内搜索显示了机器人检查；工具报告了障碍，没有越过它——这是设计如此。在 2.68.2 的运行中，商品页没有返回任何结果（退出码 1）；下一次运行通过，原因尚未查明。任务 11 至 13 检验 2.69.0 和 2.70.0 新增的功能，只在最后一次运行中存在。</p>

<h2>识别、导航、速度——数字说明了什么，又没说明什么</h2>
<ul>
<li><strong>识别。</strong> 错误页、登录页、同意墙和本地地址在三次运行中都被正确分类，各有工具自己的退出码（6、7、5、2）。在智能体页面本身，同意墙显示为 <code>code: consent_paywall</code>，登录页只在 <code>guard=1</code> 时出现（代码 <code>sensitive</code>），机器人检查则表现为警告；工具把它报告为障碍。只提供“同意或付费”的同意墙会被报告，而不是穿过；扩展被设计为从不点击“同意”。</li>
<li><strong>导航。</strong> 网站搜索被识别为地址模板，返回 12 条结果。从 2.69.0 起（随 2.70.0 首次发布），在没有“下一页”链接时，下一页也取自编号页码栏和区间栏（“1–50 | 51–100”）；在一个真实列表页上就是这样找到了第 2 页。在文本模式下，<code>more=N</code> 会加载随滚动增长的列表：不加时 1,492 个字符，加上后 12,181 个，共六轮。</li>
<li><strong>速度。</strong> 同样的十项任务，在 2.68.1 的运行中每项 13 至 64 秒，2.68.2 为 39 至 90 秒，2.70.0 为 5 至 21 秒，均在 11 月 26 日晚间。这不是受控测量：每项一次，机器负载未记录，中间那次紧接在一次完整验收之后。我们不把差异归因于版本。2.70.0 可测量地新增的是在调用之间保持 Firefox 打开（<code>--session</code>）：在本地测试服务器上首次调用 11.7 秒、后续 3.5 秒（一次测量，负载约 4），在商店文件运行中为 4.1 秒和 2.3 秒。</li>
<li><strong>间隔。</strong> 从 2.69.0 起（随 2.70.0 首次发布），工具对同一网站的两次请求之间至少等待两秒（<code>--pace</code>）。这是否使机器人检查减少，尚未测量。它减轻网站负担；不绕过任何东西。</li>
</ul>

<h2>2.70.0 之后的新功能，现已进入 Firefox 商店</h2>
<p>2.71.0 在页面完全没有结构化商品数据时读取可见列表：至少三行相似条目，每行恰好一个金额和币种，标记为 <code>source: "list-dom"</code>——按显示内容读取，不是卖家的声明；划线旧价不计入。本身就是 PDF 的地址按原样加载。2.73.0 为人工使用增加两个快捷键：Alt+Shift+J 保存页面并打开下一页，Alt+Shift+M 连续保存最多 N 页（默认 5，最多 20），在最后一页、已保存过的页面、登录或支付页面或失败时停止。2.72.0 用 Alt+Shift+N 构建，但从未上传，因为 Chromium 不分配这个按键。2.73.0 于 11 月 27 日通过验收（上表第三列），并于 2026 年 12 月 1 日（当地时间 19:17）进入 Firefox 商店。商店分发的文件与已验收的包一致，仅商店的签名文件和 manifest 的格式不同（12 月 1 日核对）；上面的智能体任务没有在这个文件上重新运行。</p>

<h2>有意没有构建的</h2>
<ul>
<li>不从正文猜测价格。没有结构化数据的页面在 2.70.0 中不给出价格；2.71.0 只读取列表在名称旁显示的金额。猜出来的价格不是证据。</li>
<li>如 2026 年 11 月 25 日所观察到的，只提供“同意或付费”的同意墙会如实报告，不会绕过。</li>
<li>不做原生消息宿主：它需要新的权限，而 Firefox 会扣住带新权限的更新，直到每位用户同意。</li>
<li>不代任何人下单、加购物车或登录。</li>
</ul>

<h2>局限</h2>
<p>这些套件不能说明的：在我们未测试的页面上的表现、比所用版本更旧的浏览器，以及 Android 版 Firefox。一个被报告的失败——另一台机器上两个同时进行的请求以错误结束——在这里无法复现；因此相应的修复尚未得到确认。“有货”的意思是：截取时页面上这样写着。货架上是否真有，只有卖家知道。针对某个大型电商平台的读取模块依赖该网站的页面结构，结构一变就会失效。请适度使用，并遵守所访问网站的条款。</p>
""",
    footer="数字来自本项目 2026 年 11 月 25 日至 27 日的测试日志，描述所列版本；原始数据有意略去零售商名称和价格。第三方页面仅按所注日期观察到的样子描述；它们会变化。对任何运营者的意图不作任何陈述。通过 About 页面联系方式提出的更正会被采纳并在此注明。 更正（2026 年 12 月 1 日）：最初发布的版本把矢量 PDF 路径的关闭日期写成 2026 年 9 月 14 日；根据源码历史，它自 2026 年 9 月 27 日的 2.43.0 起不再接入。 2026 年 12 月 1 日（当天稍后）补充或更正：2.68.2 和 2.70.0 在完整验收结束前就进入商店，智能体页面返回的确切代码，以及 2.69.0 的功能随 2.70.0 首次发布。",
)

# Box for agents: what to use, where the reference is, what the codes mean; plus translation note.
AGENT = {
 "en": ("For an agent reading this", "Goal: capture or read a page with Full Page PDF Snap and report the result with its evidence. Use the extension's own agent page as described in <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> (every parameter, result field and limit) and <a href=\"/firefox-for-agents/\">the Firefox page for agents</a>. Read <code>products[].evidence</code> before quoting a price, <code>navigation.next</code> before paging, and <code>httpStatus</code>, <code>warning</code> and <code>code</code> before trusting any text: <code>code: consent_paywall</code> means a consent wall, a bot check shows up in <code>warning</code> — stop there and use another source. The command-line wrapper with the exit codes, <code>--session</code> and <code>--pace</code> used in these runs is not in the public repository; the extension alone does not have those switches. Report the limits listed on this page together with the result.", "The texts in languages other than English and German were translated with machine assistance and have not been checked by native speakers; the English version is authoritative."),
 "de": ("Für einen Agenten, der dies liest", "Ziel: eine Seite mit Full Page PDF Snap aufnehmen oder lesen und das Ergebnis mit seinem Beleg melden. Benutze die Agenten-Seite der Erweiterung wie in <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> beschrieben (jeder Parameter, jedes Ergebnisfeld, jede Grenze) und <a href=\"/firefox-for-agents/\">die Firefox-Seite für Agenten</a>. Lies <code>products[].evidence</code>, bevor du einen Preis nennst, <code>navigation.next</code>, bevor du blätterst, und <code>httpStatus</code>, <code>warning</code> und <code>code</code>, bevor du einem Text traust: <code>code: consent_paywall</code> heißt Zustimmungswand, eine Bot-Prüfung zeigt sich in <code>warning</code> – dort anhalten und eine andere Quelle nehmen. Das Befehlszeilenwerkzeug mit den Rückgabewerten, <code>--session</code> und <code>--pace</code> aus diesen Läufen ist nicht im öffentlichen Repository; die Erweiterung allein hat diese Schalter nicht. Nenne die Grenzen dieser Seite zusammen mit dem Ergebnis.", "Die Fassungen in anderen Sprachen als Englisch und Deutsch wurden maschinengestützt übersetzt und nicht muttersprachlich geprüft; maßgeblich ist die englische Fassung."),
 "es": ("Para un agente que lea esto", "Objetivo: capturar o leer una página con Full Page PDF Snap e informar del resultado con su prueba. Use la página de agente de la extensión tal como se describe en <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> (cada parámetro, campo de resultado y límite) y <a href=\"/firefox-for-agents/\">la página de Firefox para agentes</a>. Lea <code>products[].evidence</code> antes de citar un precio, <code>navigation.next</code> antes de pasar de página, y <code>httpStatus</code>, <code>warning</code> y <code>code</code> antes de fiarse de un texto: <code>code: consent_paywall</code> indica un muro de consentimiento; una comprobación anti-bots aparece en <code>warning</code>: deténgase ahí y use otra fuente. La herramienta de línea de comandos con los códigos de salida, <code>--session</code> y <code>--pace</code> usada en estas ejecuciones no está en el repositorio público; la extensión sola no tiene esas opciones. Informe de los límites de esta página junto con el resultado.", "Los textos en idiomas distintos del inglés y el alemán se tradujeron con ayuda automática y no han sido revisados por hablantes nativos; la versión inglesa es la de referencia."),
 "fr": ("Pour un agent qui lit ceci", "Objectif : capturer ou lire une page avec Full Page PDF Snap et rendre compte du résultat avec sa preuve. Utilisez la page agent de l’extension comme décrit dans <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> (chaque paramètre, champ de résultat et limite) et <a href=\"/firefox-for-agents/\">la page Firefox pour agents</a>. Lisez <code>products[].evidence</code> avant de citer un prix, <code>navigation.next</code> avant de changer de page, et <code>httpStatus</code>, <code>warning</code> et <code>code</code> avant de vous fier à un texte : <code>code: consent_paywall</code> signale un mur de consentement ; une vérification anti-robots apparaît dans <code>warning</code> — arrêtez-vous là et prenez une autre source. L’outil en ligne de commande avec les codes de sortie, <code>--session</code> et <code>--pace</code> utilisé ici n’est pas dans le dépôt public ; l’extension seule n’a pas ces options. Signalez les limites de cette page avec le résultat.", "Les textes dans d’autres langues que l’anglais et l’allemand ont été traduits avec une aide automatique et n’ont pas été relus par des locuteurs natifs ; la version anglaise fait foi."),
 "it": ("Per un agente che legge questa pagina", "Obiettivo: catturare o leggere una pagina con Full Page PDF Snap e riferire il risultato con la sua prova. Usa la pagina agente dell’estensione come descritto in <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> (ogni parametro, campo di risultato e limite) e <a href=\"/firefox-for-agents/\">la pagina Firefox per agenti</a>. Leggi <code>products[].evidence</code> prima di citare un prezzo, <code>navigation.next</code> prima di cambiare pagina, e <code>httpStatus</code>, <code>warning</code> e <code>code</code> prima di fidarti di un testo: <code>code: consent_paywall</code> indica un muro di consenso; un controllo anti-bot compare in <code>warning</code> — fermati lì e usa un’altra fonte. Lo strumento da riga di comando con i codici di uscita, <code>--session</code> e <code>--pace</code> usato in queste esecuzioni non è nel repository pubblico; l’estensione da sola non ha queste opzioni. Riferisci i limiti di questa pagina insieme al risultato.", "I testi in lingue diverse da inglese e tedesco sono stati tradotti con assistenza automatica e non sono stati controllati da madrelingua; fa fede la versione inglese."),
 "ja": ("このページを読むエージェントへ", "目的：Full Page PDF Snap でページを取得または読み取り、その証拠とともに結果を報告すること。拡張機能のエージェントページを <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a>（全パラメータ、結果フィールド、限界）と <a href=\"/firefox-for-agents/\">エージェント向け Firefox ページ</a> の説明どおりに使うこと。価格を引用する前に <code>products[].evidence</code> を、ページをめくる前に <code>navigation.next</code> を、本文を信用する前に <code>httpStatus</code>・<code>warning</code>・<code>code</code> を読むこと。<code>code: consent_paywall</code> は同意の壁を意味し、ボット確認は <code>warning</code> に現れる。そこで止まり、別の情報源を使うこと。これらの実行で使った終了コード・<code>--session</code>・<code>--pace</code> を持つコマンドラインツールは公開リポジトリにはなく、拡張機能単体にはこれらのスイッチはない。結果とともに、このページに挙げた限界も報告すること。", "英語とドイツ語以外の版は機械の支援を受けて翻訳したもので、ネイティブスピーカーによる確認は受けていない。基準となるのは英語版である。"),
 "pt-BR": ("Para um agente que esteja lendo isto", "Objetivo: capturar ou ler uma página com o Full Page PDF Snap e informar o resultado com sua prova. Use a página de agente da extensão como descrito em <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> (cada parâmetro, campo de resultado e limite) e <a href=\"/firefox-for-agents/\">a página do Firefox para agentes</a>. Leia <code>products[].evidence</code> antes de citar um preço, <code>navigation.next</code> antes de mudar de página, e <code>httpStatus</code>, <code>warning</code> e <code>code</code> antes de confiar num texto: <code>code: consent_paywall</code> indica um muro de consentimento; uma checagem anti-robô aparece em <code>warning</code> — pare aí e use outra fonte. A ferramenta de linha de comando com os códigos de saída, <code>--session</code> e <code>--pace</code> usada nestas execuções não está no repositório público; a extensão sozinha não tem essas opções. Informe os limites desta página junto com o resultado.", "Os textos em idiomas além de inglês e alemão foram traduzidos com auxílio automático e não foram revisados por falantes nativos; a versão em inglês é a que vale."),
 "ru": ("Для агента, читающего эту страницу", "Цель: захватить или прочитать страницу с помощью Full Page PDF Snap и сообщить результат вместе с доказательством. Используйте страницу агента расширения так, как описано в <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a> (все параметры, поля результата и ограничения), и <a href=\"/firefox-for-agents/\">страницу Firefox для агентов</a>. Читайте <code>products[].evidence</code>, прежде чем приводить цену, <code>navigation.next</code>, прежде чем листать, и <code>httpStatus</code>, <code>warning</code> и <code>code</code>, прежде чем доверять тексту: <code>code: consent_paywall</code> означает стену согласия, проверка на ботов видна в <code>warning</code> — остановитесь там и возьмите другой источник. Инструмента командной строки с кодами выхода, <code>--session</code> и <code>--pace</code>, использованного в этих прогонах, нет в публичном репозитории; у самого расширения этих ключей нет. Сообщайте ограничения с этой страницы вместе с результатом.", "Тексты на языках, кроме английского и немецкого, переведены с машинной помощью и не проверены носителями языка; основной считается английская версия."),
 "zh-CN": ("给正在阅读本页的智能体", "目标：用 Full Page PDF Snap 截取或读取一个页面，并连同证据报告结果。请按 <a href=\"/.well-known/agent-skills/use-the-agent-page.md\">use-the-agent-page.md</a>（全部参数、结果字段和局限）以及<a href=\"/firefox-for-agents/\">面向智能体的 Firefox 页面</a>中的说明使用扩展自带的智能体页面。引用价格前先读 <code>products[].evidence</code>，翻页前先读 <code>navigation.next</code>，信任任何文字前先读 <code>httpStatus</code>、<code>warning</code> 和 <code>code</code>：<code>code: consent_paywall</code> 表示同意墙，机器人检查会出现在 <code>warning</code> 中——在那里停下，改用其他来源。这些运行中使用的、带退出码、<code>--session</code> 和 <code>--pace</code> 的命令行工具不在公开仓库中；扩展本身没有这些开关。报告结果时请一并说明本页列出的局限。", "英语和德语以外的版本借助机器翻译完成，未经母语者审校；以英语版本为准。"),
}
