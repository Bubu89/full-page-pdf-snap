# -*- coding: utf-8 -*-
"""Texts for two pages (1 December 2026), nine languages each:

  how-to/save-a-hit-list-page-by-page/             (keyboard shortcuts Alt+Shift+J and Alt+Shift+M, from 2.73.0)
  measurements/chromium-alt-shift-shortcuts/       (which Alt+Shift+letter Chromium assigns to an extension)

Sources: CHANGELOG 2.72.0/2.73.0 and background.js / options.html / _locales of 06c676c (2.73.0), tools/seitenweise-echt.py,
acceptance report 2.73.0; raw data docs/data/2026-12-01-chromium-alt-shift-shortcuts.json (three runs, 26 letters).
Rendered by build-kuerzel-posts.py. "New" is meant only against the extension's own earlier versions.
"""
DATUM = "2026-12-01"
DATEN = "/data/2026-12-01-chromium-alt-shift-shortcuts.json"
ZUGEWIESEN = list("DEFGHIJKLMOQRSUVY")
NICHT = list("ABCNPTWXZ")

HOWTO_SLUG = "save-a-hit-list-page-by-page"
MESS_SLUG = "chromium-alt-shift-shortcuts"

HOWTO = {}
MESS = {}

# ----------------------------------------------------------------------------- HOW-TO
HOWTO["en"] = dict(
    title="Save a hit list page by page with a keyboard shortcut (from version 2.73.0)",
    short="Save a hit list page by page with a keyboard shortcut",
    desc="Alt+Shift+J saves a page and opens the next one, Alt+Shift+M saves a series of up to 20 pages in a row. Steps, stop conditions, Firefox and Chrome differences and what was tested. Available from 2.73.0, in the Firefox store since 1 December 2026.",
    standfirst="For hit lists, forum threads and chapters that run over many pages: two keyboard shortcuts save a page and move on to the next, without clicking “next” and saving again by hand. Only steps that the changelog and the code of 2.73.0 support are described here.",
    meta="Written 1 December 2026 from the changelog and code of 2.73.0 · tested on four chained local test pages in Firefox",
    figures=[("2", "shortcuts: next page, series"), ("5 · 20", "pages per series: default · maximum"), ("3 of 3", "pages saved in the series test (Firefox, local test pages)"), ("2.73.0", "in the Firefox store since 1 December 2026")],
    body="""
<div class="box"><h3>Status: in the Firefox store since 1 December 2026</h3><p>These shortcuts exist from version 2.73.0, built and accepted on 27 November 2026 and in the Firefox store since 1 December 2026 (19:17 local time). The store file matches the accepted package apart from the signature files and the formatting of the manifest (checked on 1 December 2026). Earlier versions, including 2.70.0, do not have them. The Chrome Web Store serves 2.70.0 for now, so the shortcuts are not available in Chrome yet.</p></div>

<h2>What the shortcuts do</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Shortcut</th><th scope="col">What happens</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Shift+Y</td><td>Saves the whole page as a PDF, as before.</td></tr>
<tr><td class="num">Alt+Shift+J</td><td>Saves this page as a PDF, then opens the next page in the same tab. Press it again there to continue.</td></tr>
<tr><td class="num">Alt+Shift+M</td><td>Saves up to N pages in a row and follows the page's own “next” sign. The folder or PDF is opened only after the last page; at the end a notice names the number of pages saved and, if it stopped early, the reason.</td></tr>
</tbody></table></div>

<h2>Steps</h2>
<ol>
<li>Open the first page of the hit list, forum thread or chapter.</li>
<li>Press <code>Alt+Shift+M</code> for a series, or <code>Alt+Shift+J</code> to go one page at a time (press it on every page).</li>
<li>For a series, wait for the notice. It reads “N page(s) saved.” and, if the series ended before N, the reason.</li>
<li>To change N, open the extension's options and set “Pages per series (keyboard shortcut)”: 1 to 20, default 5. The same place shows the shortcuts the browser actually assigned to the two commands.</li>
</ol>

<h2>How the next page is found</h2>
<p>The extension uses the same navigation map that agents get: a <code>rel="next"</code> link, numbered page bars and range bars such as “1–50 | 51–100”. Nothing is guessed. If a page offers no such sign, the notice says “No next page found.”</p>

<h2>When it stops</h2>
<ul>
<li>no next page is found;</li>
<li>the next address was already saved in this run (a loop);</li>
<li>the page is a login or payment page — notice: “Stopped before a login or payment page.”;</li>
<li>a capture fails;</li>
<li>N pages are saved.</li>
</ul>
<p>A key press while the previous page is still being saved shows “A capture is already running”.</p>

<h2>Firefox and Chrome</h2>
<p>Following pages without a new key press needs access to all websites. Firefox asks for it at installation (since 2.52.0) and it can be switched off in Firefox's extension settings; Chrome does not hold it. Without it, a series saves one page, opens no further one and says: “For more pages, press the shortcut again on the next page (this browser does not open the following pages to the extension).” <code>Alt+Shift+J</code> works page by page in Chrome too, once the Chrome Web Store delivers 2.73.0.</p>

<h2>What was tested, and what was not</h2>
<ul>
<li><strong>Tested:</strong> a real Firefox without a window, the built package installed temporarily, four chained local test pages. The commands were triggered through their key elements in the browser window, the path a key press takes, not by a physical key press. “Next page” on page 1: one PDF and page 2 open. Series of 3: three PDFs, stop on page 4. “Next page” on the last page: saved, no navigation. Full acceptance of 2.73.0 on 27 November 2026: all suites passed.</li>
<li><strong>Not tested:</strong> a series in Chrome, real public pages with the shortcuts, Firefox for Android.</li>
</ul>

<h2>Limits</h2>
<ul>
<li>It depends on the page declaring its next page; a hit list without such a sign ends after one page.</li>
<li>After each page the extension waits for it to load and 0.8 seconds more. There is no minimum pause per website in the shortcut; for longer series mind the terms of the site you visit.</li>
<li>Every capture is built on your device and the page is not uploaded. Every capture also fetches a public time anchor from the drand network, which sees your IP address and the time.</li>
<li>Capture only what you may legitimately access.</li>
<li>2.72.0 had suggested <code>Alt+Shift+N</code>; Chromium does not assign it, so 2.73.0 uses <code>Alt+Shift+J</code> — see <a href="../../measurements/chromium-alt-shift-shortcuts/">the measurement</a>.</li>
</ul>
""",
    footer="Based on the changelog entries 2.72.0 and 2.73.0, the code of 2.73.0 (background.js, options.html, locale files) and the acceptance report of 27 November 2026. “New” means new compared with the extension's own earlier versions; nothing is said about other products. Translations other than English and German are machine-assisted and not checked by native speakers. Corrections via the contact on the About page are taken up and noted here.",
)

HOWTO["de"] = dict(
    title="Eine Trefferliste Seite für Seite per Tastenkürzel sichern (ab Version 2.73.0)",
    short="Trefferliste Seite für Seite per Tastenkürzel sichern",
    desc="Alt+Shift+J sichert eine Seite und öffnet die nächste, Alt+Shift+M sichert eine Serie von bis zu 20 Seiten am Stück. Schritte, Haltebedingungen, Unterschiede zwischen Firefox und Chrome und was getestet wurde. Ab 2.73.0, seit 1. Dezember 2026 im Firefox-Store.",
    standfirst="Für Trefferlisten, Forenstränge und Kapitel über viele Seiten: Zwei Tastenkürzel sichern eine Seite und gehen zur nächsten, ohne dass man „weiter“ klickt und von Hand neu sichert. Beschrieben sind nur Schritte, die das Änderungsprotokoll und der Code von 2.73.0 tragen.",
    meta="Geschrieben am 1. Dezember 2026 aus Änderungsprotokoll und Code von 2.73.0 · getestet an vier verketteten lokalen Testseiten in Firefox",
    figures=[("2", "Kürzel: nächste Seite, Serie"), ("5 · 20", "Seiten je Serie: Standard · Höchstwert"), ("3 von 3", "Seiten im Serientest gesichert (Firefox, lokale Testseiten)"), ("2.73.0", "seit 1. Dezember 2026 im Firefox-Store")],
    body="""
<div class="box"><h3>Stand: seit 1. Dezember 2026 im Firefox-Store</h3><p>Diese Kürzel gibt es ab Version 2.73.0, gebaut und abgenommen am 27. November 2026 und seit dem 1. Dezember 2026 (19:17 Uhr) im Firefox-Store. Die Store-Datei entspricht dem abgenommenen Paket bis auf die Signaturdateien und die Formatierung des Manifests (geprüft am 1. Dezember 2026). Frühere Fassungen, auch 2.70.0, haben sie nicht. Der Chrome Web Store liefert derzeit 2.70.0 aus, die Kürzel gibt es in Chrome also noch nicht.</p></div>

<h2>Was die Kürzel tun</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Kürzel</th><th scope="col">Was geschieht</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Umschalt+Y</td><td>Sichert die ganze Seite als PDF, wie bisher.</td></tr>
<tr><td class="num">Alt+Umschalt+J</td><td>Sichert diese Seite als PDF und öffnet danach die nächste Seite im selben Tab. Dort erneut drücken, um weiterzumachen.</td></tr>
<tr><td class="num">Alt+Umschalt+M</td><td>Sichert bis zu N Seiten am Stück und folgt dem „weiter“-Hinweis der Seite selbst. Ordner oder PDF öffnen sich erst nach der letzten Seite; am Ende nennt eine Meldung die Zahl der gesicherten Seiten und, wenn früher Schluss war, den Grund.</td></tr>
</tbody></table></div>

<h2>Schritte</h2>
<ol>
<li>Die erste Seite der Trefferliste, des Forenstrangs oder des Kapitels öffnen.</li>
<li><code>Alt+Umschalt+M</code> für eine Serie drücken, oder <code>Alt+Umschalt+J</code>, um Seite für Seite zu gehen (auf jeder Seite erneut drücken).</li>
<li>Bei einer Serie die Meldung abwarten. Sie lautet „N Seite(n) gesichert.“ und nennt, wenn die Serie vor N endete, den Grund.</li>
<li>N ändern: in den Optionen der Erweiterung „Seiten je Serie (Tastenkürzel)“ einstellen, 1 bis 20, Standard 5. Dort stehen auch die Kürzel, die der Browser den beiden Befehlen tatsächlich zugewiesen hat.</li>
</ol>

<h2>Wie die nächste Seite gefunden wird</h2>
<p>Die Erweiterung nutzt dieselbe Navigationskarte, die Agenten bekommen: einen <code>rel="next"</code>-Verweis, nummerierte Seitenleisten und Bereichsleisten wie „1–50 | 51–100“. Geraten wird nichts. Bietet eine Seite kein solches Zeichen, sagt die Meldung „Keine nächste Seite gefunden.“</p>

<h2>Wann Schluss ist</h2>
<ul>
<li>keine nächste Seite gefunden;</li>
<li>die nächste Adresse wurde in diesem Lauf schon gesichert (eine Schleife);</li>
<li>die Seite ist eine Anmelde- oder Zahlungsseite — Meldung: „Angehalten vor einer Anmelde- oder Zahlungsseite.“;</li>
<li>eine Aufnahme schlägt fehl;</li>
<li>N Seiten sind gesichert.</li>
</ul>
<p>Ein Tastendruck, während die vorige Seite noch gesichert wird, zeigt „Aufnahme läuft bereits“.</p>

<h2>Firefox und Chrome</h2>
<p>Folgeseiten ohne neuen Tastendruck brauchen den Zugriff auf alle Websites. Firefox fragt ihn bei der Installation ab (seit 2.52.0), er lässt sich in den Firefox-Erweiterungseinstellungen abschalten; Chrome hat ihn nicht. Ohne ihn sichert eine Serie eine Seite, öffnet keine weitere und sagt: „Für weitere Seiten das Kürzel auf der nächsten Seite erneut drücken (dieser Browser gibt die Folgeseiten der Erweiterung nicht frei).“ <code>Alt+Umschalt+J</code> geht Seite für Seite auch in Chrome, sobald der Chrome Web Store 2.73.0 ausliefert.</p>

<h2>Was getestet wurde und was nicht</h2>
<ul>
<li><strong>Getestet:</strong> ein echter Firefox ohne Fenster, das gebaute Paket vorübergehend installiert, vier verkettete lokale Testseiten. Die Befehle wurden über ihre Tastenelemente im Browserfenster ausgelöst, den Weg, den ein Tastendruck nimmt, nicht durch einen körperlichen Tastendruck. „Nächste Seite“ auf Seite 1: ein PDF, Seite 2 offen. Serie mit 3: drei PDFs, Halt auf Seite 4. „Nächste Seite“ auf der letzten Seite: gesichert, keine Navigation. Volle Abnahme von 2.73.0 am 27. November 2026: alle Reihen bestanden.</li>
<li><strong>Nicht getestet:</strong> eine Serie in Chrome, echte öffentliche Seiten mit den Kürzeln, Firefox für Android.</li>
</ul>

<h2>Grenzen</h2>
<ul>
<li>Es hängt daran, dass die Seite ihre nächste Seite angibt; eine Trefferliste ohne ein solches Zeichen endet nach einer Seite.</li>
<li>Nach jeder Seite wartet die Erweiterung, bis sie geladen ist, und 0,8 Sekunden länger. Einen Mindestabstand je Website gibt es beim Kürzel nicht; bei längeren Serien die Nutzungsbedingungen der besuchten Seite beachten.</li>
<li>Jede Aufnahme entsteht auf Ihrem Gerät, die Seite wird nicht hochgeladen. Jede Aufnahme holt außerdem einen öffentlichen Zeitanker vom drand-Netz, das IP-Adresse und Uhrzeit sieht.</li>
<li>Nur aufnehmen, was Sie rechtmäßig abrufen dürfen.</li>
<li>2.72.0 hatte <code>Alt+Umschalt+N</code> vorgeschlagen; Chromium vergibt es nicht, deshalb nutzt 2.73.0 <code>Alt+Umschalt+J</code> — siehe <a href="../../measurements/chromium-alt-shift-shortcuts/">die Messung</a>.</li>
</ul>
""",
    footer="Grundlage sind die Änderungsprotokoll-Einträge 2.72.0 und 2.73.0, der Code von 2.73.0 (background.js, options.html, Sprachdateien) und der Abnahmebericht vom 27. November 2026. „Neu“ heißt neu gegenüber den eigenen früheren Fassungen der Erweiterung; über andere Produkte wird nichts ausgesagt. Übersetzungen außer Englisch und Deutsch sind maschinengestützt und nicht muttersprachlich geprüft. Korrekturen über den Kontakt auf der Seite „Offenlegung“ werden übernommen und hier vermerkt.",
)

# ----------------------------------------------------------------------------- MEASUREMENT
MESS["en"] = dict(
    title="Which Alt+Shift+letter shortcuts Chromium assigns to an extension: 17 of 26 in one measurement",
    short="Which Alt+Shift shortcuts Chromium assigns to an extension",
    desc="Alt+Shift+A to Alt+Shift+Z suggested by 26 test extensions in one Chromium build: 17 assigned, 9 not (A B C N P T W X Z), identical in three runs. Method, raw data, a way to repeat it and what it does not show.",
    standfirst="Full Page PDF Snap 2.72.0 was built with Alt+Shift+N for “save and open the next page”. The extension loaded and nothing failed, but the browser had not assigned the key. This note measures all 26 letters instead of the six checked by hand.",
    meta="Measured 1 December 2026 · Chromium 145.0.7632.6 on Linux · raw data under CC BY 4.0",
    figures=[("17 of 26", "letters assigned"), ("9", "not assigned: A B C N P T W X Z"), ("3 of 3", "runs with identical results"), ("1", "browser build measured")],
    kopf=("Result", "Letters", "Count"),
    zeilen=("Assigned", "Not assigned"),
    body="""
<h2>Why this was measured</h2>
<p>An extension suggests a shortcut in its manifest (<code>commands</code>, <code>suggested_key</code>). The browser may assign it or leave the command without a key — and nothing on screen says which. 2.72.0 suggested Alt+Shift+N; the command appeared without a shortcut. It was noticed before the version was uploaded, and 2.73.0 uses Alt+Shift+J. The changelog of 2.73.0 records a check of six letters (N, J, K, U, P, L) but no raw data. This note repeats it for all 26 and keeps the raw data.</p>

<h2>Result</h2>
{TABELLE}
<p>The same split came out in all three runs, each with a fresh browser profile. For six letters it agrees with the changelog entry of 27 November: N and P not assigned, J, K, U and L assigned.</p>

<h2>What it means for this extension</h2>
<p>Full Page PDF Snap suggests Alt+Shift+Y (capture), Alt+Shift+J (save and open the next page) and Alt+Shift+M (series). In this measurement Y, J and M are assigned. N, the key of the withdrawn 2.72.0, is not.</p>

<h2>Method</h2>
<p>One throwaway Manifest V3 extension per letter, each with a single command suggesting Alt+Shift+&lt;letter&gt;. Seven extensions per browser start, so four starts for 26 letters, unpacked, in a persistent profile, on a virtual display. For each extension an extension page was opened and <code>chrome.commands.getAll()</code> was read: an empty <code>shortcut</code> means the key was not assigned. No key was pressed. The whole sweep ran three times.</p>

<h2>Repeat it</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>Load it unpacked, open any page of the extension (for example an HTML file inside it) and run <code>chrome.commands.getAll(console.log)</code> there. A non-empty <code>shortcut</code> means assigned.</p>

<h2>What this does not show</h2>
<ul>
<li>One Chromium build (145.0.7632.6, Playwright build) on Linux under WSL2. Google Chrome, Microsoft Edge, Windows and macOS were not measured; the result can differ there.</li>
<li>Other installed extensions that claim the same keys can change the outcome; here each key was suggested by one extension only.</li>
<li><code>getAll()</code> reports the assignment, not that a key press reaches the extension.</li>
<li>Why a key is not assigned was not investigated.</li>
<li>Users can change shortcuts in the browser at any time.</li>
</ul>
""",
    footer="Raw data: /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). The script used is not published. The statements describe one measurement on the date given; browser versions change. No statement is made about other extensions or about any browser maker's intentions. Translations other than English and German are machine-assisted and not checked by native speakers. Corrections via the contact on the About page are taken up and noted here.",
)

MESS["de"] = dict(
    title="Welche Alt+Umschalt+Buchstabe-Kürzel Chromium einer Erweiterung zuweist: 17 von 26 in einer Messung",
    short="Welche Alt+Umschalt-Kürzel Chromium einer Erweiterung zuweist",
    desc="Alt+Umschalt+A bis Alt+Umschalt+Z, von 26 Testerweiterungen in einem Chromium-Bau vorgeschlagen: 17 zugewiesen, 9 nicht (A B C N P T W X Z), in drei Läufen gleich. Methode, Rohdaten, eine Wiederholung und was die Messung nicht zeigt.",
    standfirst="Full Page PDF Snap 2.72.0 wurde mit Alt+Umschalt+N für „sichern und nächste Seite öffnen“ gebaut. Die Erweiterung lud, nichts schlug fehl, aber der Browser hatte die Taste nicht zugewiesen. Diese Notiz misst alle 26 Buchstaben statt der sechs, die von Hand geprüft wurden.",
    meta="Gemessen am 1. Dezember 2026 · Chromium 145.0.7632.6 unter Linux · Rohdaten unter CC BY 4.0",
    figures=[("17 von 26", "Buchstaben zugewiesen"), ("9", "nicht zugewiesen: A B C N P T W X Z"), ("3 von 3", "Läufe mit gleichem Ergebnis"), ("1", "gemessener Browser-Bau")],
    kopf=("Ergebnis", "Buchstaben", "Anzahl"),
    zeilen=("Zugewiesen", "Nicht zugewiesen"),
    body="""
<h2>Warum gemessen wurde</h2>
<p>Eine Erweiterung schlägt im Manifest ein Kürzel vor (<code>commands</code>, <code>suggested_key</code>). Der Browser kann es zuweisen oder den Befehl ohne Taste lassen — und nichts auf dem Bildschirm sagt, was geschah. 2.72.0 schlug Alt+Umschalt+N vor; der Befehl erschien ohne Kürzel. Es fiel vor dem Hochladen der Fassung auf, 2.73.0 nutzt Alt+Umschalt+J. Das Änderungsprotokoll von 2.73.0 hält eine Prüfung von sechs Buchstaben fest (N, J, K, U, P, L), aber keine Rohdaten. Diese Notiz wiederholt sie für alle 26 und bewahrt die Rohdaten.</p>

<h2>Ergebnis</h2>
{TABELLE}
<p>In allen drei Läufen, jeweils mit neuem Browserprofil, kam dieselbe Aufteilung heraus. Für sechs Buchstaben deckt sie sich mit dem Protokolleintrag vom 27. November: N und P nicht zugewiesen, J, K, U und L zugewiesen.</p>

<h2>Was das für diese Erweiterung heißt</h2>
<p>Full Page PDF Snap schlägt Alt+Umschalt+Y (Aufnahme), Alt+Umschalt+J (sichern und nächste Seite öffnen) und Alt+Umschalt+M (Serie) vor. In dieser Messung sind Y, J und M zugewiesen. N, die Taste der zurückgezogenen 2.72.0, ist es nicht.</p>

<h2>Methode</h2>
<p>Eine Wegwerf-Erweiterung (Manifest V3) je Buchstabe, jeweils mit einem einzigen Befehl, der Alt+Umschalt+&lt;Buchstabe&gt; vorschlägt. Sieben Erweiterungen je Browserstart, also vier Starts für 26 Buchstaben, entpackt geladen, in einem dauerhaften Profil, auf einer virtuellen Anzeige. Zu jeder Erweiterung wurde eine Erweiterungsseite geöffnet und <code>chrome.commands.getAll()</code> gelesen: ein leeres <code>shortcut</code> heißt, die Taste wurde nicht zugewiesen. Es wurde keine Taste gedrückt. Der ganze Durchlauf lief dreimal.</p>

<h2>Selbst wiederholen</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>Entpackt laden, irgendeine Seite der Erweiterung öffnen (etwa eine HTML-Datei darin) und dort <code>chrome.commands.getAll(console.log)</code> ausführen. Ein nicht leeres <code>shortcut</code> heißt zugewiesen.</p>

<h2>Was das nicht zeigt</h2>
<ul>
<li>Ein Chromium-Bau (145.0.7632.6, Playwright-Bau) unter Linux in WSL2. Google Chrome, Microsoft Edge, Windows und macOS wurden nicht gemessen; dort kann das Ergebnis abweichen.</li>
<li>Andere installierte Erweiterungen, die dieselben Tasten beanspruchen, können das Ergebnis ändern; hier schlug jede Taste nur eine Erweiterung vor.</li>
<li><code>getAll()</code> meldet die Zuweisung, nicht, dass ein Tastendruck die Erweiterung erreicht.</li>
<li>Warum eine Taste nicht zugewiesen wird, wurde nicht untersucht.</li>
<li>Nutzerinnen und Nutzer können Kürzel jederzeit im Browser ändern.</li>
</ul>
""",
    footer="Rohdaten: /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). Das verwendete Skript ist nicht veröffentlicht. Die Aussagen beschreiben eine Messung am genannten Tag; Browserversionen ändern sich. Über andere Erweiterungen oder Absichten eines Browserherstellers wird nichts ausgesagt. Übersetzungen außer Englisch und Deutsch sind maschinengestützt und nicht muttersprachlich geprüft. Korrekturen über den Kontakt auf der Seite „Offenlegung“ werden übernommen und hier vermerkt.",
)

# ================================================================== es / fr / it  (how-to + measurement)
HOWTO["es"] = dict(
    title="Guardar una lista de resultados página a página con un atajo de teclado (desde la versión 2.73.0)",
    short="Guardar una lista de resultados página a página con un atajo",
    desc="Alt+Mayús+J guarda una página y abre la siguiente; Alt+Mayús+M guarda una serie de hasta 20 páginas seguidas. Pasos, condiciones de parada, diferencias entre Firefox y Chrome y qué se probó. Disponible desde 2.73.0, en la tienda de Firefox desde el 1 de diciembre de 2026.",
    standfirst="Para listas de resultados, hilos de foro y capítulos de muchas páginas: dos atajos guardan una página y pasan a la siguiente, sin pulsar «siguiente» y guardar a mano cada vez. Solo se describen pasos que respaldan el registro de cambios y el código de 2.73.0.",
    meta="Escrito el 1 de diciembre de 2026 a partir del registro de cambios y del código de 2.73.0 · probado con cuatro páginas de prueba locales encadenadas en Firefox",
    figures=[("2", "atajos: página siguiente, serie"), ("5 · 20", "páginas por serie: valor por defecto · máximo"), ("3 de 3", "páginas guardadas en la prueba de serie (Firefox, páginas de prueba locales)"), ("2.73.0", "en la tienda de Firefox desde el 1 de diciembre de 2026")],
    body="""
<div class="box"><h3>Estado: en la tienda de Firefox desde el 1 de diciembre de 2026</h3><p>Estos atajos existen desde la versión 2.73.0, compilada y aceptada el 27 de noviembre de 2026 y en la tienda de Firefox desde el 1 de diciembre de 2026 (19:17, hora local). El archivo de la tienda coincide con el paquete aceptado salvo los archivos de firma y el formato del manifiesto (comprobado el 1 de diciembre de 2026). Las versiones anteriores, incluida la 2.70.0, no los tienen. La Chrome Web Store sirve por ahora la 2.70.0, así que los atajos aún no están en Chrome.</p></div>

<h2>Qué hacen los atajos</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Atajo</th><th scope="col">Qué ocurre</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Mayús+Y</td><td>Guarda la página entera como PDF, como hasta ahora.</td></tr>
<tr><td class="num">Alt+Mayús+J</td><td>Guarda esta página como PDF y abre la siguiente en la misma pestaña. Púlselo de nuevo allí para continuar.</td></tr>
<tr><td class="num">Alt+Mayús+M</td><td>Guarda hasta N páginas seguidas siguiendo el indicador «siguiente» de la propia página. La carpeta o el PDF se abren solo tras la última página; al final un aviso indica cuántas páginas se guardaron y, si paró antes, el motivo.</td></tr>
</tbody></table></div>

<h2>Pasos</h2>
<ol>
<li>Abra la primera página de la lista de resultados, del hilo del foro o del capítulo.</li>
<li>Pulse <code>Alt+Mayús+M</code> para una serie, o <code>Alt+Mayús+J</code> para ir de página en página (púlselo en cada página).</li>
<li>En una serie, espere el aviso. Dice «N página(s) guardada(s).» y, si la serie terminó antes de N, el motivo.</li>
<li>Para cambiar N, abra las opciones de la extensión y ajuste «Páginas por serie (atajo de teclado)»: de 1 a 20, por defecto 5. Ahí también se ven los atajos que el navegador asignó realmente a los dos comandos.</li>
</ol>

<h2>Cómo se encuentra la página siguiente</h2>
<p>La extensión usa el mismo mapa de navegación que reciben los agentes: un enlace <code>rel="next"</code>, barras de páginas numeradas y barras de rangos como «1–50 | 51–100». No se adivina nada. Si una página no ofrece ninguna de esas señales, el aviso dice «No se encontró una página siguiente.»</p>

<h2>Cuándo se detiene</h2>
<ul>
<li>no se encuentra una página siguiente;</li>
<li>la dirección siguiente ya se guardó en esta ejecución (un bucle);</li>
<li>la página es de inicio de sesión o de pago — aviso: «Detenido antes de una página de inicio de sesión o de pago.»;</li>
<li>falla una captura;</li>
<li>se guardan N páginas.</li>
</ul>
<p>Si se pulsa una tecla mientras la página anterior aún se guarda, aparece «Ya hay una captura en curso».</p>

<h2>Firefox y Chrome</h2>
<p>Seguir las páginas sin una nueva pulsación necesita acceso a todos los sitios web. Firefox lo pide al instalar (desde 2.52.0) y puede desactivarse en los ajustes de extensiones de Firefox; Chrome no lo tiene. Sin él, una serie guarda una página, no abre ninguna más y dice: «Para más páginas, pulse de nuevo el atajo en la página siguiente (este navegador no abre las páginas siguientes a la extensión).» <code>Alt+Mayús+J</code> funciona página a página también en Chrome, cuando la Chrome Web Store entregue 2.73.0.</p>

<h2>Qué se probó y qué no</h2>
<ul>
<li><strong>Probado:</strong> un Firefox real sin ventana, el paquete compilado instalado temporalmente, cuatro páginas de prueba locales encadenadas. Los comandos se activaron mediante sus elementos de tecla en la ventana del navegador, el camino que sigue una pulsación, no con una pulsación física. «Página siguiente» en la página 1: un PDF y la página 2 abierta. Serie de 3: tres PDF, parada en la página 4. «Página siguiente» en la última página: guardada, sin navegación. Aceptación completa de 2.73.0 el 27 de noviembre de 2026: todas las baterías superadas.</li>
<li><strong>No probado:</strong> una serie en Chrome, páginas públicas reales con los atajos, Firefox para Android.</li>
</ul>

<h2>Límites</h2>
<ul>
<li>Depende de que la página indique su página siguiente; una lista de resultados sin esa señal termina tras una página.</li>
<li>Tras cada página, la extensión espera a que cargue y 0,8 segundos más. El atajo no tiene una pausa mínima por sitio web; en series largas, respete las condiciones del sitio que visita.</li>
<li>Cada captura se genera en su dispositivo y la página no se sube. Cada captura también obtiene un ancla temporal pública de la red drand, que ve su dirección IP y la hora.</li>
<li>Capture solo lo que puede consultar legítimamente.</li>
<li>2.72.0 había propuesto <code>Alt+Mayús+N</code>; Chromium no lo asigna, así que 2.73.0 usa <code>Alt+Mayús+J</code> — véase <a href="../../measurements/chromium-alt-shift-shortcuts/">la medición</a>.</li>
</ul>
""",
    footer="Base: las entradas 2.72.0 y 2.73.0 del registro de cambios, el código de 2.73.0 (background.js, options.html, archivos de idioma) y el informe de aceptación del 27 de noviembre de 2026. «Nuevo» significa nuevo respecto a las versiones anteriores de la propia extensión; no se afirma nada sobre otros productos. Las traducciones distintas del inglés y el alemán se hicieron con ayuda automática y no las han revisado hablantes nativos. Las correcciones a través del contacto de la página About se recogen y se anotan aquí.",
)

HOWTO["fr"] = dict(
    title="Enregistrer une liste de résultats page par page avec un raccourci clavier (à partir de la version 2.73.0)",
    short="Enregistrer une liste de résultats page par page avec un raccourci",
    desc="Alt+Maj+J enregistre une page et ouvre la suivante ; Alt+Maj+M enregistre une série de jusqu’à 20 pages à la suite. Étapes, conditions d’arrêt, différences entre Firefox et Chrome et ce qui a été testé. Disponible à partir de 2.73.0, dans le store Firefox depuis le 1er décembre 2026.",
    standfirst="Pour les listes de résultats, fils de forum et chapitres répartis sur de nombreuses pages : deux raccourcis enregistrent une page et passent à la suivante, sans cliquer sur « suivant » puis enregistrer à la main. Seules sont décrites les étapes que le journal des modifications et le code de 2.73.0 étayent.",
    meta="Rédigé le 1er décembre 2026 d’après le journal des modifications et le code de 2.73.0 · testé sur quatre pages de test locales enchaînées dans Firefox",
    figures=[("2", "raccourcis : page suivante, série"), ("5 · 20", "pages par série : défaut · maximum"), ("3 sur 3", "pages enregistrées dans le test de série (Firefox, pages de test locales)"), ("2.73.0", "dans le store Firefox depuis le 1er décembre 2026")],
    body="""
<div class="box"><h3>État : dans le store Firefox depuis le 1er décembre 2026</h3><p>Ces raccourcis existent à partir de la version 2.73.0, construite et acceptée le 27 novembre 2026 et dans le store Firefox depuis le 1er décembre 2026 (19 h 17, heure locale). Le fichier du store correspond au paquet accepté, à part les fichiers de signature et la mise en forme du manifeste (vérifié le 1er décembre 2026). Les versions antérieures, dont la 2.70.0, ne les ont pas. Le Chrome Web Store sert pour l’instant la 2.70.0 : les raccourcis ne sont donc pas encore dans Chrome.</p></div>

<h2>Ce que font les raccourcis</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Raccourci</th><th scope="col">Ce qui se passe</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Maj+Y</td><td>Enregistre la page entière en PDF, comme avant.</td></tr>
<tr><td class="num">Alt+Maj+J</td><td>Enregistre cette page en PDF, puis ouvre la page suivante dans le même onglet. Appuyez de nouveau là pour continuer.</td></tr>
<tr><td class="num">Alt+Maj+M</td><td>Enregistre jusqu’à N pages à la suite en suivant l’indication « suivant » de la page elle-même. Le dossier ou le PDF ne s’ouvre qu’après la dernière page ; à la fin, un message indique le nombre de pages enregistrées et, en cas d’arrêt anticipé, la raison.</td></tr>
</tbody></table></div>

<h2>Étapes</h2>
<ol>
<li>Ouvrez la première page de la liste de résultats, du fil de forum ou du chapitre.</li>
<li>Appuyez sur <code>Alt+Maj+M</code> pour une série, ou sur <code>Alt+Maj+J</code> pour avancer page par page (à refaire sur chaque page).</li>
<li>Pour une série, attendez le message. Il dit « N page(s) enregistrée(s). » et, si la série s’est arrêtée avant N, la raison.</li>
<li>Pour changer N, ouvrez les options de l’extension et réglez « Pages par série (raccourci clavier) » : de 1 à 20, 5 par défaut. On y voit aussi les raccourcis que le navigateur a réellement attribués aux deux commandes.</li>
</ol>

<h2>Comment la page suivante est trouvée</h2>
<p>L’extension utilise la même carte de navigation que celle donnée aux agents : un lien <code>rel="next"</code>, des barres de pages numérotées et des barres de plages comme « 1–50 | 51–100 ». Rien n’est deviné. Si une page n’offre aucun de ces signes, le message dit « Aucune page suivante trouvée. »</p>

<h2>Quand elle s’arrête</h2>
<ul>
<li>aucune page suivante n’est trouvée ;</li>
<li>l’adresse suivante a déjà été enregistrée lors de ce passage (une boucle) ;</li>
<li>la page est une page de connexion ou de paiement — message : « Arrêté avant une page de connexion ou de paiement. » ;</li>
<li>une capture échoue ;</li>
<li>N pages sont enregistrées.</li>
</ul>
<p>Une frappe pendant que la page précédente est encore en cours d’enregistrement affiche « Une capture est déjà en cours ».</p>

<h2>Firefox et Chrome</h2>
<p>Suivre les pages sans nouvelle frappe exige l’accès à tous les sites web. Firefox le demande à l’installation (depuis 2.52.0) et il peut être désactivé dans les réglages d’extensions de Firefox ; Chrome ne l’a pas. Sans lui, une série enregistre une page, n’en ouvre aucune autre et dit : « Pour d'autres pages, appuyez à nouveau sur le raccourci sur la page suivante (ce navigateur n'ouvre pas les pages suivantes à l'extension). » <code>Alt+Maj+J</code> fonctionne page par page aussi dans Chrome, dès que le Chrome Web Store livre 2.73.0.</p>

<h2>Ce qui a été testé, et ce qui ne l’a pas été</h2>
<ul>
<li><strong>Testé :</strong> un vrai Firefox sans fenêtre, le paquet construit installé temporairement, quatre pages de test locales enchaînées. Les commandes ont été déclenchées par leurs éléments de touche dans la fenêtre du navigateur, le chemin qu’emprunte une frappe, et non par une frappe physique. « Page suivante » sur la page 1 : un PDF et la page 2 ouverte. Série de 3 : trois PDF, arrêt sur la page 4. « Page suivante » sur la dernière page : enregistrée, aucune navigation. Recette complète de 2.73.0 le 27 novembre 2026 : toutes les séries réussies.</li>
<li><strong>Non testé :</strong> une série dans Chrome, de vraies pages publiques avec les raccourcis, Firefox pour Android.</li>
</ul>

<h2>Limites</h2>
<ul>
<li>Cela dépend de ce que la page indique sa page suivante ; une liste de résultats sans ce signe s’arrête après une page.</li>
<li>Après chaque page, l’extension attend son chargement puis 0,8 seconde de plus. Le raccourci n’a pas de pause minimale par site web ; pour de longues séries, respectez les conditions du site visité.</li>
<li>Chaque capture est produite sur votre appareil et la page n’est pas envoyée. Chaque capture récupère aussi une ancre temporelle publique auprès du réseau drand, qui voit votre adresse IP et l’heure.</li>
<li>Ne capturez que ce que vous avez légitimement le droit de consulter.</li>
<li>2.72.0 avait proposé <code>Alt+Maj+N</code> ; Chromium ne l’attribue pas, c’est pourquoi 2.73.0 utilise <code>Alt+Maj+J</code> — voir <a href="../../measurements/chromium-alt-shift-shortcuts/">la mesure</a>.</li>
</ul>
""",
    footer="Base : les entrées 2.72.0 et 2.73.0 du journal des modifications, le code de 2.73.0 (background.js, options.html, fichiers de langue) et le rapport de recette du 27 novembre 2026. « Nouveau » signifie nouveau par rapport aux versions antérieures de l’extension elle-même ; rien n’est affirmé sur d’autres produits. Les traductions autres que l’anglais et l’allemand ont été faites avec une aide automatique et n’ont pas été relues par des locuteurs natifs. Les corrections envoyées via le contact de la page About sont reprises et signalées ici.",
)

HOWTO["it"] = dict(
    title="Salvare un elenco di risultati pagina per pagina con una scorciatoia da tastiera (dalla versione 2.73.0)",
    short="Salvare un elenco di risultati pagina per pagina con una scorciatoia",
    desc="Alt+Maiusc+J salva una pagina e apre la successiva; Alt+Maiusc+M salva una serie di fino a 20 pagine di seguito. Passaggi, condizioni di arresto, differenze tra Firefox e Chrome e cosa è stato provato. Disponibile dalla 2.73.0, nello store di Firefox dal 1° dicembre 2026.",
    standfirst="Per elenchi di risultati, discussioni di forum e capitoli su molte pagine: due scorciatoie salvano una pagina e passano alla successiva, senza cliccare «avanti» e salvare a mano ogni volta. Sono descritti solo passaggi sostenuti dal registro delle modifiche e dal codice della 2.73.0.",
    meta="Scritto il 1° dicembre 2026 dal registro delle modifiche e dal codice della 2.73.0 · provato su quattro pagine di prova locali concatenate in Firefox",
    figures=[("2", "scorciatoie: pagina successiva, serie"), ("5 · 20", "pagine per serie: predefinito · massimo"), ("3 su 3", "pagine salvate nella prova di serie (Firefox, pagine di prova locali)"), ("2.73.0", "nello store di Firefox dal 1° dicembre 2026")],
    body="""
<div class="box"><h3>Stato: nello store di Firefox dal 1° dicembre 2026</h3><p>Queste scorciatoie esistono dalla versione 2.73.0, compilata e accettata il 27 novembre 2026 e nello store di Firefox dal 1° dicembre 2026 (19:17, ora locale). Il file dello store corrisponde al pacchetto accettato, a parte i file di firma e la formattazione del manifest (verificato il 1° dicembre 2026). Le versioni precedenti, compresa la 2.70.0, non le hanno. Il Chrome Web Store serve per ora la 2.70.0, quindi le scorciatoie non sono ancora in Chrome.</p></div>

<h2>Cosa fanno le scorciatoie</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Scorciatoia</th><th scope="col">Cosa succede</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Maiusc+Y</td><td>Salva l’intera pagina come PDF, come prima.</td></tr>
<tr><td class="num">Alt+Maiusc+J</td><td>Salva questa pagina come PDF, poi apre la successiva nella stessa scheda. Premila di nuovo lì per continuare.</td></tr>
<tr><td class="num">Alt+Maiusc+M</td><td>Salva fino a N pagine di seguito seguendo l’indicazione «avanti» della pagina stessa. La cartella o il PDF si aprono solo dopo l’ultima pagina; alla fine un avviso indica quante pagine sono state salvate e, se si è fermata prima, il motivo.</td></tr>
</tbody></table></div>

<h2>Passaggi</h2>
<ol>
<li>Apri la prima pagina dell’elenco di risultati, della discussione o del capitolo.</li>
<li>Premi <code>Alt+Maiusc+M</code> per una serie, oppure <code>Alt+Maiusc+J</code> per andare pagina per pagina (da premere su ogni pagina).</li>
<li>Per una serie, attendi l’avviso. Dice «N pagina/e salvata/e.» e, se la serie è finita prima di N, il motivo.</li>
<li>Per cambiare N, apri le opzioni dell’estensione e imposta «Pagine per serie (scorciatoia da tastiera)»: da 1 a 20, predefinito 5. Lì si vedono anche le scorciatoie che il browser ha effettivamente assegnato ai due comandi.</li>
</ol>

<h2>Come si trova la pagina successiva</h2>
<p>L’estensione usa la stessa mappa di navigazione che ricevono gli agenti: un collegamento <code>rel="next"</code>, barre di pagine numerate e barre di intervalli come «1–50 | 51–100». Non si indovina nulla. Se una pagina non offre alcun segno del genere, l’avviso dice «Nessuna pagina successiva trovata.»</p>

<h2>Quando si ferma</h2>
<ul>
<li>non si trova una pagina successiva;</li>
<li>l’indirizzo successivo è già stato salvato in questo passaggio (un ciclo);</li>
<li>la pagina è di accesso o di pagamento — avviso: «Interrotto prima di una pagina di accesso o di pagamento.»;</li>
<li>una cattura fallisce;</li>
<li>sono state salvate N pagine.</li>
</ul>
<p>Un tasto premuto mentre la pagina precedente è ancora in salvataggio mostra «Una cattura è già in corso».</p>

<h2>Firefox e Chrome</h2>
<p>Seguire le pagine senza una nuova pressione richiede l’accesso a tutti i siti web. Firefox lo chiede all’installazione (dalla 2.52.0) e può essere disattivato nelle impostazioni delle estensioni di Firefox; Chrome non lo ha. Senza, una serie salva una pagina, non ne apre altre e dice: «Per altre pagine premi di nuovo la scorciatoia sulla pagina successiva (questo browser non apre le pagine successive all'estensione).» <code>Alt+Maiusc+J</code> funziona pagina per pagina anche in Chrome, appena il Chrome Web Store consegna la 2.73.0.</p>

<h2>Cosa è stato provato e cosa no</h2>
<ul>
<li><strong>Provato:</strong> un Firefox reale senza finestra, il pacchetto compilato installato temporaneamente, quattro pagine di prova locali concatenate. I comandi sono stati attivati tramite i loro elementi tasto nella finestra del browser, il percorso che segue una pressione, non con una pressione fisica. «Pagina successiva» sulla pagina 1: un PDF e la pagina 2 aperta. Serie di 3: tre PDF, arresto sulla pagina 4. «Pagina successiva» sull’ultima pagina: salvata, nessuna navigazione. Collaudo completo della 2.73.0 il 27 novembre 2026: tutte le batterie superate.</li>
<li><strong>Non provato:</strong> una serie in Chrome, pagine pubbliche reali con le scorciatoie, Firefox per Android.</li>
</ul>

<h2>Limiti</h2>
<ul>
<li>Dipende dal fatto che la pagina indichi la propria pagina successiva; un elenco senza questo segno termina dopo una pagina.</li>
<li>Dopo ogni pagina l’estensione attende il caricamento e altri 0,8 secondi. La scorciatoia non ha una pausa minima per sito web; per serie lunghe, rispetta le condizioni del sito visitato.</li>
<li>Ogni cattura viene creata sul tuo dispositivo e la pagina non viene caricata. Ogni cattura recupera inoltre un’àncora temporale pubblica dalla rete drand, che vede il tuo indirizzo IP e l’ora.</li>
<li>Cattura solo ciò che puoi consultare legittimamente.</li>
<li>La 2.72.0 aveva proposto <code>Alt+Maiusc+N</code>; Chromium non lo assegna, perciò la 2.73.0 usa <code>Alt+Maiusc+J</code> — vedi <a href="../../measurements/chromium-alt-shift-shortcuts/">la misura</a>.</li>
</ul>
""",
    footer="Base: le voci 2.72.0 e 2.73.0 del registro delle modifiche, il codice della 2.73.0 (background.js, options.html, file di lingua) e il rapporto di collaudo del 27 novembre 2026. «Nuovo» significa nuovo rispetto alle versioni precedenti dell’estensione stessa; non si afferma nulla su altri prodotti. Le traduzioni diverse da inglese e tedesco sono state fatte con assistenza automatica e non controllate da madrelingua. Le correzioni tramite il contatto della pagina About vengono recepite e annotate qui.",
)

MESS["es"] = dict(
    title="Qué atajos Alt+Mayús+letra asigna Chromium a una extensión: 17 de 26 en una medición",
    short="Qué atajos Alt+Mayús asigna Chromium a una extensión",
    desc="De Alt+Mayús+A a Alt+Mayús+Z, propuestos por 26 extensiones de prueba en una compilación de Chromium: 17 asignados, 9 no (A B C N P T W X Z), idéntico en tres ejecuciones. Método, datos brutos, cómo repetirlo y lo que no demuestra.",
    standfirst="Full Page PDF Snap 2.72.0 se compiló con Alt+Mayús+N para «guardar y abrir la página siguiente». La extensión cargó y nada falló, pero el navegador no había asignado la tecla. Esta nota mide las 26 letras en lugar de las seis comprobadas a mano.",
    meta="Medido el 1 de diciembre de 2026 · Chromium 145.0.7632.6 en Linux · datos brutos bajo CC BY 4.0",
    figures=[("17 de 26", "letras asignadas"), ("9", "no asignadas: A B C N P T W X Z"), ("3 de 3", "ejecuciones con resultado idéntico"), ("1", "compilación de navegador medida")],
    kopf=("Resultado", "Letras", "Cantidad"),
    zeilen=("Asignadas", "No asignadas"),
    body="""
<h2>Por qué se midió</h2>
<p>Una extensión propone un atajo en su manifiesto (<code>commands</code>, <code>suggested_key</code>). El navegador puede asignarlo o dejar el comando sin tecla, y nada en pantalla dice qué ocurrió. 2.72.0 propuso Alt+Mayús+N; el comando apareció sin atajo. Se notó antes de subir la versión y 2.73.0 usa Alt+Mayús+J. El registro de cambios de 2.73.0 anota una comprobación de seis letras (N, J, K, U, P, L) pero ningún dato bruto. Esta nota la repite para las 26 y conserva los datos brutos.</p>

<h2>Resultado</h2>
{TABELLE}
<p>En las tres ejecuciones, cada una con un perfil de navegador nuevo, salió el mismo reparto. Para seis letras coincide con la anotación del 27 de noviembre: N y P no asignadas; J, K, U y L asignadas.</p>

<h2>Qué significa para esta extensión</h2>
<p>Full Page PDF Snap propone Alt+Mayús+Y (captura), Alt+Mayús+J (guardar y abrir la página siguiente) y Alt+Mayús+M (serie). En esta medición Y, J y M están asignadas. N, la tecla de la 2.72.0 retirada, no.</p>

<h2>Método</h2>
<p>Una extensión desechable (Manifest V3) por letra, cada una con un único comando que propone Alt+Mayús+&lt;letra&gt;. Siete extensiones por inicio del navegador, es decir, cuatro inicios para 26 letras, cargadas sin empaquetar, en un perfil persistente, sobre una pantalla virtual. Para cada extensión se abrió una página de la extensión y se leyó <code>chrome.commands.getAll()</code>: un <code>shortcut</code> vacío significa que la tecla no se asignó. No se pulsó ninguna tecla. Todo el barrido se ejecutó tres veces.</p>

<h2>Repítalo</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>Cárguela sin empaquetar, abra cualquier página de la extensión (por ejemplo un archivo HTML dentro de ella) y ejecute allí <code>chrome.commands.getAll(console.log)</code>. Un <code>shortcut</code> no vacío significa asignada.</p>

<h2>Lo que esto no demuestra</h2>
<ul>
<li>Una compilación de Chromium (145.0.7632.6, compilación de Playwright) en Linux bajo WSL2. Google Chrome, Microsoft Edge, Windows y macOS no se midieron; el resultado puede diferir allí.</li>
<li>Otras extensiones instaladas que reclamen las mismas teclas pueden cambiar el resultado; aquí cada tecla la proponía una sola extensión.</li>
<li><code>getAll()</code> informa de la asignación, no de que una pulsación llegue a la extensión.</li>
<li>No se investigó por qué una tecla no se asigna.</li>
<li>Los usuarios pueden cambiar los atajos en el navegador en cualquier momento.</li>
</ul>
""",
    footer="Datos brutos: /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). El script utilizado no está publicado. Las afirmaciones describen una medición en la fecha indicada; las versiones de los navegadores cambian. No se afirma nada sobre otras extensiones ni sobre las intenciones de ningún fabricante de navegadores. Las traducciones distintas del inglés y el alemán se hicieron con ayuda automática y no las han revisado hablantes nativos. Las correcciones a través del contacto de la página About se recogen y se anotan aquí.",
)

MESS["fr"] = dict(
    title="Quels raccourcis Alt+Maj+lettre Chromium attribue à une extension : 17 sur 26 dans une mesure",
    short="Quels raccourcis Alt+Maj Chromium attribue à une extension",
    desc="De Alt+Maj+A à Alt+Maj+Z, proposés par 26 extensions de test dans une construction de Chromium : 17 attribués, 9 non (A B C N P T W X Z), identique sur trois passages. Méthode, données brutes, comment la refaire et ce qu’elle ne montre pas.",
    standfirst="Full Page PDF Snap 2.72.0 avait été construite avec Alt+Maj+N pour « enregistrer et ouvrir la page suivante ». L’extension se chargeait et rien n’échouait, mais le navigateur n’avait pas attribué la touche. Cette note mesure les 26 lettres au lieu des six vérifiées à la main.",
    meta="Mesuré le 1er décembre 2026 · Chromium 145.0.7632.6 sous Linux · données brutes sous CC BY 4.0",
    figures=[("17 sur 26", "lettres attribuées"), ("9", "non attribuées : A B C N P T W X Z"), ("3 sur 3", "passages au résultat identique"), ("1", "construction de navigateur mesurée")],
    kopf=("Résultat", "Lettres", "Nombre"),
    zeilen=("Attribuées", "Non attribuées"),
    body="""
<h2>Pourquoi cette mesure</h2>
<p>Une extension propose un raccourci dans son manifeste (<code>commands</code>, <code>suggested_key</code>). Le navigateur peut l’attribuer ou laisser la commande sans touche — et rien à l’écran ne dit ce qui s’est passé. 2.72.0 proposait Alt+Maj+N ; la commande est apparue sans raccourci. Cela a été remarqué avant la publication de la version, et 2.73.0 utilise Alt+Maj+J. Le journal des modifications de 2.73.0 consigne une vérification de six lettres (N, J, K, U, P, L), mais aucune donnée brute. Cette note la refait pour les 26 et conserve les données brutes.</p>

<h2>Résultat</h2>
{TABELLE}
<p>Les trois passages, chacun avec un profil de navigateur neuf, ont donné la même répartition. Pour six lettres, elle concorde avec l’entrée du 27 novembre : N et P non attribuées, J, K, U et L attribuées.</p>

<h2>Ce que cela signifie pour cette extension</h2>
<p>Full Page PDF Snap propose Alt+Maj+Y (capture), Alt+Maj+J (enregistrer et ouvrir la page suivante) et Alt+Maj+M (série). Dans cette mesure, Y, J et M sont attribuées. N, la touche de 2.72.0 retirée, ne l’est pas.</p>

<h2>Méthode</h2>
<p>Une extension jetable (Manifest V3) par lettre, chacune avec une seule commande proposant Alt+Maj+&lt;lettre&gt;. Sept extensions par démarrage du navigateur, donc quatre démarrages pour 26 lettres, chargées non empaquetées, dans un profil persistant, sur un affichage virtuel. Pour chaque extension, une page de l’extension a été ouverte et <code>chrome.commands.getAll()</code> lu : un <code>shortcut</code> vide signifie que la touche n’a pas été attribuée. Aucune touche n’a été pressée. Le balayage complet a été exécuté trois fois.</p>

<h2>La refaire soi-même</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>La charger non empaquetée, ouvrir n’importe quelle page de l’extension (par exemple un fichier HTML qu’elle contient) et y exécuter <code>chrome.commands.getAll(console.log)</code>. Un <code>shortcut</code> non vide signifie attribuée.</p>

<h2>Ce que cela ne montre pas</h2>
<ul>
<li>Une construction de Chromium (145.0.7632.6, construction Playwright) sous Linux dans WSL2. Google Chrome, Microsoft Edge, Windows et macOS n’ont pas été mesurés ; le résultat peut y différer.</li>
<li>D’autres extensions installées qui revendiquent les mêmes touches peuvent changer le résultat ; ici chaque touche n’était proposée que par une seule extension.</li>
<li><code>getAll()</code> indique l’attribution, pas qu’une frappe parvienne à l’extension.</li>
<li>La raison pour laquelle une touche n’est pas attribuée n’a pas été étudiée.</li>
<li>Les utilisateurs peuvent modifier les raccourcis dans le navigateur à tout moment.</li>
</ul>
""",
    footer="Données brutes : /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). Le script utilisé n’est pas publié. Les énoncés décrivent une mesure à la date indiquée ; les versions des navigateurs changent. Rien n’est affirmé sur d’autres extensions ni sur les intentions d’un éditeur de navigateur. Les traductions autres que l’anglais et l’allemand ont été faites avec une aide automatique et n’ont pas été relues par des locuteurs natifs. Les corrections envoyées via le contact de la page About sont reprises et signalées ici.",
)

MESS["it"] = dict(
    title="Quali scorciatoie Alt+Maiusc+lettera Chromium assegna a un’estensione: 17 su 26 in una misura",
    short="Quali scorciatoie Alt+Maiusc Chromium assegna a un’estensione",
    desc="Da Alt+Maiusc+A ad Alt+Maiusc+Z, proposte da 26 estensioni di prova in una build di Chromium: 17 assegnate, 9 no (A B C N P T W X Z), identico in tre esecuzioni. Metodo, dati grezzi, come ripeterla e cosa non dimostra.",
    standfirst="Full Page PDF Snap 2.72.0 era stata compilata con Alt+Maiusc+N per «salva e apri la pagina successiva». L’estensione si caricava e nulla falliva, ma il browser non aveva assegnato il tasto. Questa nota misura tutte le 26 lettere invece delle sei controllate a mano.",
    meta="Misurato il 1° dicembre 2026 · Chromium 145.0.7632.6 su Linux · dati grezzi con CC BY 4.0",
    figures=[("17 su 26", "lettere assegnate"), ("9", "non assegnate: A B C N P T W X Z"), ("3 su 3", "esecuzioni con risultato identico"), ("1", "build di browser misurata")],
    kopf=("Risultato", "Lettere", "Numero"),
    zeilen=("Assegnate", "Non assegnate"),
    body="""
<h2>Perché è stato misurato</h2>
<p>Un’estensione propone una scorciatoia nel manifesto (<code>commands</code>, <code>suggested_key</code>). Il browser può assegnarla o lasciare il comando senza tasto — e niente sullo schermo dice cosa sia successo. La 2.72.0 proponeva Alt+Maiusc+N; il comando è comparso senza scorciatoia. Ce ne si è accorti prima del caricamento della versione, e la 2.73.0 usa Alt+Maiusc+J. Il registro delle modifiche della 2.73.0 annota un controllo di sei lettere (N, J, K, U, P, L) ma nessun dato grezzo. Questa nota lo ripete per tutte le 26 e conserva i dati grezzi.</p>

<h2>Risultato</h2>
{TABELLE}
<p>In tutte e tre le esecuzioni, ognuna con un profilo del browser nuovo, è uscita la stessa suddivisione. Per sei lettere coincide con la voce del 27 novembre: N e P non assegnate, J, K, U e L assegnate.</p>

<h2>Cosa significa per questa estensione</h2>
<p>Full Page PDF Snap propone Alt+Maiusc+Y (cattura), Alt+Maiusc+J (salva e apri la pagina successiva) e Alt+Maiusc+M (serie). In questa misura Y, J e M sono assegnate. N, il tasto della 2.72.0 ritirata, no.</p>

<h2>Metodo</h2>
<p>Un’estensione usa e getta (Manifest V3) per lettera, ciascuna con un solo comando che propone Alt+Maiusc+&lt;lettera&gt;. Sette estensioni per avvio del browser, quindi quattro avvii per 26 lettere, caricate non pacchettizzate, in un profilo persistente, su uno schermo virtuale. Per ogni estensione è stata aperta una pagina dell’estensione ed è stato letto <code>chrome.commands.getAll()</code>: uno <code>shortcut</code> vuoto significa che il tasto non è stato assegnato. Nessun tasto è stato premuto. L’intera scansione è stata eseguita tre volte.</p>

<h2>Ripeterla da sé</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>Caricarla non pacchettizzata, aprire una pagina qualsiasi dell’estensione (per esempio un file HTML al suo interno) ed eseguirvi <code>chrome.commands.getAll(console.log)</code>. Uno <code>shortcut</code> non vuoto significa assegnata.</p>

<h2>Cosa questo non dimostra</h2>
<ul>
<li>Una build di Chromium (145.0.7632.6, build di Playwright) su Linux in WSL2. Google Chrome, Microsoft Edge, Windows e macOS non sono stati misurati; il risultato può differire.</li>
<li>Altre estensioni installate che rivendicano gli stessi tasti possono cambiare il risultato; qui ogni tasto era proposto da una sola estensione.</li>
<li><code>getAll()</code> riporta l’assegnazione, non che una pressione raggiunga l’estensione.</li>
<li>Perché un tasto non venga assegnato non è stato indagato.</li>
<li>Gli utenti possono cambiare le scorciatoie nel browser in qualsiasi momento.</li>
</ul>
""",
    footer="Dati grezzi: /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). Lo script usato non è pubblicato. Le affermazioni descrivono una misura alla data indicata; le versioni dei browser cambiano. Non si afferma nulla su altre estensioni né sulle intenzioni di un produttore di browser. Le traduzioni diverse da inglese e tedesco sono state fatte con assistenza automatica e non controllate da madrelingua. Le correzioni tramite il contatto della pagina About vengono recepite e annotate qui.",
)

# ================================================================== pt-BR / ru  (how-to + measurement)
HOWTO["pt-BR"] = dict(
    title="Salvar uma lista de resultados página por página com um atalho de teclado (a partir da versão 2.73.0)",
    short="Salvar uma lista de resultados página por página com um atalho",
    desc="Alt+Shift+J salva uma página e abre a próxima; Alt+Shift+M salva uma série de até 20 páginas seguidas. Passos, condições de parada, diferenças entre Firefox e Chrome e o que foi testado. Disponível a partir da 2.73.0, na loja do Firefox desde 1º de dezembro de 2026.",
    standfirst="Para listas de resultados, tópicos de fórum e capítulos de muitas páginas: dois atalhos salvam uma página e passam à seguinte, sem clicar em «próxima» e salvar à mão a cada vez. Só são descritos passos que o registro de mudanças e o código da 2.73.0 sustentam.",
    meta="Escrito em 1º de dezembro de 2026 a partir do registro de mudanças e do código da 2.73.0 · testado em quatro páginas de teste locais encadeadas no Firefox",
    figures=[("2", "atalhos: próxima página, série"), ("5 · 20", "páginas por série: padrão · máximo"), ("3 de 3", "páginas salvas no teste de série (Firefox, páginas de teste locais)"), ("2.73.0", "na loja do Firefox desde 1º de dezembro de 2026")],
    body="""
<div class="box"><h3>Situação: na loja do Firefox desde 1º de dezembro de 2026</h3><p>Estes atalhos existem a partir da versão 2.73.0, compilada e aceita em 27 de novembro de 2026 e na loja do Firefox desde 1º de dezembro de 2026 (19:17, horário local). O arquivo da loja corresponde ao pacote aceito, exceto os arquivos de assinatura e a formatação do manifesto (conferido em 1º de dezembro de 2026). As versões anteriores, inclusive a 2.70.0, não os têm. A Chrome Web Store serve por enquanto a 2.70.0, então os atalhos ainda não estão no Chrome.</p></div>

<h2>O que os atalhos fazem</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Atalho</th><th scope="col">O que acontece</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Shift+Y</td><td>Salva a página inteira como PDF, como antes.</td></tr>
<tr><td class="num">Alt+Shift+J</td><td>Salva esta página como PDF e abre a próxima na mesma aba. Pressione de novo lá para continuar.</td></tr>
<tr><td class="num">Alt+Shift+M</td><td>Salva até N páginas seguidas, seguindo o sinal «próxima» da própria página. A pasta ou o PDF só se abrem depois da última página; no fim, um aviso informa quantas páginas foram salvas e, se parou antes, o motivo.</td></tr>
</tbody></table></div>

<h2>Passos</h2>
<ol>
<li>Abra a primeira página da lista de resultados, do tópico de fórum ou do capítulo.</li>
<li>Pressione <code>Alt+Shift+M</code> para uma série, ou <code>Alt+Shift+J</code> para ir de página em página (pressione em cada página).</li>
<li>Numa série, espere o aviso. Ele diz «N página(s) salva(s).» e, se a série terminou antes de N, o motivo.</li>
<li>Para mudar N, abra as opções da extensão e ajuste «Páginas por série (atalho de teclado)»: de 1 a 20, padrão 5. No mesmo lugar aparecem os atalhos que o navegador realmente atribuiu aos dois comandos.</li>
</ol>

<h2>Como a próxima página é encontrada</h2>
<p>A extensão usa o mesmo mapa de navegação que os agentes recebem: um link <code>rel="next"</code>, barras de páginas numeradas e barras de intervalos como «1–50 | 51–100». Nada é adivinhado. Se uma página não oferece nenhum desses sinais, o aviso diz «Nenhuma próxima página encontrada.»</p>

<h2>Quando para</h2>
<ul>
<li>nenhuma próxima página é encontrada;</li>
<li>o próximo endereço já foi salvo nesta execução (um laço);</li>
<li>a página é de login ou de pagamento — aviso: «Interrompido antes de uma página de login ou de pagamento.»;</li>
<li>uma captura falha;</li>
<li>N páginas foram salvas.</li>
</ul>
<p>Uma tecla pressionada enquanto a página anterior ainda está sendo salva mostra «Já existe uma captura em andamento».</p>

<h2>Firefox e Chrome</h2>
<p>Seguir as páginas sem nova tecla exige acesso a todos os sites. O Firefox o pede na instalação (desde a 2.52.0) e ele pode ser desligado nas configurações de extensões do Firefox; o Chrome não o tem. Sem ele, uma série salva uma página, não abre nenhuma outra e diz: «Para mais páginas, pressione o atalho novamente na próxima página (este navegador não libera as páginas seguintes para a extensão).» <code>Alt+Shift+J</code> funciona página a página também no Chrome, quando a Chrome Web Store entregar a 2.73.0.</p>

<h2>O que foi testado e o que não foi</h2>
<ul>
<li><strong>Testado:</strong> um Firefox real sem janela, o pacote compilado instalado temporariamente, quatro páginas de teste locais encadeadas. Os comandos foram acionados pelos seus elementos de tecla na janela do navegador, o caminho que uma tecla percorre, não por uma tecla física. «Próxima página» na página 1: um PDF e a página 2 aberta. Série de 3: três PDFs, parada na página 4. «Próxima página» na última página: salva, sem navegação. Aceitação completa da 2.73.0 em 27 de novembro de 2026: todas as baterias passaram.</li>
<li><strong>Não testado:</strong> uma série no Chrome, páginas públicas reais com os atalhos, Firefox para Android.</li>
</ul>

<h2>Limites</h2>
<ul>
<li>Depende de a página indicar a sua próxima página; uma lista de resultados sem esse sinal termina após uma página.</li>
<li>Depois de cada página, a extensão espera o carregamento e mais 0,8 segundo. O atalho não tem pausa mínima por site; em séries longas, respeite os termos do site visitado.</li>
<li>Cada captura é montada no seu dispositivo e a página não é enviada. Cada captura também busca uma âncora de tempo pública na rede drand, que vê o seu endereço IP e a hora.</li>
<li>Capture apenas o que você pode acessar legitimamente.</li>
<li>A 2.72.0 havia proposto <code>Alt+Shift+N</code>; o Chromium não o atribui, por isso a 2.73.0 usa <code>Alt+Shift+J</code> — veja <a href="../../measurements/chromium-alt-shift-shortcuts/">a medição</a>.</li>
</ul>
""",
    footer="Base: as entradas 2.72.0 e 2.73.0 do registro de mudanças, o código da 2.73.0 (background.js, options.html, arquivos de idioma) e o relatório de aceitação de 27 de novembro de 2026. «Novo» significa novo em relação às versões anteriores da própria extensão; nada se afirma sobre outros produtos. Traduções além de inglês e alemão foram feitas com auxílio automático e não revisadas por falantes nativos. Correções enviadas pelo contato da página About são acolhidas e registradas aqui.",
)

HOWTO["ru"] = dict(
    title="Сохранять список результатов постранично с помощью сочетания клавиш (начиная с версии 2.73.0)",
    short="Сохранять список результатов постранично сочетанием клавиш",
    desc="Alt+Shift+J сохраняет страницу и открывает следующую, Alt+Shift+M сохраняет серию до 20 страниц подряд. Шаги, условия остановки, различия Firefox и Chrome и что было проверено. Доступно с 2.73.0, в магазине Firefox с 1 декабря 2026.",
    standfirst="Для списков результатов, веток форума и глав на много страниц: два сочетания клавиш сохраняют страницу и переходят к следующей, без ручного нажатия «далее» и повторного сохранения. Описаны только шаги, которые подтверждают журнал изменений и код версии 2.73.0.",
    meta="Написано 1 декабря 2026 по журналу изменений и коду 2.73.0 · проверено на четырёх связанных локальных тестовых страницах в Firefox",
    figures=[("2", "сочетания: следующая страница, серия"), ("5 · 20", "страниц в серии: по умолчанию · максимум"), ("3 из 3", "страниц сохранено в тесте серии (Firefox, локальные тестовые страницы)"), ("2.73.0", "в магазине Firefox с 1 декабря 2026")],
    body="""
<div class="box"><h3>Статус: в магазине Firefox с 1 декабря 2026</h3><p>Эти сочетания есть с версии 2.73.0, собранной и принятой 27 ноября 2026 года и находящейся в магазине Firefox с 1 декабря 2026 (19:17 по местному времени). Файл из магазина совпадает с принятым пакетом, кроме файлов подписи и форматирования манифеста (проверено 1 декабря 2026). В более ранних версиях, включая 2.70.0, их нет. Chrome Web Store пока отдаёт 2.70.0, поэтому в Chrome этих сочетаний ещё нет.</p></div>

<h2>Что делают сочетания</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">Сочетание</th><th scope="col">Что происходит</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Shift+Y</td><td>Сохраняет всю страницу как PDF, как и раньше.</td></tr>
<tr><td class="num">Alt+Shift+J</td><td>Сохраняет эту страницу как PDF, затем открывает следующую в той же вкладке. Нажмите снова там, чтобы продолжить.</td></tr>
<tr><td class="num">Alt+Shift+M</td><td>Сохраняет до N страниц подряд, следуя собственному признаку «далее» страницы. Папка или PDF открываются только после последней страницы; в конце сообщение называет число сохранённых страниц и, если остановка была раньше, причину.</td></tr>
</tbody></table></div>

<h2>Шаги</h2>
<ol>
<li>Откройте первую страницу списка результатов, ветки форума или главы.</li>
<li>Нажмите <code>Alt+Shift+M</code> для серии или <code>Alt+Shift+J</code>, чтобы идти страница за страницей (нажимать на каждой странице).</li>
<li>Для серии дождитесь сообщения. Оно гласит «Сохранено страниц: N.» и, если серия закончилась раньше N, указывает причину.</li>
<li>Чтобы изменить N, откройте настройки расширения и задайте «Страниц в серии (сочетание клавиш)»: от 1 до 20, по умолчанию 5. Там же показаны сочетания, которые браузер действительно назначил двум командам.</li>
</ol>

<h2>Как находится следующая страница</h2>
<p>Расширение использует ту же карту навигации, которую получают агенты: ссылку <code>rel="next"</code>, нумерованные панели страниц и панели диапазонов вроде «1–50 | 51–100». Ничего не угадывается. Если на странице нет такого признака, сообщение гласит «Следующая страница не найдена.»</p>

<h2>Когда оно останавливается</h2>
<ul>
<li>следующая страница не найдена;</li>
<li>следующий адрес уже сохранялся в этом проходе (цикл);</li>
<li>страница — вход или оплата; сообщение: «Остановлено перед страницей входа или оплаты.»;</li>
<li>захват не удался;</li>
<li>сохранено N страниц.</li>
</ul>
<p>Нажатие клавиш, пока предыдущая страница ещё сохраняется, показывает «Съёмка уже выполняется».</p>

<h2>Firefox и Chrome</h2>
<p>Чтобы переходить по страницам без нового нажатия, нужен доступ ко всем сайтам. Firefox запрашивает его при установке (с версии 2.52.0), его можно отключить в настройках расширений Firefox; у Chrome его нет. Без него серия сохраняет одну страницу, не открывает следующих и сообщает: «Для следующих страниц нажмите сочетание клавиш ещё раз на следующей странице (этот браузер не открывает расширению следующие страницы).» <code>Alt+Shift+J</code> работает постранично и в Chrome, как только Chrome Web Store выпустит 2.73.0.</p>

<h2>Что проверено и что нет</h2>
<ul>
<li><strong>Проверено:</strong> настоящий Firefox без окна, собранный пакет установлен временно, четыре связанные локальные тестовые страницы. Команды запускались через их элементы клавиш в окне браузера — путём, которым идёт нажатие, а не физическим нажатием. «Следующая страница» на странице 1: один PDF и открыта страница 2. Серия из 3: три PDF, остановка на странице 4. «Следующая страница» на последней странице: сохранена, перехода нет. Полная приёмка 2.73.0 27 ноября 2026: все наборы пройдены.</li>
<li><strong>Не проверено:</strong> серия в Chrome, настоящие публичные страницы с этими сочетаниями, Firefox для Android.</li>
</ul>

<h2>Ограничения</h2>
<ul>
<li>Всё зависит от того, указывает ли страница свою следующую страницу; список результатов без такого признака заканчивается после одной страницы.</li>
<li>После каждой страницы расширение ждёт загрузки и ещё 0,8 секунды. Минимальной паузы на сайт у сочетания нет; при длинных сериях учитывайте условия посещаемого сайта.</li>
<li>Каждый захват создаётся на вашем устройстве, страница не выгружается. Каждый захват также получает публичный якорь времени от сети drand, которая видит ваш IP-адрес и время.</li>
<li>Сохраняйте только то, к чему у вас есть законный доступ.</li>
<li>В 2.72.0 предлагалось <code>Alt+Shift+N</code>; Chromium его не назначает, поэтому в 2.73.0 используется <code>Alt+Shift+J</code> — см. <a href="../../measurements/chromium-alt-shift-shortcuts/">измерение</a>.</li>
</ul>
""",
    footer="Основа: записи 2.72.0 и 2.73.0 журнала изменений, код 2.73.0 (background.js, options.html, языковые файлы) и отчёт о приёмке от 27 ноября 2026 года. «Новое» означает новое по сравнению с прежними версиями самого расширения; о других продуктах ничего не утверждается. Переводы, кроме английского и немецкого, выполнены с машинной помощью и не проверены носителями языка. Исправления через контакт на странице About принимаются и отмечаются здесь.",
)

MESS["pt-BR"] = dict(
    title="Quais atalhos Alt+Shift+letra o Chromium atribui a uma extensão: 17 de 26 em uma medição",
    short="Quais atalhos Alt+Shift o Chromium atribui a uma extensão",
    desc="De Alt+Shift+A a Alt+Shift+Z, sugeridos por 26 extensões de teste numa compilação do Chromium: 17 atribuídos, 9 não (A B C N P T W X Z), idêntico em três execuções. Método, dados brutos, como repetir e o que não mostra.",
    standfirst="O Full Page PDF Snap 2.72.0 foi compilado com Alt+Shift+N para «salvar e abrir a próxima página». A extensão carregava e nada falhava, mas o navegador não tinha atribuído a tecla. Esta nota mede as 26 letras, em vez das seis conferidas à mão.",
    meta="Medido em 1º de dezembro de 2026 · Chromium 145.0.7632.6 no Linux · dados brutos sob CC BY 4.0",
    figures=[("17 de 26", "letras atribuídas"), ("9", "não atribuídas: A B C N P T W X Z"), ("3 de 3", "execuções com resultado idêntico"), ("1", "compilação de navegador medida")],
    kopf=("Resultado", "Letras", "Quantidade"),
    zeilen=("Atribuídas", "Não atribuídas"),
    body="""
<h2>Por que se mediu</h2>
<p>Uma extensão sugere um atalho no manifesto (<code>commands</code>, <code>suggested_key</code>). O navegador pode atribuí-lo ou deixar o comando sem tecla — e nada na tela diz o que aconteceu. A 2.72.0 sugeriu Alt+Shift+N; o comando apareceu sem atalho. Foi percebido antes do envio da versão, e a 2.73.0 usa Alt+Shift+J. O registro de mudanças da 2.73.0 anota uma checagem de seis letras (N, J, K, U, P, L), mas nenhum dado bruto. Esta nota a repete para as 26 e guarda os dados brutos.</p>

<h2>Resultado</h2>
{TABELLE}
<p>Nas três execuções, cada uma com um perfil de navegador novo, saiu a mesma divisão. Para seis letras ela coincide com a anotação de 27 de novembro: N e P não atribuídas; J, K, U e L atribuídas.</p>

<h2>O que isso significa para esta extensão</h2>
<p>O Full Page PDF Snap sugere Alt+Shift+Y (captura), Alt+Shift+J (salvar e abrir a próxima página) e Alt+Shift+M (série). Nesta medição, Y, J e M estão atribuídas. N, a tecla da 2.72.0 retirada, não está.</p>

<h2>Método</h2>
<p>Uma extensão descartável (Manifest V3) por letra, cada uma com um único comando que sugere Alt+Shift+&lt;letra&gt;. Sete extensões por inicialização do navegador, portanto quatro inicializações para 26 letras, carregadas sem empacotar, num perfil persistente, numa tela virtual. Para cada extensão abriu-se uma página da extensão e leu-se <code>chrome.commands.getAll()</code>: um <code>shortcut</code> vazio significa que a tecla não foi atribuída. Nenhuma tecla foi pressionada. A varredura completa rodou três vezes.</p>

<h2>Repita você mesmo</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>Carregue-a sem empacotar, abra qualquer página da extensão (por exemplo um arquivo HTML dentro dela) e execute ali <code>chrome.commands.getAll(console.log)</code>. Um <code>shortcut</code> não vazio significa atribuída.</p>

<h2>O que isto não mostra</h2>
<ul>
<li>Uma compilação do Chromium (145.0.7632.6, compilação do Playwright) no Linux sob WSL2. Google Chrome, Microsoft Edge, Windows e macOS não foram medidos; o resultado pode diferir.</li>
<li>Outras extensões instaladas que reivindiquem as mesmas teclas podem mudar o resultado; aqui cada tecla era sugerida por uma só extensão.</li>
<li><code>getAll()</code> informa a atribuição, não que uma tecla pressionada chegue à extensão.</li>
<li>Por que uma tecla não é atribuída não foi investigado.</li>
<li>Os usuários podem mudar os atalhos no navegador a qualquer momento.</li>
</ul>
""",
    footer="Dados brutos: /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). O script usado não é publicado. As afirmações descrevem uma medição na data indicada; as versões dos navegadores mudam. Nada se afirma sobre outras extensões nem sobre as intenções de qualquer fabricante de navegador. Traduções além de inglês e alemão foram feitas com auxílio automático e não revisadas por falantes nativos. Correções enviadas pelo contato da página About são acolhidas e registradas aqui.",
)

MESS["ru"] = dict(
    title="Какие сочетания Alt+Shift+буква Chromium назначает расширению: 17 из 26 в одном измерении",
    short="Какие сочетания Alt+Shift Chromium назначает расширению",
    desc="От Alt+Shift+A до Alt+Shift+Z, предложенные 26 тестовыми расширениями в одной сборке Chromium: 17 назначены, 9 нет (A B C N P T W X Z), результат одинаков в трёх прогонах. Метод, исходные данные, как повторить и чего это не показывает.",
    standfirst="Full Page PDF Snap 2.72.0 была собрана с Alt+Shift+N для «сохранить и открыть следующую страницу». Расширение загружалось, ничего не падало, но браузер не назначил клавишу. Эта заметка измеряет все 26 букв вместо шести, проверенных вручную.",
    meta="Измерено 1 декабря 2026 · Chromium 145.0.7632.6 под Linux · исходные данные под CC BY 4.0",
    figures=[("17 из 26", "букв назначено"), ("9", "не назначено: A B C N P T W X Z"), ("3 из 3", "прогонов с одинаковым результатом"), ("1", "измеренная сборка браузера")],
    kopf=("Результат", "Буквы", "Число"),
    zeilen=("Назначены", "Не назначены"),
    body="""
<h2>Зачем это измерялось</h2>
<p>Расширение предлагает сочетание в манифесте (<code>commands</code>, <code>suggested_key</code>). Браузер может назначить его или оставить команду без клавиши — и на экране ничего не говорит о том, что произошло. 2.72.0 предложила Alt+Shift+N; команда появилась без сочетания. Это заметили до загрузки версии, и в 2.73.0 используется Alt+Shift+J. В журнале изменений 2.73.0 записана проверка шести букв (N, J, K, U, P, L), но нет исходных данных. Эта заметка повторяет её для всех 26 и сохраняет исходные данные.</p>

<h2>Результат</h2>
{TABELLE}
<p>Во всех трёх прогонах, каждый с новым профилем браузера, получилось одно и то же разделение. Для шести букв оно совпадает с записью от 27 ноября: N и P не назначены, J, K, U и L назначены.</p>

<h2>Что это значит для этого расширения</h2>
<p>Full Page PDF Snap предлагает Alt+Shift+Y (захват), Alt+Shift+J (сохранить и открыть следующую страницу) и Alt+Shift+M (серия). В этом измерении Y, J и M назначены. N — клавиша отозванной 2.72.0 — нет.</p>

<h2>Метод</h2>
<p>Одноразовое расширение (Manifest V3) на каждую букву, у каждого одна команда, предлагающая Alt+Shift+&lt;буква&gt;. По семь расширений на запуск браузера, то есть четыре запуска на 26 букв, загружены распакованными, в постоянном профиле, на виртуальном экране. Для каждого расширения открывалась страница расширения и читался <code>chrome.commands.getAll()</code>: пустое <code>shortcut</code> означает, что клавиша не назначена. Ни одна клавиша не нажималась. Весь обход выполнен три раза.</p>

<h2>Повторите сами</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>Загрузите распакованным, откройте любую страницу расширения (например, HTML-файл внутри него) и выполните там <code>chrome.commands.getAll(console.log)</code>. Непустое <code>shortcut</code> означает «назначено».</p>

<h2>Чего это не показывает</h2>
<ul>
<li>Одну сборку Chromium (145.0.7632.6, сборка Playwright) под Linux в WSL2. Google Chrome, Microsoft Edge, Windows и macOS не измерялись; там результат может отличаться.</li>
<li>Другие установленные расширения, претендующие на те же клавиши, могут изменить исход; здесь каждую клавишу предлагало только одно расширение.</li>
<li><code>getAll()</code> сообщает о назначении, а не о том, что нажатие доходит до расширения.</li>
<li>Почему клавиша не назначена, не изучалось.</li>
<li>Пользователи могут в любой момент изменить сочетания в браузере.</li>
</ul>
""",
    footer="Исходные данные: /data/2026-12-01-chromium-alt-shift-shortcuts.json (CC BY 4.0). Использованный скрипт не опубликован. Утверждения описывают одно измерение в указанный день; версии браузеров меняются. О других расширениях и о намерениях каких-либо производителей браузеров ничего не утверждается. Переводы, кроме английского и немецкого, выполнены с машинной помощью и не проверены носителями языка. Исправления через контакт на странице About принимаются и отмечаются здесь.",
)

# ================================================================== ja / zh-CN  (how-to + measurement)
HOWTO["ja"] = dict(
    title="キーボードショートカットで検索結果一覧を1ページずつ保存する(バージョン 2.73.0 以降)",
    short="検索結果一覧をショートカットで1ページずつ保存する",
    desc="Alt+Shift+J はページを保存して次のページを開き、Alt+Shift+M は最大20ページを続けて保存します。手順、停止条件、Firefox と Chrome の違い、何をテストしたか。2.73.0 から利用でき、2026年12月1日から Firefox ストアにあります。",
    standfirst="多くのページにわたる検索結果、フォーラムのスレッド、章のために:2つのショートカットで、「次へ」を押して手で保存し直すことなく、ページを保存して次へ進めます。ここには、2.73.0 の変更履歴とコードが裏づける手順だけを記します。",
    meta="2026年12月1日、2.73.0 の変更履歴とコードをもとに作成 · Firefox で連結した4つのローカルテストページでテスト",
    figures=[("2", "ショートカット:次のページ、シリーズ"), ("5 · 20", "シリーズのページ数:既定 · 最大"), ("3 / 3", "シリーズテストで保存されたページ(Firefox、ローカルテストページ)"), ("2.73.0", "2026年12月1日から Firefox ストアに")],
    body="""
<div class="box"><h3>状況:2026年12月1日から Firefox ストアにあります</h3><p>これらのショートカットは、2026年11月27日にビルド・受け入れ済みで、2026年12月1日(現地時間 19:17)から Firefox ストアにあるバージョン 2.73.0 からあります。ストアのファイルは、署名ファイルとマニフェストの整形を除いて、受け入れ済みパッケージと一致しました(2026年12月1日に確認)。2.70.0 を含む以前の版にはありません。Chrome ウェブストアは今のところ 2.70.0 を配布しているため、Chrome ではまだ使えません。</p></div>

<h2>ショートカットの働き</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">ショートカット</th><th scope="col">起きること</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Shift+Y</td><td>これまでどおり、ページ全体を PDF として保存します。</td></tr>
<tr><td class="num">Alt+Shift+J</td><td>このページを PDF として保存し、同じタブで次のページを開きます。続けるには、そこでもう一度押します。</td></tr>
<tr><td class="num">Alt+Shift+M</td><td>ページ自身の「次へ」の目印をたどって、最大 N ページを続けて保存します。フォルダーや PDF は最後のページのあとにだけ開きます。最後に、保存したページ数と、途中で止まった場合はその理由を通知します。</td></tr>
</tbody></table></div>

<h2>手順</h2>
<ol>
<li>検索結果一覧、フォーラムのスレッド、または章の最初のページを開きます。</li>
<li>シリーズなら <code>Alt+Shift+M</code>、1ページずつなら <code>Alt+Shift+J</code> を押します(各ページで押します)。</li>
<li>シリーズでは通知を待ちます。「N ページを保存しました。」と表示され、N より前に終わった場合は理由も表示されます。</li>
<li>N を変えるには、拡張機能のオプションで「シリーズごとのページ数(キーボードショートカット)」を設定します。1〜20、既定は5です。同じ場所に、ブラウザーが2つのコマンドに実際に割り当てたショートカットも表示されます。</li>
</ol>

<h2>次のページの見つけ方</h2>
<p>拡張機能は、エージェントが受け取るのと同じナビゲーションマップを使います。<code>rel="next"</code> のリンク、番号付きのページバー、「1–50 | 51–100」のような範囲バーです。推測はしません。そうした目印がなければ、「次のページが見つかりませんでした。」と通知します。</p>

<h2>止まる場合</h2>
<ul>
<li>次のページが見つからない;</li>
<li>次のアドレスがこの実行ですでに保存済み(ループ);</li>
<li>ログインまたは支払いのページ — 通知:「ログインまたは支払いページの手前で停止しました。」;</li>
<li>取得が失敗した;</li>
<li>N ページを保存した。</li>
</ul>
<p>前のページを保存している最中にキーを押すと、「取得はすでに実行中です」と表示されます。</p>

<h2>Firefox と Chrome</h2>
<p>新たにキーを押さずに続きのページへ進むには、すべてのウェブサイトへのアクセスが必要です。Firefox はインストール時にこれを求め(2.52.0 以降)、Firefox の拡張機能設定でオフにできます。Chrome にはありません。これがない場合、シリーズは1ページを保存し、それ以上は開かず、「続きのページは、次のページでもう一度ショートカットを押してください(このブラウザーは続きのページを拡張機能に開放していません)。」と表示します。<code>Alt+Shift+J</code> は、Chrome ウェブストアが 2.73.0 を配布すれば Chrome でも1ページずつ動作します。</p>

<h2>何をテストし、何をテストしていないか</h2>
<ul>
<li><strong>テスト済み:</strong>ウィンドウなしの実際の Firefox、ビルド済みパッケージを一時的にインストール、連結した4つのローカルテストページ。コマンドは、物理的なキー入力ではなく、キー入力が通る経路であるブラウザーウィンドウ内のキー要素を通じて起動しました。1ページ目で「次のページ」:PDF が1つ、2ページ目が開く。3ページのシリーズ:PDF が3つ、4ページ目で停止。最後のページで「次のページ」:保存され、移動なし。2026年11月27日の 2.73.0 の完全な受け入れ:すべてのテスト群が合格。</li>
<li><strong>未テスト:</strong>Chrome でのシリーズ、実際の公開ページでのショートカット、Android 版 Firefox。</li>
</ul>

<h2>限界</h2>
<ul>
<li>ページが自分の次のページを示していることが前提です。そうした目印のない一覧は1ページで終わります。</li>
<li>各ページのあと、拡張機能は読み込みの完了と、さらに0.8秒を待ちます。ショートカットにはウェブサイトごとの最小間隔がありません。長いシリーズでは、訪問先サイトの利用条件に注意してください。</li>
<li>各取得はお使いの端末上で作られ、ページはアップロードされません。ただし各取得は、公開の時刻アンカーを drand ネットワークから取得し、そのネットワークには IP アドレスと時刻が見えます。</li>
<li>正当にアクセスできるものだけを取得してください。</li>
<li>2.72.0 は <code>Alt+Shift+N</code> を提案していましたが、Chromium はこれを割り当てないため、2.73.0 は <code>Alt+Shift+J</code> を使います — <a href="../../measurements/chromium-alt-shift-shortcuts/">測定</a>を参照。</li>
</ul>
""",
    footer="根拠は、変更履歴の 2.72.0 と 2.73.0 の項目、2.73.0 のコード(background.js、options.html、言語ファイル)、2026年11月27日の受け入れ報告です。「新しい」とは拡張機能自身の過去の版と比べて新しいという意味で、他の製品については何も述べません。英語とドイツ語以外の翻訳は機械の支援によるもので、ネイティブスピーカーの確認は受けていません。About ページの連絡先から寄せられた訂正は反映し、ここに記録します。",
)

HOWTO["zh-CN"] = dict(
    title="用键盘快捷键逐页保存搜索结果列表(自版本 2.73.0 起)",
    short="用快捷键逐页保存搜索结果列表",
    desc="Alt+Shift+J 保存当前页并打开下一页,Alt+Shift+M 连续保存最多 20 页。步骤、停止条件、Firefox 与 Chrome 的差异以及测试了什么。自 2.73.0 起可用,自 2026 年 12 月 1 日起已在 Firefox 商店。",
    standfirst="适用于跨多页的搜索结果、论坛主题和章节:两个快捷键保存一页并进入下一页,无需再手动点“下一页”后重新保存。这里只描述更新日志和 2.73.0 代码能够支撑的步骤。",
    meta="2026 年 12 月 1 日根据更新日志和 2.73.0 代码撰写 · 在 Firefox 中用四个相连的本地测试页测试",
    figures=[("2", "快捷键:下一页、系列"), ("5 · 20", "每个系列的页数:默认 · 最大"), ("3/3", "系列测试中保存的页数(Firefox,本地测试页)"), ("2.73.0", "自 2026 年 12 月 1 日起在 Firefox 商店")],
    body="""
<div class="box"><h3>状态:自 2026 年 12 月 1 日起已在 Firefox 商店</h3><p>这些快捷键自版本 2.73.0 起提供,该版本于 2026 年 11 月 27 日构建并验收,自 2026 年 12 月 1 日(当地时间 19:17)起在 Firefox 商店中。商店文件与已验收的包一致,仅签名文件和 manifest 的格式不同(2026 年 12 月 1 日核对)。包括 2.70.0 在内的早期版本没有这些快捷键。Chrome 应用商店目前提供的是 2.70.0,因此 Chrome 中暂时还没有这些快捷键。</p></div>

<h2>快捷键的作用</h2>
<div class="tblwrap"><table>
<thead><tr><th scope="col">快捷键</th><th scope="col">效果</th></tr></thead>
<tbody>
<tr><td class="num">Alt+Shift+Y</td><td>像以前一样,把整页保存为 PDF。</td></tr>
<tr><td class="num">Alt+Shift+J</td><td>把当前页保存为 PDF,然后在同一标签页中打开下一页。要继续,在那里再按一次。</td></tr>
<tr><td class="num">Alt+Shift+M</td><td>沿着页面自带的“下一页”标记,连续保存最多 N 页。文件夹或 PDF 只在最后一页之后才打开;结束时提示会给出已保存的页数,以及提前停止时的原因。</td></tr>
</tbody></table></div>

<h2>步骤</h2>
<ol>
<li>打开搜索结果列表、论坛主题或章节的第一页。</li>
<li>要保存系列,按 <code>Alt+Shift+M</code>;要逐页前进,按 <code>Alt+Shift+J</code>(每页都按一次)。</li>
<li>保存系列时,等待提示。提示为“已保存 N 个页面。”;如果系列在 N 之前结束,还会给出原因。</li>
<li>要修改 N,打开扩展的选项,设置“每个系列的页数(键盘快捷键)”:1 到 20,默认 5。同一处还会显示浏览器实际分配给这两个命令的快捷键。</li>
</ol>

<h2>如何找到下一页</h2>
<p>扩展使用与智能体相同的导航图:<code>rel="next"</code> 链接、带编号的页码栏,以及类似“1–50 | 51–100”的区间栏。不会猜测。如果页面没有这类标记,提示会说“未找到下一页。”</p>

<h2>何时停止</h2>
<ul>
<li>找不到下一页;</li>
<li>下一个地址在本次运行中已保存过(循环);</li>
<li>页面是登录或付款页面——提示:“已在登录或付款页面之前停止。”;</li>
<li>某次截取失败;</li>
<li>已保存 N 页。</li>
</ul>
<p>在上一页仍在保存时再按键,会显示“已有捕获正在进行”。</p>

<h2>Firefox 与 Chrome</h2>
<p>不重新按键就跟随后续页面,需要访问所有网站的权限。Firefox 在安装时请求该权限(自 2.52.0 起),可在 Firefox 的扩展设置中关闭;Chrome 没有该权限。没有它时,系列只保存一页、不再打开其他页,并提示:“如需更多页面,请在下一页再次按快捷键(此浏览器不向扩展开放后续页面)。”<code>Alt+Shift+J</code> 在 Chrome 应用商店提供 2.73.0 之后,在 Chrome 中同样可逐页使用。</p>

<h2>测试了什么,没测试什么</h2>
<ul>
<li><strong>已测试:</strong>无窗口的真实 Firefox,临时安装构建好的包,四个相连的本地测试页。命令是通过浏览器窗口中的按键元素触发的——这是按键所走的路径,而不是物理按键。第 1 页上的“下一页”:一个 PDF,第 2 页被打开。3 页的系列:三个 PDF,在第 4 页停止。最后一页上的“下一页”:已保存,不跳转。2026 年 11 月 27 日对 2.73.0 的完整验收:所有套件通过。</li>
<li><strong>未测试:</strong>Chrome 中的系列、在真实公开页面上使用这些快捷键、Android 版 Firefox。</li>
</ul>

<h2>局限</h2>
<ul>
<li>取决于页面是否标明了自己的下一页;没有这类标记的列表在一页之后结束。</li>
<li>每页之后,扩展等待页面加载完成,再多等 0.8 秒。快捷键没有按网站设置的最小间隔;系列较长时,请留意所访问网站的使用条款。</li>
<li>每次截取都在你的设备上生成,页面不会被上传。每次截取还会从 drand 网络获取公开的时间锚,该网络能看到你的 IP 地址和时间。</li>
<li>只截取你有权合法访问的内容。</li>
<li>2.72.0 曾建议使用 <code>Alt+Shift+N</code>;Chromium 不分配它,所以 2.73.0 使用 <code>Alt+Shift+J</code>——见<a href="../../measurements/chromium-alt-shift-shortcuts/">这项测量</a>。</li>
</ul>
""",
    footer="依据:更新日志中 2.72.0 和 2.73.0 的条目、2.73.0 的代码(background.js、options.html、语言文件)以及 2026 年 11 月 27 日的验收报告。“新”指相对于扩展自身早期版本而言;对其他产品不作任何陈述。英语和德语以外的译文借助机器翻译完成,未经母语者审校。通过 About 页面联系方式提出的更正会被采纳并在此注明。",
)

MESS["ja"] = dict(
    title="Chromium が拡張機能に割り当てる Alt+Shift+文字 のショートカット:ある測定で26中17",
    short="Chromium が拡張機能に割り当てる Alt+Shift ショートカット",
    desc="26個のテスト用拡張機能が1つの Chromium ビルドで Alt+Shift+A〜Alt+Shift+Z を提案:17が割り当てられ、9は割り当てられず(A B C N P T W X Z)、3回の実行で同一。方法、生データ、再現の仕方、この測定が示さないこと。",
    standfirst="Full Page PDF Snap 2.72.0 は、「保存して次のページを開く」に Alt+Shift+N を使ってビルドされました。拡張機能は読み込まれ、何も失敗しませんでしたが、ブラウザーはそのキーを割り当てていませんでした。このノートでは、手作業で確認した6文字の代わりに、26文字すべてを測定します。",
    meta="2026年12月1日に測定 · Linux 上の Chromium 145.0.7632.6 · 生データは CC BY 4.0",
    figures=[("26中17", "割り当てられた文字"), ("9", "割り当てられず:A B C N P T W X Z"), ("3 / 3", "結果が同一だった実行"), ("1", "測定したブラウザービルド")],
    kopf=("結果", "文字", "数"),
    zeilen=("割り当てられた", "割り当てられなかった"),
    body="""
<h2>なぜ測定したか</h2>
<p>拡張機能は、マニフェスト(<code>commands</code>、<code>suggested_key</code>)でショートカットを提案します。ブラウザーはそれを割り当てることも、キーなしのままにすることもでき、画面上は何も教えてくれません。2.72.0 は Alt+Shift+N を提案し、コマンドはショートカットなしで現れました。これはバージョンのアップロード前に気づかれ、2.73.0 は Alt+Shift+J を使います。2.73.0 の変更履歴には6文字(N、J、K、U、P、L)の確認が記録されていますが、生データはありません。このノートは26文字すべてについてそれを繰り返し、生データを残します。</p>

<h2>結果</h2>
{TABELLE}
<p>新しいブラウザープロファイルで行った3回の実行すべてで、同じ分かれ方になりました。6文字については11月27日の記録と一致します:N と P は割り当てられず、J、K、U、L は割り当てられました。</p>

<h2>この拡張機能にとっての意味</h2>
<p>Full Page PDF Snap は Alt+Shift+Y(取得)、Alt+Shift+J(保存して次のページを開く)、Alt+Shift+M(シリーズ)を提案します。この測定では Y、J、M は割り当てられました。取り下げた 2.72.0 のキー N は割り当てられていません。</p>

<h2>方法</h2>
<p>文字ごとに使い捨ての拡張機能(Manifest V3)を1つ作り、それぞれが Alt+Shift+&lt;文字&gt; を提案するコマンドを1つだけ持ちます。ブラウザーの起動1回につき7つの拡張機能、つまり26文字で4回の起動で、パッケージ化せずに、永続プロファイルで、仮想ディスプレイ上に読み込みました。各拡張機能について拡張機能のページを開き、<code>chrome.commands.getAll()</code> を読みました。<code>shortcut</code> が空なら、キーは割り当てられていません。キーは押していません。全体の走査を3回行いました。</p>

<h2>自分で再現する</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>パッケージ化せずに読み込み、拡張機能内の任意のページ(たとえばその中の HTML ファイル)を開いて、そこで <code>chrome.commands.getAll(console.log)</code> を実行します。<code>shortcut</code> が空でなければ割り当て済みです。</p>

<h2>この測定が示さないこと</h2>
<ul>
<li>WSL2 上の Linux にある Chromium の1つのビルド(145.0.7632.6、Playwright ビルド)だけです。Google Chrome、Microsoft Edge、Windows、macOS は測定しておらず、そこでは結果が異なる可能性があります。</li>
<li>同じキーを要求する他のインストール済み拡張機能があると結果が変わりえます。ここでは各キーを提案したのは1つの拡張機能だけでした。</li>
<li><code>getAll()</code> が報告するのは割り当てであり、キー入力が拡張機能に届くことではありません。</li>
<li>キーが割り当てられない理由は調べていません。</li>
<li>ユーザーはいつでもブラウザーでショートカットを変更できます。</li>
</ul>
""",
    footer="生データ:/data/2026-12-01-chromium-alt-shift-shortcuts.json(CC BY 4.0)。使用したスクリプトは公開していません。記述は上記の日付の1回の測定についてであり、ブラウザーのバージョンは変わります。他の拡張機能やブラウザー開発元の意図については何も述べません。英語とドイツ語以外の翻訳は機械の支援によるもので、ネイティブスピーカーの確認は受けていません。About ページの連絡先から寄せられた訂正は反映し、ここに記録します。",
)

MESS["zh-CN"] = dict(
    title="Chromium 会给扩展分配哪些 Alt+Shift+字母 快捷键:一次测量中 26 个里有 17 个",
    short="Chromium 会给扩展分配哪些 Alt+Shift 快捷键",
    desc="26 个测试扩展在同一个 Chromium 构建中建议 Alt+Shift+A 到 Alt+Shift+Z:17 个被分配,9 个没有(A B C N P T W X Z),三次运行结果相同。方法、原始数据、如何复现,以及它没有说明什么。",
    standfirst="Full Page PDF Snap 2.72.0 曾用 Alt+Shift+N 作为“保存并打开下一页”。扩展能正常加载,也没有任何失败,但浏览器并没有分配这个按键。本文测量全部 26 个字母,而不是手工检查过的 6 个。",
    meta="2026 年 12 月 1 日测量 · Linux 上的 Chromium 145.0.7632.6 · 原始数据采用 CC BY 4.0",
    figures=[("26 中 17", "个字母被分配"), ("9", "个未分配:A B C N P T W X Z"), ("3/3", "次运行结果相同"), ("1", "个被测量的浏览器构建")],
    kopf=("结果", "字母", "数量"),
    zeilen=("已分配", "未分配"),
    body="""
<h2>为什么要测量</h2>
<p>扩展在清单中建议一个快捷键(<code>commands</code>、<code>suggested_key</code>)。浏览器可以分配它,也可以让命令没有按键——而屏幕上没有任何迹象说明是哪种情况。2.72.0 建议了 Alt+Shift+N,命令出现时没有快捷键。这在版本上传之前被发现,2.73.0 使用 Alt+Shift+J。2.73.0 的更新日志记录了对 6 个字母(N、J、K、U、P、L)的检查,但没有原始数据。本文对全部 26 个字母重复这项检查,并保留原始数据。</p>

<h2>结果</h2>
{TABELLE}
<p>三次运行(每次都使用全新的浏览器配置文件)得到了相同的划分。对其中 6 个字母,它与 11 月 27 日的更新日志条目一致:N 和 P 未分配,J、K、U 和 L 已分配。</p>

<h2>这对该扩展意味着什么</h2>
<p>Full Page PDF Snap 建议 Alt+Shift+Y(截取)、Alt+Shift+J(保存并打开下一页)和 Alt+Shift+M(系列)。在这次测量中,Y、J 和 M 已分配。被撤回的 2.72.0 所用的 N 没有分配。</p>

<h2>方法</h2>
<p>每个字母一个一次性扩展(Manifest V3),每个扩展只有一个命令,建议 Alt+Shift+&lt;字母&gt;。每次启动浏览器加载七个扩展,因此 26 个字母共启动四次;以未打包方式加载,使用持久配置文件,在虚拟显示器上运行。对每个扩展,打开一个扩展页面并读取 <code>chrome.commands.getAll()</code>:<code>shortcut</code> 为空表示该键没有被分配。没有按任何键。整轮扫描进行了三次。</p>

<h2>自己复现</h2>
<pre>{
  "manifest_version": 3, "name": "Shortcut test N", "version": "1.0",
  "background": { "service_worker": "sw.js" },
  "commands": { "test": { "suggested_key": { "default": "Alt+Shift+N" },
                          "description": "Test" } }
}</pre>
<p>以未打包方式加载它,打开扩展内的任意页面(例如其中的一个 HTML 文件),并在那里运行 <code>chrome.commands.getAll(console.log)</code>。<code>shortcut</code> 不为空表示已分配。</p>

<h2>这项测量没有说明什么</h2>
<ul>
<li>只有一个 Chromium 构建(145.0.7632.6,Playwright 构建),运行在 WSL2 下的 Linux 上。Google Chrome、Microsoft Edge、Windows 和 macOS 没有测量;结果在那里可能不同。</li>
<li>其他已安装、争用同样按键的扩展可能改变结果;这里每个按键只由一个扩展建议。</li>
<li><code>getAll()</code> 报告的是分配情况,而不是按键能到达扩展。</li>
<li>为什么某个键没有被分配,没有进行调查。</li>
<li>用户可以随时在浏览器中更改快捷键。</li>
</ul>
""",
    footer="原始数据:/data/2026-12-01-chromium-alt-shift-shortcuts.json(CC BY 4.0)。所用脚本未公开。这些陈述描述的是所注日期的一次测量;浏览器版本会变化。对其他扩展或任何浏览器厂商的意图不作任何陈述。英语和德语以外的译文借助机器翻译完成,未经母语者审校。通过 About 页面联系方式提出的更正会被采纳并在此注明。",
)
