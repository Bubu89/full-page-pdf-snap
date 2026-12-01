# -*- coding: utf-8 -*-
"""Texts for notes/from-2-16-to-2-73/ (1 December 2026), nine languages.

Source of every row: the project's CHANGELOG (entries 2.16.0 to 2.73.0) and the acceptance reports.
"New" is measured only against the extension's own earlier versions; no market comparison was made.
Rendered by build-entwicklung-post.py.
"""

SLUG = "from-2-16-to-2-73"
DATUM = "2026-12-01"

# (date, version, measured) — language-neutral cells; the change text comes per language
ZEILEN = [
    ("2026-08-01", "2.16.0", "–"),
    ("2026-08-04", "2.28.0", "113 kB / 1,327 kB · OCR 989 / 987"),
    ("2026-08-05 · 2026-08-17", "2.30.0 · 2.34.0", "1 request / capture"),
    ("2026-08-18", "2.38.0", "4 cases"),
    ("2026-08-17 → 09-27", "→ 2.43.0", "2 tests red"),
    ("2026-09-29", "2.48.0", "17 s / 50 s · 0/276"),
    ("2026-09-29", "2.51.0", "372 KB / 1,202 KB · OCR 71.7 / 71.1 %"),
    ("2026-09-29", "2.52.0", "–"),
    ("2026-11-24", "2.61.0", "15–27 s → –"),
    ("2026-11-24", "2.63.0", "≤ 300 / 40,000 px"),
    ("2026-11-25", "2.65.0", "97.5 s → 28.0 s → 19.6 s"),
    ("2026-11-25 → 11-26", "2.66.0–2.67.2", "9 errors caught"),
    ("2026-11-26", "2.68.0–2.68.2", "2.68.1 first through the gate"),
    ("2026-11-26", "2.69.0–2.70.0", "13 / 13 tasks"),
    ("2026-11-27", "2.71.0", "–"),
    ("2026-11-27", "2.72.0 → 2.73.0", "63 / 63 · 86 / 86"),
]

T = {}

T["en"] = dict(
    title="From 2.16 to 2.73: what changed in Full Page PDF Snap, version by version",
    short="From 2.16 to 2.73: what changed, version by version",
    desc="Four months of a browser extension in one table: from stitching screenshots to a time anchor, citation files, a one-pass capture, an agent page and checked facts — each step with the problem it answered, the measured value, and the setbacks.",
    standfirst="Between August and November 2026 Full Page PDF Snap went from a tool that stitches screenshots into one PDF to one that writes evidence: a capture time that does not depend on the device clock, a citation that travels with the file, facts an agent can check. This note lists what came when, which problem it answered and what was measured — including what was taken back.",
    meta="Written 1 December 2026 from the project's changelog · Firefox store version 2.73.0 since 1 December 2026",
    spalten=("Date", "Version", "What changed, and why", "Measured"),
    zeilen=[
        "First signed release on GitHub (Firefox 2.16.0, Chrome 2.14.0). The extension scrolls a page and stitches the screenshots into one continuous PDF.",
        "Colour-depth setting. On a page of text, black and white costs nothing that matters; on a page of photographs it does — so it is a setting, not a default.",
        "Time anchor (2.30.0): before saving, a public random value from the drand network is written into the capture, so the capture cannot be older than that value — independent of the device clock. Always on since 2.34.0; one network request per capture.",
        "Citation file in six styles and an RIS record beside the PDF, and a pointer inside the PDF to them. Firefox had refused the side file because it was handed over as a data: address.",
        "Setback: Chrome captured as a vector PDF with real text from 17 August; since 2.43.0 the vector path is no longer wired in. Two unit tests still expect it.",
        "One pass instead of two in Firefox. The second pass scrolled screen by screen and was slow.",
        "Compact mode: text as a palette image, photos as JPEG. Measured on one 4,000-pixel section of one page.",
        "Firefox asks for access to all websites at installation, because one-pass whole-page capture requires it. A wider permission, chosen by the developer, in exchange for a capture that is not stopped by a prompt.",
        "Agent page agent.html: capture without a key press, result as JSON. An outside tester had needed 15 to 27 s per page, of which 4 to 7 s were the capture itself.",
        'PDF bookmarks from the headings h1–h6 (at most 300), at no cost to the capture. Pages that keep growing (endless scrolling) end at 40,000 px and are reported as cut off.',
        "Text mode without a PDF, and parallel runs in the command-line wrapper. Six pages: PDF one after another 97.5 s, text 28.0 s, text three in parallel 19.6 s (load 3 to 4).",
        "Facts for agents: products with a check that each price is visible on the page, a navigation map, a sidecar file with the SHA-256 of the PDF file (written by the non-public command-line wrapper), declining consent banners. The suites caught nine errors in two days.",
        "Release gate: no “upload” without a green acceptance report for exactly that build. 2.68.0 itself still went out before its own acceptance had passed, and so did 2.68.2 and 2.70.0 (both passed afterwards).",
        "Paging from page numbers and range bars, filters, a minimum pause per site, loading more in text mode, keeping Firefox open between calls. 2.69.0 was built but not fully accepted and not uploaded.",
        "Products from visible lists when a page has no structured data (marked list-dom: read as displayed, not a seller's statement); an address that is a PDF is loaded as it is. Reached the store with 2.73.0 on 1 December (2.71.0 was not uploaded on its own).",
        "Shortcuts for people: save and open the next page, save a series. 2.72.0 was built with a key Chromium does not assign and never uploaded; 2.73.0 passed its acceptance on 27 November and reached the Firefox store on 1 December.",
    ],
    body_nachher="""
<h2>What is new, in our own assessment</h2>
<p>This is the project's own assessment, measured against its earlier versions only. No market comparison with other extensions was made, and none is implied.</p>
<ul>
<li><strong>A capture as evidence, not only as a picture.</strong> The time anchor ties the capture to a moment that does not depend on the device clock; inside the PDF the time anchor's stamp hash covers the image data and the provenance details, and the command-line wrapper (not public) additionally writes a sidecar file with the SHA-256 of the PDF file; a price is reported only together with the check whether it is visible on the page and in the PDF.</li>
<li><strong>The citation travels with the file.</strong> Authors, DOI, licence and retrieval time inside the PDF, a citation file and an RIS record beside it.</li>
<li><strong>An interface for agents that stops at barriers.</strong> The agent page reports a consent wall with <code>code: consent_paywall</code> and, with <code>guard=1</code>, a login page (<code>sensitive</code>); a bot check appears as a warning, and the command-line wrapper reports it as a barrier. The extension never clicks “accept”.</li>
</ul>

<h2>Setbacks and limits</h2>
<ul>
<li>The vector-PDF path in Chrome has not been wired in since 2.43.0 (27 September 2026); two unit tests are red because of it.</li>
<li>Chrome holds only activeTab; its agent functions need a real key press first, and in the 2.68.2 acceptance the Chrome key-press suite needed a repeat (4 of 5, then 5 of 5).</li>
<li>The built 2.67.0 package failed its own suite and was never uploaded; 2.69.0 was not fully accepted; 2.72.0 was withdrawn before upload.</li>
<li>Since 2.52.0 the Firefox version asks for access to all websites at installation. Since 2.34.0 every capture sends one request to the drand network, which sees the IP address and the time.</li>
<li>Agent tasks on real pages: 9 of 10 for 2.68.1 and 2.68.2, 13 of 13 for 2.70.0 — single runs; a retailer's bot check is reported, not solved. Details in <a href="../nine-mistakes-our-tests-caught/">Nine mistakes our tests caught</a>.</li>
<li>The public source repository shows 2.44.0; the Firefox store serves 2.73.0, the Chrome store 2.70.0.</li>
</ul>
""",
    footer="All rows come from the project's changelog and acceptance reports, as of 1 December 2026; measured values are single measurements under the conditions named there, not averages. “New” means new compared with the extension's own earlier versions. No statement is made about other products. Translations other than English and German are machine-assisted and not checked by native speakers. Corrections via the contact on the About page are taken up and noted here. Amended 1 December 2026 (later the same day): the checksum statement was corrected (the sidecar file with the SHA-256 of the PDF file belongs to the non-public command-line wrapper; inside the PDF the time anchor covers the image data), the agent page codes were made exact, and the dates of the time anchor (2.30.0, 5 August) and its permanent activation (2.34.0, 17 August) were separated.",
)

T["de"] = dict(
    title="Von 2.16 bis 2.73: was sich an Full Page PDF Snap geändert hat, Fassung für Fassung",
    short="Von 2.16 bis 2.73: was sich geändert hat, Fassung für Fassung",
    desc="Vier Monate einer Browser-Erweiterung in einer Tabelle: vom Zusammensetzen von Bildschirmfotos zu Zeitanker, Zitationsdatei, Aufnahme in einem Durchgang, Agenten-Seite und geprüften Fakten – jeder Schritt mit dem Problem, das er löste, dem Messwert und den Rückschlägen.",
    standfirst="Zwischen August und November 2026 wurde Full Page PDF Snap von einem Werkzeug, das Bildschirmfotos zu einem PDF zusammensetzt, zu einem, das Belege schreibt: ein Aufnahmezeitpunkt, der nicht an der Geräteuhr hängt, eine Zitation, die mit der Datei reist, Fakten, die ein Agent prüfen kann. Diese Notiz nennt, was wann kam, welches Problem es löste und was gemessen wurde – auch, was zurückgenommen wurde.",
    meta="Geschrieben am 1. Dezember 2026 aus dem Änderungsprotokoll des Projekts · Firefox-Store-Fassung 2.73.0 seit 1. Dezember 2026",
    spalten=("Datum", "Fassung", "Was sich änderte und warum", "Gemessen"),
    zeilen=[
        "Erste signierte Veröffentlichung auf GitHub (Firefox 2.16.0, Chrome 2.14.0). Die Erweiterung scrollt eine Seite und setzt die Bildschirmfotos zu einem durchgehenden PDF zusammen.",
        "Einstellung für die Farbtiefe. Auf einer Textseite kostet Schwarzweiß nichts, was zählt; auf einer Fotoseite schon – deshalb eine Einstellung, kein Standard.",
        "Zeitanker (2.30.0): Vor dem Speichern wird ein öffentlicher Zufallswert des drand-Netzes in die Aufnahme geschrieben; die Aufnahme kann nicht älter sein als dieser Wert – unabhängig von der Geräteuhr. Seit 2.34.0 immer an; eine Netzanfrage je Aufnahme.",
        "Zitationsdatei in sechs Stilen und ein RIS-Datensatz neben dem PDF, dazu ein Verweis im PDF darauf. Firefox hatte die Begleitdatei abgewiesen, weil sie als data:-Adresse übergeben wurde.",
        "Rückschlag: Chrome nahm ab 17. August als Vektor-PDF mit echtem Text auf; seit 2.43.0 ist der Vektorweg nicht mehr eingebunden. Zwei Einzeltests erwarten ihn noch.",
        "Ein Durchgang statt zwei in Firefox. Der zweite Durchgang scrollte Bildschirm für Bildschirm und war langsam.",
        "Modus „Kompakt“: Text als Palettenbild, Fotos als JPEG. Gemessen an einem 4.000-Pixel-Abschnitt einer Seite.",
        "Firefox fragt bei der Installation nach Zugriff auf alle Websites, weil die Aufnahme der ganzen Seite in einem Durchgang ihn verlangt. Eine weitere Berechtigung, vom Entwickler so entschieden, dafür eine Aufnahme, die keine Rückfrage abbricht.",
        "Agenten-Seite agent.html: Aufnahme ohne Tastendruck, Ergebnis als JSON. Ein externer Tester hatte je Seite 15 bis 27 s gebraucht, davon 4 bis 7 s für die Aufnahme selbst.",
        'PDF-Lesezeichen aus den Überschriften h1–h6 (höchstens 300), ohne Mehrkosten für die Aufnahme. Seiten, die weiterwachsen (endloses Scrollen), enden bei 40.000 px und werden als abgeschnitten gemeldet.',
        "Textmodus ohne PDF und Parallelbetrieb im Befehlszeilenwerkzeug. Sechs Seiten: PDF nacheinander 97,5 s, Text 28,0 s, Text zu dritt parallel 19,6 s (Last 3 bis 4).",
        "Fakten für Agenten: Produkte mit Prüfung, ob jeder Preis sichtbar auf der Seite steht, Navigationskarte, Beleg-Datei mit der SHA-256 der PDF-Datei (vom nicht öffentlichen Befehlszeilenwerkzeug geschrieben), Ablehnen von Zustimmungsbannern. Die Testreihen fanden in zwei Tagen neun Fehler.",
        "Sperre vor dem Hochladen: kein „hochladen“ ohne grünen Abnahmebericht für genau diesen Bau. 2.68.0 selbst ging noch hinaus, bevor ihre Abnahme bestanden war, ebenso 2.68.2 und 2.70.0 (beide bestanden danach).",
        "Blättern über Seitenzahlen und Bereichsleisten, Filter, Mindestabstand je Website, Nachladen im Textmodus, Firefox zwischen Aufrufen offen halten. 2.69.0 wurde gebaut, aber nicht voll abgenommen und nicht hochgeladen.",
        "Produkte aus sichtbaren Listen, wenn eine Seite keine strukturierten Angaben hat (gekennzeichnet list-dom: gelesen, was dasteht, keine Händlerangabe); eine Adresse, die ein PDF ist, wird unverändert geladen. Kam am 1. Dezember mit 2.73.0 in den Store (2.71.0 wurde nicht einzeln hochgeladen).",
        "Tastenkürzel für Menschen: sichern und nächste Seite öffnen, eine Serie sichern. 2.72.0 wurde mit einer Taste gebaut, die Chromium nicht vergibt, und nie hochgeladen; 2.73.0 bestand die Abnahme am 27. November und kam am 1. Dezember in den Firefox-Store.",
    ],
    body_nachher="""
<h2>Was neu ist, nach eigener Einschätzung</h2>
<p>Das ist die eigene Einschätzung des Projekts, gemessen nur an seinen früheren Fassungen. Ein Marktvergleich mit anderen Erweiterungen wurde nicht gemacht und ist nicht gemeint.</p>
<ul>
<li><strong>Eine Aufnahme als Beleg, nicht nur als Bild.</strong> Der Zeitanker bindet die Aufnahme an einen Zeitpunkt, der nicht an der Geräteuhr hängt; im PDF deckt der Stempel-Hash des Zeitankers die Bilddaten und die Herkunftsangaben ab, und das (nicht öffentliche) Befehlszeilenwerkzeug schreibt zusätzlich eine Beleg-Datei mit der SHA-256 der PDF-Datei; ein Preis wird nur zusammen mit der Prüfung gemeldet, ob er sichtbar auf der Seite und im PDF steht.</li>
<li><strong>Die Zitation reist mit der Datei.</strong> Autoren, DOI, Lizenz und Abrufzeit im PDF, daneben eine Zitationsdatei und ein RIS-Datensatz.</li>
<li><strong>Eine Schnittstelle für Agenten, die an Schranken anhält.</strong> Die Agenten-Seite meldet eine Zustimmungswand mit <code>code: consent_paywall</code> und, mit <code>guard=1</code>, eine Anmeldeseite (<code>sensitive</code>); eine Bot-Prüfung erscheint als Warnung, das Befehlszeilenwerkzeug meldet sie als Schranke. Die Erweiterung klickt nie „Zustimmen“.</li>
</ul>

<h2>Rückschläge und Grenzen</h2>
<ul>
<li>Der Vektor-PDF-Weg in Chrome ist seit 2.43.0 (27. September 2026) nicht mehr eingebunden; zwei Einzeltests sind deshalb rot.</li>
<li>Chrome hat nur activeTab; seine Agenten-Funktionen brauchen zuerst einen echten Tastendruck, und in der Abnahme von 2.68.2 brauchte die Chrome-Tastenreihe eine Wiederholung (4 von 5, dann 5 von 5).</li>
<li>Das gebaute Paket 2.67.0 fiel durch die eigene Reihe und wurde nie hochgeladen; 2.69.0 wurde nicht voll abgenommen; 2.72.0 wurde vor dem Hochladen zurückgezogen.</li>
<li>Seit 2.52.0 fragt die Firefox-Fassung bei der Installation nach Zugriff auf alle Websites. Seit 2.34.0 schickt jede Aufnahme eine Anfrage an das drand-Netz, das IP-Adresse und Zeitpunkt sieht.</li>
<li>Agenten-Aufgaben an echten Seiten: 9 von 10 für 2.68.1 und 2.68.2, 13 von 13 für 2.70.0 – Einzelläufe; die Bot-Prüfung eines Händlers wird gemeldet, nicht gelöst. Einzelheiten in <a href="../nine-mistakes-our-tests-caught/">Neun Fehler, die unsere Tests fanden</a>.</li>
<li>Das öffentliche Quell-Repository zeigt 2.44.0; der Firefox-Store liefert 2.73.0, der Chrome-Store 2.70.0.</li>
</ul>
""",
    footer="Alle Zeilen stammen aus dem Änderungsprotokoll und den Abnahmeberichten des Projekts, Stand 1. Dezember 2026; Messwerte sind Einzelmessungen unter den dort genannten Bedingungen, keine Mittelwerte. „Neu“ heißt neu gegenüber den eigenen früheren Fassungen der Erweiterung. Über andere Produkte wird nichts ausgesagt. Übersetzungen außer Englisch und Deutsch sind maschinengestützt und nicht muttersprachlich geprüft. Korrekturen über den Kontakt auf der Seite „Offenlegung“ werden übernommen und hier vermerkt. Ergänzt am 1. Dezember 2026 (später am selben Tag): Die Aussage zur Prüfsumme wurde berichtigt (die Beleg-Datei mit der SHA-256 der PDF-Datei gehört zum nicht öffentlichen Befehlszeilenwerkzeug; im PDF deckt der Zeitanker die Bilddaten ab), die Kennzeichen der Agenten-Seite wurden präzisiert, und die Daten des Zeitankers (2.30.0, 5. August) und seiner dauerhaften Aktivierung (2.34.0, 17. August) wurden getrennt.",
)

T["es"] = dict(
    title="De 2.16 a 2.73: qué cambió en Full Page PDF Snap, versión por versión",
    short="De 2.16 a 2.73: qué cambió, versión por versión",
    desc="Cuatro meses de una extensión de navegador en una tabla: de unir capturas de pantalla a un ancla temporal, archivos de cita, captura en una pasada, una página para agentes y hechos comprobados — cada paso con el problema que resolvió, el valor medido y los retrocesos.",
    standfirst="Entre agosto y noviembre de 2026, Full Page PDF Snap pasó de ser una herramienta que une capturas de pantalla en un PDF a una que escribe pruebas: un momento de captura que no depende del reloj del dispositivo, una cita que viaja con el archivo y hechos que un agente puede comprobar. Esta nota recoge qué llegó y cuándo, qué problema resolvió y qué se midió, incluido lo que se retiró.",
    meta="Escrito el 1 de diciembre de 2026 a partir del registro de cambios del proyecto · versión de la tienda de Firefox 2.73.0 desde el 1 de diciembre de 2026",
    spalten=("Fecha", "Versión", "Qué cambió y por qué", "Medido"),
    zeilen=[
        "Primera versión firmada en GitHub (Firefox 2.16.0, Chrome 2.14.0). La extensión desplaza la página y une las capturas en un PDF continuo.",
        "Ajuste de profundidad de color. En una página de texto, blanco y negro no cuesta nada importante; en una de fotos sí, por eso es un ajuste y no el valor por defecto.",
        "Ancla temporal (2.30.0): antes de guardar se escribe en la captura un valor aleatorio público de la red drand, así que la captura no puede ser anterior a ese valor, sin depender del reloj del dispositivo. Siempre activa desde 2.34.0; una petición de red por captura.",
        "Archivo de cita en seis estilos y un registro RIS junto al PDF, más una referencia dentro del PDF. Firefox había rechazado el archivo adjunto porque se entregaba como dirección data:.",
        "Retroceso: desde el 17 de agosto Chrome capturaba como PDF vectorial con texto real; desde 2.43.0 la ruta vectorial ya no está conectada. Dos pruebas unitarias aún la esperan.",
        "Una pasada en lugar de dos en Firefox. La segunda pasada se desplazaba pantalla a pantalla y era lenta.",
        "Modo «compacto»: texto como imagen de paleta, fotos como JPEG. Medido en un tramo de 4.000 píxeles de una página.",
        "Firefox pide acceso a todos los sitios al instalar, porque la captura de la página completa en una pasada lo exige. Un permiso más amplio, elegido por el desarrollador, a cambio de una captura que ningún aviso interrumpe.",
        "Página de agente agent.html: captura sin pulsar teclas, resultado en JSON. Un probador externo había necesitado de 15 a 27 s por página, de ellos 4 a 7 s para la captura.",
        'Marcadores PDF a partir de los encabezados h1–h6 (como máximo 300), sin coste para la captura. Las páginas que siguen creciendo (desplazamiento infinito) terminan en 40 000 px y se notifican como cortadas.',
        "Modo texto sin PDF y ejecución en paralelo en la herramienta de línea de comandos. Seis páginas: PDF una tras otra 97,5 s, texto 28,0 s, texto de tres en paralelo 19,6 s (carga 3 a 4).",
        "Hechos para agentes: productos con comprobación de que cada precio se ve en la página, mapa de navegación, archivo adjunto con el SHA-256 del archivo PDF (escrito por la herramienta de línea de comandos no pública), rechazo de banners de consentimiento. Las baterías encontraron nueve errores en dos días.",
        "Bloqueo antes de subir: ningún «subir» sin informe de aceptación verde para exactamente esa compilación. La propia 2.68.0 salió antes de superar su aceptación, y lo mismo 2.68.2 y 2.70.0 (ambas pasaron después).",
        "Paginación por números de página y barras de rangos, filtros, pausa mínima por sitio, cargar más en modo texto, Firefox abierto entre llamadas. 2.69.0 se compiló pero no se aceptó por completo ni se subió.",
        "Productos de listas visibles cuando una página no tiene datos estructurados (marcados list-dom: lo mostrado, no una declaración del vendedor); una dirección que es un PDF se carga tal cual. Llegó a la tienda con 2.73.0 el 1 de diciembre (2.71.0 no se subió por separado).",
        "Atajos para personas: guardar y abrir la página siguiente, guardar una serie. 2.72.0 se compiló con una tecla que Chromium no asigna y nunca se subió; 2.73.0 superó su aceptación el 27 de noviembre y llegó a la tienda de Firefox el 1 de diciembre.",
    ],
    body_nachher="""
<h2>Qué es nuevo, según nuestra propia valoración</h2>
<p>Es la valoración del propio proyecto, medida solo frente a sus versiones anteriores. No se hizo ninguna comparación de mercado con otras extensiones ni se insinúa.</p>
<ul>
<li><strong>Una captura como prueba, no solo como imagen.</strong> El ancla temporal liga la captura a un momento que no depende del reloj del dispositivo; dentro del PDF, el hash de sello del ancla temporal cubre los datos de imagen y los datos de procedencia, y la herramienta de línea de comandos (no pública) escribe además un archivo adjunto con el SHA-256 del archivo PDF; un precio solo se informa junto con la comprobación de si se ve en la página y en el PDF.</li>
<li><strong>La cita viaja con el archivo.</strong> Autores, DOI, licencia y hora de consulta dentro del PDF; al lado, un archivo de cita y un registro RIS.</li>
<li><strong>Una interfaz para agentes que se detiene ante barreras.</strong> La página de agente informa de un muro de consentimiento con <code>code: consent_paywall</code> y, con <code>guard=1</code>, de una página de acceso (<code>sensitive</code>); una comprobación anti-bots aparece como advertencia y la herramienta de línea de comandos la notifica como barrera. La extensión nunca pulsa «aceptar».</li>
</ul>

<h2>Retrocesos y límites</h2>
<ul>
<li>La ruta de PDF vectorial en Chrome no está conectada desde 2.43.0 (27 de septiembre de 2026); dos pruebas unitarias están en rojo por ello.</li>
<li>Chrome solo tiene activeTab; sus funciones de agente necesitan primero una pulsación real, y en la aceptación de 2.68.2 la batería de pulsación de Chrome necesitó una repetición (4 de 5, luego 5 de 5).</li>
<li>El paquete 2.67.0 compilado falló su propia batería y nunca se subió; 2.69.0 no se aceptó por completo; 2.72.0 se retiró antes de subirla.</li>
<li>Desde 2.52.0 la versión de Firefox pide acceso a todos los sitios al instalar. Desde 2.34.0 cada captura envía una petición a la red drand, que ve la dirección IP y la hora.</li>
<li>Tareas de agente en páginas reales: 9 de 10 con 2.68.1 y 2.68.2, 13 de 13 con 2.70.0, una ejecución cada una; la comprobación anti-bots de un comercio se informa, no se resuelve. Detalles en <a href="../nine-mistakes-our-tests-caught/">Nueve errores que encontraron nuestras pruebas</a>.</li>
<li>El repositorio público de código muestra 2.44.0; la tienda de Firefox sirve 2.73.0, la de Chrome 2.70.0.</li>
</ul>
""",
    footer="Todas las filas proceden del registro de cambios y de los informes de aceptación del proyecto, a 1 de diciembre de 2026; los valores medidos son mediciones únicas en las condiciones allí indicadas, no promedios. «Nuevo» significa nuevo respecto a las versiones anteriores de la propia extensión. No se afirma nada sobre otros productos. Las traducciones distintas del inglés y el alemán se hicieron con ayuda automática y no las han revisado hablantes nativos. Las correcciones a través del contacto de la página About se recogen y se anotan aquí. Ampliado el 1 de diciembre de 2026 (más tarde el mismo día): se corrigió lo dicho sobre la suma de comprobación (el archivo adjunto con el SHA-256 del archivo PDF pertenece a la herramienta de línea de comandos no pública; dentro del PDF el ancla temporal cubre los datos de imagen), se precisaron los códigos de la página de agente y se separaron las fechas del ancla temporal (2.30.0, 5 de agosto) y de su activación permanente (2.34.0, 17 de agosto).",
)

T["fr"] = dict(
    title="De 2.16 à 2.73 : ce qui a changé dans Full Page PDF Snap, version par version",
    short="De 2.16 à 2.73 : ce qui a changé, version par version",
    desc="Quatre mois d’une extension de navigateur dans un tableau : de l’assemblage de captures d’écran à une ancre temporelle, des fichiers de citation, une capture en un seul passage, une page pour agents et des faits vérifiés — chaque étape avec le problème résolu, la valeur mesurée et les revers.",
    standfirst="Entre août et novembre 2026, Full Page PDF Snap est passé d’un outil qui assemble des captures d’écran en un PDF à un outil qui produit des preuves : un moment de capture indépendant de l’horloge de l’appareil, une citation qui voyage avec le fichier, des faits qu’un agent peut vérifier. Cette note indique ce qui est arrivé et quand, quel problème cela réglait et ce qui a été mesuré — y compris ce qui a été retiré.",
    meta="Rédigé le 1er décembre 2026 à partir du journal des modifications du projet · version du store Firefox 2.73.0 depuis le 1er décembre 2026",
    spalten=("Date", "Version", "Ce qui a changé, et pourquoi", "Mesuré"),
    zeilen=[
        "Première version signée sur GitHub (Firefox 2.16.0, Chrome 2.14.0). L’extension fait défiler une page et assemble les captures en un PDF continu.",
        "Réglage de la profondeur de couleur. Sur une page de texte, le noir et blanc ne coûte rien d’important ; sur une page de photos, si — c’est donc un réglage, pas un défaut.",
        "Ancre temporelle (2.30.0) : avant l’enregistrement, une valeur aléatoire publique du réseau drand est écrite dans la capture, qui ne peut donc pas être antérieure à cette valeur — indépendamment de l’horloge de l’appareil. Toujours active depuis 2.34.0 ; une requête réseau par capture.",
        "Fichier de citation en six styles et notice RIS à côté du PDF, plus un renvoi dans le PDF. Firefox refusait le fichier annexe parce qu’il était transmis comme adresse data:.",
        "Revers : à partir du 17 août, Chrome capturait en PDF vectoriel avec du vrai texte ; depuis 2.43.0, la voie vectorielle n’est plus branchée. Deux tests unitaires l’attendent encore.",
        "Un passage au lieu de deux dans Firefox. Le second passage défilait écran par écran et était lent.",
        "Mode « compact » : texte en image à palette, photos en JPEG. Mesuré sur une section de 4 000 pixels d’une page.",
        "Firefox demande l’accès à tous les sites à l’installation, car la capture de la page entière en un passage l’exige. Une permission plus large, choisie par le développeur, en échange d’une capture qu’aucune demande n’interrompt.",
        "Page agent agent.html : capture sans frappe, résultat en JSON. Un testeur extérieur avait mis 15 à 27 s par page, dont 4 à 7 s pour la capture elle-même.",
        'Signets PDF issus des titres h1–h6 (300 au plus), sans coût pour la capture. Les pages qui n’arrêtent pas de grandir (défilement infini) s’arrêtent à 40 000 px et sont signalées comme tronquées.',
        "Mode texte sans PDF et exécution parallèle dans l’outil en ligne de commande. Six pages : PDF l’un après l’autre 97,5 s, texte 28,0 s, texte à trois en parallèle 19,6 s (charge 3 à 4).",
        "Faits pour agents : produits avec vérification que chaque prix est visible sur la page, carte de navigation, fichier annexe avec le SHA-256 du fichier PDF (écrit par l’outil en ligne de commande non public), refus des bannières de consentement. Les séries ont trouvé neuf erreurs en deux jours.",
        "Verrou avant publication : pas de « publier » sans rapport de recette vert pour exactement cette construction. La 2.68.0 elle-même est partie avant d’avoir passé sa recette, de même que 2.68.2 et 2.70.0 (toutes deux ont réussi ensuite).",
        "Pagination par numéros de page et barres de plages, filtres, pause minimale par site, chargement de plus en mode texte, Firefox gardé ouvert entre deux appels. La 2.69.0 a été construite mais pas entièrement acceptée ni publiée.",
        "Produits issus de listes visibles quand une page n’a pas de données structurées (marqués list-dom : lu tel qu’affiché, pas une déclaration du vendeur) ; une adresse qui est un PDF est chargée telle quelle. Arrivée dans le store avec 2.73.0 le 1er décembre (2.71.0 n’a pas été publiée seule).",
        "Raccourcis pour les personnes : enregistrer et ouvrir la page suivante, enregistrer une série. La 2.72.0 a été construite avec une touche que Chromium n’attribue pas et jamais publiée ; la 2.73.0 a passé sa recette le 27 novembre et est arrivée dans le store Firefox le 1er décembre.",
    ],
    body_nachher="""
<h2>Ce qui est nouveau, selon notre propre appréciation</h2>
<p>C’est l’appréciation du projet lui-même, mesurée uniquement par rapport à ses versions antérieures. Aucune comparaison de marché avec d’autres extensions n’a été faite, et aucune n’est sous-entendue.</p>
<ul>
<li><strong>Une capture comme preuve, pas seulement comme image.</strong> L’ancre temporelle relie la capture à un moment indépendant de l’horloge de l’appareil ; dans le PDF, le hachage d’estampille de l’ancre temporelle couvre les données d’image et les indications de provenance, et l’outil en ligne de commande (non public) écrit en plus un fichier annexe avec le SHA-256 du fichier PDF ; un prix n’est indiqué qu’avec la vérification de sa visibilité sur la page et dans le PDF.</li>
<li><strong>La citation voyage avec le fichier.</strong> Auteurs, DOI, licence et heure de consultation dans le PDF, à côté un fichier de citation et une notice RIS.</li>
<li><strong>Une interface pour agents qui s’arrête aux barrières.</strong> La page agent signale un mur de consentement avec <code>code: consent_paywall</code> et, avec <code>guard=1</code>, une page de connexion (<code>sensitive</code>) ; une vérification anti-robots apparaît comme avertissement, et l’outil en ligne de commande la signale comme barrière. L’extension ne clique jamais sur « accepter ».</li>
</ul>

<h2>Revers et limites</h2>
<ul>
<li>La voie PDF vectorielle dans Chrome n’est plus branchée depuis 2.43.0 (27 septembre 2026) ; deux tests unitaires sont rouges pour cette raison.</li>
<li>Chrome n’a que activeTab ; ses fonctions agent exigent d’abord une vraie frappe, et lors de la recette de 2.68.2 la série de frappe Chrome a dû être répétée (4 sur 5, puis 5 sur 5).</li>
<li>Le paquet 2.67.0 construit a échoué à sa propre série et n’a jamais été publié ; la 2.69.0 n’a pas été entièrement acceptée ; la 2.72.0 a été retirée avant publication.</li>
<li>Depuis 2.52.0, la version Firefox demande l’accès à tous les sites à l’installation. Depuis 2.34.0, chaque capture envoie une requête au réseau drand, qui voit l’adresse IP et l’heure.</li>
<li>Tâches d’agent sur de vraies pages : 9 sur 10 pour 2.68.1 et 2.68.2, 13 sur 13 pour 2.70.0 — exécutions uniques ; la vérification anti-robots d’un commerçant est signalée, pas résolue. Détails dans <a href="../nine-mistakes-our-tests-caught/">Neuf erreurs trouvées par nos tests</a>.</li>
<li>Le dépôt public des sources montre 2.44.0 ; le store Firefox sert 2.73.0, celui de Chrome 2.70.0.</li>
</ul>
""",
    footer="Toutes les lignes proviennent du journal des modifications et des rapports de recette du projet, au 1er décembre 2026 ; les valeurs mesurées sont des mesures uniques dans les conditions indiquées, pas des moyennes. « Nouveau » signifie nouveau par rapport aux versions antérieures de l’extension. Rien n’est affirmé sur d’autres produits. Les traductions autres que l’anglais et l’allemand ont été faites avec une aide automatique et n’ont pas été relues par des locuteurs natifs. Les corrections envoyées via le contact de la page About sont reprises et signalées ici. Complété le 1er décembre 2026 (plus tard le même jour) : l’énoncé sur la somme de contrôle a été corrigé (le fichier annexe avec le SHA-256 du fichier PDF appartient à l’outil en ligne de commande non public ; dans le PDF, l’ancre temporelle couvre les données d’image), les codes de la page agent ont été précisés, et les dates de l’ancre temporelle (2.30.0, 5 août) et de son activation permanente (2.34.0, 17 août) ont été séparées.",
)

T["it"] = dict(
    title="Da 2.16 a 2.73: cosa è cambiato in Full Page PDF Snap, versione per versione",
    short="Da 2.16 a 2.73: cosa è cambiato, versione per versione",
    desc="Quattro mesi di un’estensione del browser in una tabella: dall’unire schermate a un’àncora temporale, file di citazione, cattura in un solo passaggio, una pagina per agenti e fatti verificati — ogni passo con il problema risolto, il valore misurato e le battute d’arresto.",
    standfirst="Tra agosto e novembre 2026 Full Page PDF Snap è passato da uno strumento che unisce schermate in un PDF a uno che produce prove: un momento di cattura che non dipende dall’orologio del dispositivo, una citazione che viaggia con il file, fatti che un agente può verificare. Questa nota elenca cosa è arrivato e quando, quale problema risolveva e cosa è stato misurato — compreso ciò che è stato ritirato.",
    meta="Scritto il 1° dicembre 2026 dal registro delle modifiche del progetto · versione nello store di Firefox 2.73.0 dal 1° dicembre 2026",
    spalten=("Data", "Versione", "Cosa è cambiato e perché", "Misurato"),
    zeilen=[
        "Prima versione firmata su GitHub (Firefox 2.16.0, Chrome 2.14.0). L’estensione scorre una pagina e unisce le schermate in un PDF continuo.",
        "Impostazione della profondità di colore. Su una pagina di testo il bianco e nero non costa nulla di importante; su una pagina di foto sì — perciò è un’impostazione, non un valore predefinito.",
        "Àncora temporale (2.30.0): prima del salvataggio un valore casuale pubblico della rete drand viene scritto nella cattura, che quindi non può essere anteriore a quel valore — indipendentemente dall’orologio del dispositivo. Sempre attiva dalla 2.34.0; una richiesta di rete per cattura.",
        "File di citazione in sei stili e un record RIS accanto al PDF, più un rimando nel PDF. Firefox rifiutava il file accessorio perché veniva passato come indirizzo data:.",
        "Battuta d’arresto: dal 17 agosto Chrome catturava come PDF vettoriale con testo reale; dalla 2.43.0 il percorso vettoriale non è più collegato. Due test unitari lo aspettano ancora.",
        "Un passaggio invece di due in Firefox. Il secondo passaggio scorreva schermata per schermata ed era lento.",
        "Modalità «compatta»: testo come immagine a tavolozza, foto come JPEG. Misurato su una sezione di 4.000 pixel di una pagina.",
        "Firefox chiede l’accesso a tutti i siti all’installazione, perché la cattura dell’intera pagina in un passaggio lo richiede. Un permesso più ampio, scelto dallo sviluppatore, in cambio di una cattura che nessuna richiesta interrompe.",
        "Pagina agente agent.html: cattura senza pressione di tasti, risultato in JSON. Un tester esterno aveva impiegato da 15 a 27 s per pagina, di cui 4–7 s per la cattura stessa.",
        'Segnalibri PDF dai titoli h1–h6 (al massimo 300), senza costi per la cattura. Le pagine che continuano a crescere (scorrimento infinito) terminano a 40 000 px e sono segnalate come tagliate.',
        "Modalità testo senza PDF ed esecuzione parallela nello strumento da riga di comando. Sei pagine: PDF una dopo l’altra 97,5 s, testo 28,0 s, testo tre in parallelo 19,6 s (carico 3–4).",
        "Fatti per agenti: prodotti con verifica che ogni prezzo sia visibile sulla pagina, mappa di navigazione, file accessorio con lo SHA-256 del file PDF (scritto dallo strumento da riga di comando non pubblico), rifiuto dei banner di consenso. Le batterie hanno trovato nove errori in due giorni.",
        "Blocco prima del caricamento: nessun «carica» senza un rapporto di collaudo verde per esattamente quella build. La 2.68.0 stessa è uscita prima di superare il proprio collaudo, e così la 2.68.2 e la 2.70.0 (entrambe hanno superato il collaudo dopo).",
        "Paginazione da numeri di pagina e barre di intervalli, filtri, pausa minima per sito, caricare altro in modalità testo, Firefox aperto tra le chiamate. La 2.69.0 è stata compilata ma non collaudata completamente né caricata.",
        "Prodotti da elenchi visibili quando una pagina non ha dati strutturati (marcati list-dom: letto come appare, non una dichiarazione del venditore); un indirizzo che è un PDF viene caricato così com’è. Arrivata nello store con la 2.73.0 il 1° dicembre (la 2.71.0 non è stata caricata da sola).",
        "Scorciatoie per le persone: salvare e aprire la pagina successiva, salvare una serie. La 2.72.0 è stata compilata con un tasto che Chromium non assegna e mai caricata; la 2.73.0 ha superato il collaudo il 27 novembre ed è arrivata nello store di Firefox il 1° dicembre.",
    ],
    body_nachher="""
<h2>Cosa è nuovo, secondo la nostra valutazione</h2>
<p>È la valutazione del progetto stesso, misurata solo rispetto alle sue versioni precedenti. Nessun confronto di mercato con altre estensioni è stato fatto né è sottinteso.</p>
<ul>
<li><strong>Una cattura come prova, non solo come immagine.</strong> L’àncora temporale lega la cattura a un momento che non dipende dall’orologio del dispositivo; nel PDF l’hash di timbro dell’àncora temporale copre i dati immagine e le indicazioni di provenienza, e lo strumento da riga di comando (non pubblico) scrive inoltre un file accessorio con lo SHA-256 del file PDF; un prezzo viene riportato solo insieme alla verifica che sia visibile sulla pagina e nel PDF.</li>
<li><strong>La citazione viaggia con il file.</strong> Autori, DOI, licenza e ora di consultazione nel PDF; accanto, un file di citazione e un record RIS.</li>
<li><strong>Un’interfaccia per agenti che si ferma alle barriere.</strong> La pagina agente segnala un muro di consenso con <code>code: consent_paywall</code> e, con <code>guard=1</code>, una pagina di accesso (<code>sensitive</code>); un controllo anti-bot compare come avviso e lo strumento da riga di comando lo segnala come barriera. L’estensione non clicca mai «accetta».</li>
</ul>

<h2>Battute d’arresto e limiti</h2>
<ul>
<li>Il percorso PDF vettoriale in Chrome non è più collegato dalla 2.43.0 (27 settembre 2026); per questo due test unitari sono rossi.</li>
<li>Chrome ha solo activeTab; le sue funzioni per agenti richiedono prima una pressione reale, e nel collaudo della 2.68.2 la batteria della pressione tasto in Chrome ha richiesto una ripetizione (4 su 5, poi 5 su 5).</li>
<li>Il pacchetto 2.67.0 compilato è fallito nella propria batteria e non è mai stato caricato; la 2.69.0 non è stata collaudata completamente; la 2.72.0 è stata ritirata prima del caricamento.</li>
<li>Dalla 2.52.0 la versione per Firefox chiede l’accesso a tutti i siti all’installazione. Dalla 2.34.0 ogni cattura invia una richiesta alla rete drand, che vede indirizzo IP e ora.</li>
<li>Compiti da agente su pagine reali: 9 su 10 con 2.68.1 e 2.68.2, 13 su 13 con 2.70.0 — esecuzioni singole; il controllo anti-bot di un rivenditore viene segnalato, non risolto. Dettagli in <a href="../nine-mistakes-our-tests-caught/">Nove errori trovati dai nostri test</a>.</li>
<li>Il repository pubblico del codice mostra la 2.44.0; lo store di Firefox serve la 2.73.0, quello di Chrome la 2.70.0.</li>
</ul>
""",
    footer="Tutte le righe provengono dal registro delle modifiche e dai rapporti di collaudo del progetto, al 1° dicembre 2026; i valori misurati sono misure singole nelle condizioni lì indicate, non medie. «Nuovo» significa nuovo rispetto alle versioni precedenti dell’estensione stessa. Non si afferma nulla su altri prodotti. Le traduzioni diverse da inglese e tedesco sono state fatte con assistenza automatica e non controllate da madrelingua. Le correzioni tramite il contatto della pagina About vengono recepite e annotate qui. Integrato il 1° dicembre 2026 (più tardi lo stesso giorno): è stata corretta l’affermazione sulla somma di controllo (il file accessorio con lo SHA-256 del file PDF appartiene allo strumento da riga di comando non pubblico; nel PDF l’àncora temporale copre i dati immagine), sono stati precisati i codici della pagina agente e sono state separate le date dell’àncora temporale (2.30.0, 5 agosto) e della sua attivazione permanente (2.34.0, 17 agosto).",
)

T["pt-BR"] = dict(
    title="De 2.16 a 2.73: o que mudou no Full Page PDF Snap, versão por versão",
    short="De 2.16 a 2.73: o que mudou, versão por versão",
    desc="Quatro meses de uma extensão de navegador numa tabela: de juntar capturas de tela a uma âncora de tempo, arquivos de citação, captura numa única passada, uma página para agentes e fatos conferidos — cada passo com o problema que resolveu, o valor medido e os retrocessos.",
    standfirst="Entre agosto e novembro de 2026, o Full Page PDF Snap passou de uma ferramenta que junta capturas de tela num PDF para uma que produz provas: um momento de captura que não depende do relógio do aparelho, uma citação que viaja com o arquivo, fatos que um agente pode conferir. Esta nota mostra o que veio e quando, qual problema resolveu e o que foi medido — inclusive o que foi retirado.",
    meta="Escrito em 1º de dezembro de 2026 a partir do registro de mudanças do projeto · versão da loja do Firefox 2.73.0 desde 1º de dezembro de 2026",
    spalten=("Data", "Versão", "O que mudou e por quê", "Medido"),
    zeilen=[
        "Primeira versão assinada no GitHub (Firefox 2.16.0, Chrome 2.14.0). A extensão rola a página e junta as capturas num PDF contínuo.",
        "Ajuste de profundidade de cor. Numa página de texto, preto e branco não custa nada importante; numa página de fotos, custa — por isso é um ajuste, não o padrão.",
        "Âncora de tempo (2.30.0): antes de salvar, um valor aleatório público da rede drand é gravado na captura, que então não pode ser anterior a esse valor — sem depender do relógio do aparelho. Sempre ligada desde a 2.34.0; uma requisição de rede por captura.",
        "Arquivo de citação em seis estilos e um registro RIS ao lado do PDF, mais uma referência dentro do PDF. O Firefox recusava o arquivo anexo porque ele era entregue como endereço data:.",
        "Retrocesso: a partir de 17 de agosto o Chrome capturava como PDF vetorial com texto real; desde a 2.43.0 o caminho vetorial não está mais ligado. Dois testes unitários ainda o esperam.",
        "Uma passada em vez de duas no Firefox. A segunda passada rolava tela por tela e era lenta.",
        "Modo «compacto»: texto como imagem de paleta, fotos como JPEG. Medido num trecho de 4.000 pixels de uma página.",
        "O Firefox pede acesso a todos os sites na instalação, porque a captura da página inteira numa passada exige isso. Uma permissão mais ampla, escolhida pelo desenvolvedor, em troca de uma captura que nenhum aviso interrompe.",
        "Página de agente agent.html: captura sem tecla, resultado em JSON. Um testador externo tinha precisado de 15 a 27 s por página, dos quais 4 a 7 s para a captura em si.",
        'Marcadores de PDF a partir dos títulos h1–h6 (no máximo 300), sem custo para a captura. Páginas que continuam crescendo (rolagem infinita) terminam em 40 000 px e são informadas como cortadas.',
        "Modo texto sem PDF e execução paralela na ferramenta de linha de comando. Seis páginas: PDF uma após a outra 97,5 s, texto 28,0 s, texto três em paralelo 19,6 s (carga 3 a 4).",
        "Fatos para agentes: produtos com checagem de que cada preço aparece na página, mapa de navegação, arquivo anexo com o SHA-256 do arquivo PDF (gravado pela ferramenta de linha de comando não pública), recusa de banners de consentimento. As baterias acharam nove erros em dois dias.",
        "Trava antes do envio: nenhum «enviar» sem relatório de aceitação verde para exatamente aquela compilação. A própria 2.68.0 ainda saiu antes de passar na sua aceitação, e o mesmo vale para a 2.68.2 e a 2.70.0 (ambas passaram depois).",
        "Paginação por números de página e barras de intervalos, filtros, pausa mínima por site, carregar mais no modo texto, Firefox aberto entre chamadas. A 2.69.0 foi compilada, mas não totalmente aceita nem enviada.",
        "Produtos de listas visíveis quando uma página não tem dados estruturados (marcados list-dom: lido como exibido, não uma declaração do vendedor); um endereço que é um PDF é carregado como está. Chegou à loja com a 2.73.0 em 1º de dezembro (a 2.71.0 não foi enviada sozinha).",
        "Atalhos para pessoas: salvar e abrir a próxima página, salvar uma série. A 2.72.0 foi compilada com uma tecla que o Chromium não atribui e nunca foi enviada; a 2.73.0 passou na aceitação em 27 de novembro e chegou à loja do Firefox em 1º de dezembro.",
    ],
    body_nachher="""
<h2>O que é novo, na nossa própria avaliação</h2>
<p>É a avaliação do próprio projeto, medida apenas contra as suas versões anteriores. Nenhuma comparação de mercado com outras extensões foi feita nem é sugerida.</p>
<ul>
<li><strong>Uma captura como prova, não só como imagem.</strong> A âncora de tempo liga a captura a um momento que não depende do relógio do aparelho; dentro do PDF, o hash de carimbo da âncora de tempo cobre os dados de imagem e as indicações de origem, e a ferramenta de linha de comando (não pública) grava além disso um arquivo anexo com o SHA-256 do arquivo PDF; um preço só é informado junto com a checagem de que aparece na página e no PDF.</li>
<li><strong>A citação viaja com o arquivo.</strong> Autores, DOI, licença e hora de acesso dentro do PDF; ao lado, um arquivo de citação e um registro RIS.</li>
<li><strong>Uma interface para agentes que para nas barreiras.</strong> A página de agente informa um muro de consentimento com <code>code: consent_paywall</code> e, com <code>guard=1</code>, uma página de login (<code>sensitive</code>); uma checagem anti-robô aparece como aviso e a ferramenta de linha de comando a informa como barreira. A extensão nunca clica em «aceitar».</li>
</ul>

<h2>Retrocessos e limites</h2>
<ul>
<li>O caminho de PDF vetorial no Chrome não está ligado desde a 2.43.0 (27 de setembro de 2026); por isso dois testes unitários estão vermelhos.</li>
<li>O Chrome tem só activeTab; suas funções de agente precisam antes de uma tecla real, e na aceitação da 2.68.2 a bateria de tecla do Chrome precisou ser repetida (4 de 5, depois 5 de 5).</li>
<li>O pacote 2.67.0 compilado falhou na própria bateria e nunca foi enviado; a 2.69.0 não foi totalmente aceita; a 2.72.0 foi retirada antes do envio.</li>
<li>Desde a 2.52.0 a versão do Firefox pede acesso a todos os sites na instalação. Desde a 2.34.0 cada captura envia uma requisição à rede drand, que vê o endereço IP e a hora.</li>
<li>Tarefas de agente em páginas reais: 9 de 10 com 2.68.1 e 2.68.2, 13 de 13 com 2.70.0 — execuções únicas; a checagem anti-robô de um varejista é informada, não resolvida. Detalhes em <a href="../nine-mistakes-our-tests-caught/">Nove erros que nossos testes encontraram</a>.</li>
<li>O repositório público do código mostra a 2.44.0; a loja do Firefox serve a 2.73.0, a do Chrome a 2.70.0.</li>
</ul>
""",
    footer="Todas as linhas vêm do registro de mudanças e dos relatórios de aceitação do projeto, em 1º de dezembro de 2026; os valores medidos são medições únicas nas condições indicadas lá, não médias. «Novo» significa novo em relação às versões anteriores da própria extensão. Nada se afirma sobre outros produtos. Traduções além de inglês e alemão foram feitas com auxílio automático e não revisadas por falantes nativos. Correções enviadas pelo contato da página About são acolhidas e registradas aqui. Complementado em 1º de dezembro de 2026 (mais tarde no mesmo dia): corrigiu-se a afirmação sobre a soma de verificação (o arquivo anexo com o SHA-256 do arquivo PDF pertence à ferramenta de linha de comando não pública; dentro do PDF a âncora de tempo cobre os dados de imagem), precisaram-se os códigos da página de agente e separaram-se as datas da âncora de tempo (2.30.0, 5 de agosto) e de sua ativação permanente (2.34.0, 17 de agosto).",
)

T["ru"] = dict(
    title="От 2.16 до 2.73: что изменилось в Full Page PDF Snap, версия за версией",
    short="От 2.16 до 2.73: что изменилось, версия за версией",
    desc="Четыре месяца развития расширения браузера в одной таблице: от склейки снимков экрана к якорю времени, файлам цитирования, захвату за один проход, странице для агентов и проверенным фактам — каждый шаг с решённой проблемой, измеренным значением и неудачами.",
    standfirst="С августа по ноябрь 2026 года Full Page PDF Snap превратился из инструмента, склеивающего снимки экрана в один PDF, в инструмент, создающий доказательства: время захвата, не зависящее от часов устройства, цитату, которая путешествует вместе с файлом, факты, которые агент может проверить. Здесь перечислено, что и когда появилось, какую проблему решало и что было измерено, — включая то, что пришлось откатить.",
    meta="Написано 1 декабря 2026 по журналу изменений проекта · версия в магазине Firefox 2.73.0 с 1 декабря 2026",
    spalten=("Дата", "Версия", "Что изменилось и почему", "Измерено"),
    zeilen=[
        "Первый подписанный выпуск на GitHub (Firefox 2.16.0, Chrome 2.14.0). Расширение прокручивает страницу и склеивает снимки в один непрерывный PDF.",
        "Настройка глубины цвета. На странице с текстом чёрно-белый режим ничего важного не стоит, на странице с фотографиями — стоит; поэтому это настройка, а не значение по умолчанию.",
        "Якорь времени (2.30.0): перед сохранением в захват записывается публичное случайное значение сети drand, поэтому захват не может быть старше этого значения — независимо от часов устройства. С 2.34.0 включён всегда; один сетевой запрос на захват.",
        "Файл цитирования в шести стилях и запись RIS рядом с PDF, плюс ссылка на них внутри PDF. Firefox отвергал сопутствующий файл, потому что он передавался как адрес data:.",
        "Неудача: с 17 августа Chrome сохранял векторный PDF с настоящим текстом; с 2.43.0 векторный путь больше не подключён. Два модульных теста всё ещё его ожидают.",
        "Один проход вместо двух в Firefox. Второй проход прокручивал экран за экраном и был медленным.",
        "Режим «компактный»: текст как палитровое изображение, фото как JPEG. Измерено на участке страницы в 4000 пикселей.",
        "Firefox при установке запрашивает доступ ко всем сайтам, потому что этого требует захват всей страницы за один проход. Более широкое разрешение, выбранное разработчиком, в обмен на захват, который не прерывается запросом.",
        "Страница агента agent.html: захват без нажатия клавиш, результат в JSON. Внешнему тестировщику требовалось 15–27 с на страницу, из них 4–7 с на сам захват.",
        'Закладки PDF из заголовков h1–h6 (не более 300), без затрат для захвата. Страницы, которые продолжают расти (бесконечная прокрутка), обрываются на 40 000 px и помечаются как обрезанные.',
        "Текстовый режим без PDF и параллельные прогоны в инструменте командной строки. Шесть страниц: PDF по очереди 97,5 с, текст 28,0 с, текст по три параллельно 19,6 с (нагрузка 3–4).",
        "Факты для агентов: товары с проверкой, что каждая цена видна на странице, карта навигации, сопутствующий файл с SHA-256 файла PDF (его пишет непубличный инструмент командной строки), отклонение баннеров согласия. Наборы тестов нашли девять ошибок за два дня.",
        "Запрет перед загрузкой: никакого «загружать» без зелёного отчёта о приёмке именно этой сборки. Сама 2.68.0 ушла ещё до того, как прошла свою приёмку, так же 2.68.2 и 2.70.0 (обе прошли её позже).",
        "Листание по номерам страниц и панелям диапазонов, фильтры, минимальная пауза на сайт, подгрузка в текстовом режиме, Firefox остаётся открытым между вызовами. 2.69.0 была собрана, но не прошла полную приёмку и не загружалась.",
        "Товары из видимых списков, если на странице нет структурированных данных (с пометкой list-dom: прочитано как показано, не заявление продавца); адрес, который является PDF, загружается как есть. Попала в магазин вместе с 2.73.0 1 декабря (2.71.0 отдельно не загружалась).",
        "Сочетания клавиш для людей: сохранить и открыть следующую страницу, сохранить серию. 2.72.0 была собрана с клавишей, которую Chromium не назначает, и не загружалась; 2.73.0 прошла приёмку 27 ноября и 1 декабря попала в магазин Firefox.",
    ],
    body_nachher="""
<h2>Что нового — по нашей собственной оценке</h2>
<p>Это собственная оценка проекта, в сравнении только с его прежними версиями. Сравнения с другими расширениями на рынке не проводилось и не подразумевается.</p>
<ul>
<li><strong>Захват как доказательство, а не только как картинка.</strong> Якорь времени привязывает захват к моменту, не зависящему от часов устройства; внутри PDF хеш штампа якоря времени охватывает данные изображения и сведения о происхождении, а инструмент командной строки (не публичный) дополнительно записывает сопутствующий файл с SHA-256 файла PDF; цена сообщается только вместе с проверкой, видна ли она на странице и в PDF.</li>
<li><strong>Цитата путешествует вместе с файлом.</strong> Авторы, DOI, лицензия и время обращения внутри PDF, рядом — файл цитирования и запись RIS.</li>
<li><strong>Интерфейс для агентов, который останавливается у барьеров.</strong> Страница агента сообщает о стене согласия с <code>code: consent_paywall</code> и, при <code>guard=1</code>, о странице входа (<code>sensitive</code>); проверка на ботов появляется как предупреждение, а инструмент командной строки сообщает о ней как о барьере. Расширение никогда не нажимает «согласиться».</li>
</ul>

<h2>Неудачи и ограничения</h2>
<ul>
<li>Векторный путь PDF в Chrome не подключён с 2.43.0 (27 сентября 2026); из-за этого два модульных теста красные.</li>
<li>У Chrome есть только activeTab; функции агента сначала требуют реального нажатия клавиши, а при приёмке 2.68.2 набор нажатия клавиш в Chrome пришлось повторить (4 из 5, затем 5 из 5).</li>
<li>Собранный пакет 2.67.0 не прошёл собственный набор и не загружался; 2.69.0 не прошла полную приёмку; 2.72.0 отозвана до загрузки.</li>
<li>С 2.52.0 версия для Firefox запрашивает при установке доступ ко всем сайтам. С 2.34.0 каждый захват отправляет запрос в сеть drand, которая видит IP-адрес и время.</li>
<li>Задачи агента на реальных страницах: 9 из 10 для 2.68.1 и 2.68.2, 13 из 13 для 2.70.0 — по одному прогону; проверка на ботов у продавца фиксируется, а не решается. Подробности — в заметке <a href="../nine-mistakes-our-tests-caught/">Девять ошибок, найденных нашими тестами</a>.</li>
<li>Публичный репозиторий исходного кода показывает 2.44.0; магазин Firefox отдаёт 2.73.0, магазин Chrome — 2.70.0.</li>
</ul>
""",
    footer="Все строки взяты из журнала изменений и отчётов о приёмке проекта по состоянию на 1 декабря 2026; измеренные значения — единичные измерения в указанных там условиях, а не средние. «Новое» означает новое по сравнению с прежними версиями самого расширения. О других продуктах ничего не утверждается. Переводы, кроме английского и немецкого, выполнены с машинной помощью и не проверены носителями языка. Исправления через контакт на странице About принимаются и отмечаются здесь. Дополнено 1 декабря 2026 (позже в тот же день): исправлено утверждение о контрольной сумме (сопутствующий файл с SHA-256 файла PDF относится к непубличному инструменту командной строки; внутри PDF якорь времени охватывает данные изображения), уточнены коды страницы агента, разделены даты якоря времени (2.30.0, 5 августа) и его постоянного включения (2.34.0, 17 августа).",
)

T["ja"] = dict(
    title="2.16 から 2.73 へ：Full Page PDF Snap で何が変わったか、版ごとに",
    short="2.16 から 2.73 へ：版ごとの変化",
    desc="ブラウザ拡張機能の4か月を1つの表に：スクリーンショットのつなぎ合わせから、時刻アンカー、引用ファイル、1回での取得、エージェント用ページ、検証済みの事実まで — 各段階で解決した問題、測定値、後退も含めて。",
    standfirst="2026年8月から11月にかけて、Full Page PDF Snap はスクリーンショットを1つのPDFにつなぐ道具から、証拠を書き出す道具になった。端末の時計に依存しない取得時刻、ファイルと一緒に移動する引用、エージェントが検証できる事実である。このノートは、何がいつ入ったか、どの問題に応えたか、何を測ったか — 取り下げたものも含めて — を記す。",
    meta="2026年12月1日、プロジェクトの変更履歴をもとに作成 · Firefox ストア版 2.73.0(2026年12月1日から)",
    spalten=("日付", "版", "何が変わったか、その理由", "測定値"),
    zeilen=[
        "GitHub で最初の署名付きリリース（Firefox 2.16.0、Chrome 2.14.0）。ページをスクロールし、スクリーンショットを1つの連続したPDFにつなぐ。",
        "色深度の設定。文字のページでは白黒にしても大事なものは失われないが、写真のページでは失われる。だから既定ではなく設定にした。",
        "時刻アンカー（2.30.0）：保存前に drand ネットワークの公開乱数を取得結果に書き込む。取得はその値より古くはありえず、端末の時計に依存しない。2.34.0 以降は常に有効で、取得ごとにネットワーク要求が1回発生する。",
        "6つのスタイルの引用ファイルと RIS レコードを PDF の横に置き、PDF 内からも参照する。Firefox は data: アドレスで渡された付属ファイルを拒否していた。",
        "後退：8月17日から Chrome は本物の文字を持つベクターPDFで取得していたが、2.43.0 以降ベクター経路は組み込まれていない。2つの単体テストがまだそれを前提にしている。",
        "Firefox で2回ではなく1回の走査に。2回目の走査は画面ごとにスクロールし、遅かった。",
        "「コンパクト」モード：文字はパレット画像、写真は JPEG。あるページの 4,000 ピクセルの区間で測定。",
        "Firefox はインストール時に全サイトへのアクセスを求める。ページ全体を1回で取得するのに必要だからである。より広い権限を開発者の判断で採用し、その代わり確認ダイアログで取得が止まらなくなった。",
        "エージェントページ agent.html：キー入力なしで取得し、結果を JSON で返す。外部のテスターは1ページに15〜27秒かかり、そのうち取得自体は4〜7秒だった。",
        '見出し h1–h6 からの PDF しおり(最大300件)。取得のコストは増えません。伸び続けるページ(無限スクロール)は 40,000 px で打ち切られ、「途中で切れた」と報告されます。',
        "PDFなしのテキストモードと、コマンドラインツールでの並列実行。6ページで、PDFを順番に 97.5 秒、テキスト 28.0 秒、テキスト3並列 19.6 秒（負荷 3〜4）。",
        "エージェント向けの事実：各価格がページ上に見えるかの確認付きの商品情報、ナビゲーションマップ、PDF ファイルの SHA-256 を持つ付属ファイル（非公開のコマンドラインツールが書き出す）、同意バナーの拒否。テスト群は2日で9つの誤りを見つけた。",
        "アップロード前の関門：そのビルドに対する緑の受け入れ報告がなければ「アップロード」としない。2.68.0 自体は受け入れ合格前に出てしまい、2.68.2 と 2.70.0 も同様だった（どちらもその後に合格）。",
        "ページ番号や範囲バーによるページ送り、フィルター、サイトごとの最小間隔、テキストモードでの追加読み込み、呼び出し間で Firefox を開いたままにする機能。2.69.0 はビルドしたが完全な受け入れをせず、アップロードもしなかった。",
        "構造化データのないページでは見えている一覧から商品を読む（list-dom と表示：表示どおりに読んだもので、販売者の表明ではない）。PDF であるアドレスはそのまま読み込む。12月1日に 2.73.0 とともにストアに登場(2.71.0 は単独ではアップロードされなかった)。",
        "人向けのショートカット：保存して次のページを開く、連続保存。2.72.0 は Chromium が割り当てないキーでビルドしたためアップロードしなかった。2.73.0 は11月27日に受け入れに合格し、12月1日に Firefox ストアに登場した。",
    ],
    body_nachher="""
<h2>何が新しいか（自己評価）</h2>
<p>これはプロジェクト自身の評価であり、比べているのは自分の過去の版だけである。他の拡張機能との市場比較は行っておらず、それを示唆するものでもない。</p>
<ul>
<li><strong>画像ではなく証拠としての取得。</strong> 時刻アンカーが取得を端末の時計に依存しない時点に結びつけ、PDF の中では時刻アンカーのスタンプハッシュが画像データと出所情報をカバーし、（非公開の）コマンドラインツールが PDF ファイルの SHA-256 を持つ付属ファイルを別に書き出し、価格はページと PDF で見えるかの確認と一緒にだけ報告される。</li>
<li><strong>引用がファイルと一緒に移動する。</strong> 著者、DOI、ライセンス、閲覧時刻を PDF 内に、横に引用ファイルと RIS レコードを置く。</li>
<li><strong>障壁で止まるエージェント用インターフェース。</strong> エージェントページは同意の壁を <code>code: consent_paywall</code> で、<code>guard=1</code> のときはログインページ（<code>sensitive</code>）を報告する。ボット確認は警告として現れ、コマンドラインツールは障壁として報告する。拡張機能は決して「同意」を押さない。</li>
</ul>

<h2>後退と限界</h2>
<ul>
<li>Chrome のベクターPDF経路は 2.43.0（2026年9月27日）以降組み込まれておらず、そのため単体テスト2件が赤である。</li>
<li>Chrome は activeTab しか持たず、エージェント機能には先に実際のキー入力が必要。2.68.2 の受け入れでは Chrome のキー入力テスト群に再実行が必要だった（5件中4件、その後5件中5件）。</li>
<li>ビルドした 2.67.0 パッケージは自身のテスト群に落ちてアップロードされず、2.69.0 は完全な受け入れを経ず、2.72.0 はアップロード前に取り下げた。</li>
<li>2.52.0 以降、Firefox 版はインストール時に全サイトへのアクセスを求める。2.34.0 以降、取得ごとに drand ネットワークへ要求を1回送り、相手には IP アドレスと時刻が見える。</li>
<li>実際のページでのエージェント課題：2.68.1 と 2.68.2 で10件中9件、2.70.0 で13件中13件（各1回の実行）。販売店のボット確認は報告するだけで解決しない。詳細は<a href="../nine-mistakes-our-tests-caught/">テストが見つけた9つの誤り</a>。</li>
<li>公開ソースリポジトリは 2.44.0 のままで、Firefox ストアは 2.73.0、Chrome ストアは 2.70.0 を配布している。</li>
</ul>
""",
    footer="すべての行は2026年12月1日時点のプロジェクトの変更履歴と受け入れ報告に基づく。測定値はそこに記した条件での1回の測定であり、平均ではない。「新しい」とは拡張機能自身の過去の版と比べて新しいという意味である。他の製品については何も述べない。英語とドイツ語以外の翻訳は機械の支援によるもので、ネイティブスピーカーの確認は受けていない。About ページの連絡先から寄せられた訂正は反映し、ここに記録する。 2026年12月1日（同日あとで）に補足・訂正：チェックサムに関する記述を訂正した（PDF ファイルの SHA-256 を持つ付属ファイルは非公開のコマンドラインツールのもので、PDF 内では時刻アンカーが画像データをカバーする）。エージェントページのコードを正確にし、時刻アンカー（2.30.0、8月5日）と常時有効化（2.34.0、8月17日）の日付を分けた。",
)

T["zh-CN"] = dict(
    title="从 2.16 到 2.73：Full Page PDF Snap 逐版本的变化",
    short="从 2.16 到 2.73：逐版本的变化",
    desc="一张表看一个浏览器扩展的四个月：从拼接截图，到时间锚、引用文件、一次完成截取、面向智能体的页面和经过核对的事实——每一步都写明解决的问题、测得的数值和挫折。",
    standfirst="2026 年 8 月到 11 月，Full Page PDF Snap 从一个把截图拼成一个 PDF 的工具，变成了一个生成证据的工具：不依赖设备时钟的截取时间、随文件一起走的引用、智能体可以核对的事实。本文列出什么在何时加入、解决了什么问题、测到了什么——也包括被撤回的部分。",
    meta="2026 年 12 月 1 日根据项目更新日志撰写 · Firefox 商店版本 2.73.0(自 2026 年 12 月 1 日起)",
    spalten=("日期", "版本", "改了什么、为什么", "测得"),
    zeilen=[
        "GitHub 上的第一个签名发布（Firefox 2.16.0、Chrome 2.14.0）。扩展滚动页面，把截图拼成一个连续的 PDF。",
        "色深设置。在文字页面上，黑白不会损失重要内容；在照片页面上会——所以它是设置，而不是默认值。",
        "时间锚（2.30.0）：保存前把 drand 网络的公开随机值写入截取结果，因此截取不可能早于这个值——与设备时钟无关。自 2.34.0 起始终开启；每次截取一次网络请求。",
        "PDF 旁边的六种格式引用文件和一条 RIS 记录，PDF 内还有指向它们的引用。此前 Firefox 拒绝了以 data: 地址交付的附属文件。",
        "挫折：从 8 月 17 日起 Chrome 以带真实文字的矢量 PDF 截取；自 2.43.0 起矢量路径不再接入。两个单元测试仍然期待它。",
        "Firefox 中由两遍改为一遍。第二遍逐屏滚动，很慢。",
        "“紧凑”模式：文字为调色板图像，照片为 JPEG。在某一页面的 4,000 像素区段上测得。",
        "Firefox 在安装时请求访问所有网站，因为一次截取整页需要这一权限。更宽的权限由开发者决定采用，换来不会被授权提示打断的截取。",
        "智能体页面 agent.html：无需按键即可截取，结果为 JSON。一位外部测试者此前每页需要 15 至 27 秒，其中截取本身仅 4 至 7 秒。",
        '由标题 h1–h6 生成的 PDF 书签(最多 300 个),不增加截取成本。持续增长的页面(无限滚动)在 40,000 px 处结束,并被标记为已截断。',
        "不生成 PDF 的文本模式，以及命令行工具中的并行运行。六个页面：逐个生成 PDF 97.5 秒，文本 28.0 秒，三路并行文本 19.6 秒（负载 3 至 4）。",
        "面向智能体的事实：带“每个价格是否在页面上可见”核对的商品信息、导航图、带有 PDF 文件 SHA-256 的附属文件（由未公开的命令行工具写出）、拒绝同意横幅。测试套件两天内发现九个错误。",
        "上传前关卡：没有针对该构建的绿色验收报告，就不说“上传”。2.68.0 本身仍在通过验收之前发布了，2.68.2 和 2.70.0 也是如此（两者随后都通过了）。",
        "通过页码和区间栏翻页、筛选、每个网站的最小间隔、文本模式下加载更多、在调用之间保持 Firefox 打开。2.69.0 已构建，但未完成全部验收，也未上传。",
        "页面没有结构化数据时从可见列表读取商品（标记为 list-dom：按显示内容读取，不是卖家的声明）；本身是 PDF 的地址按原样加载。于 12 月 1 日随 2.73.0 进入商店(2.71.0 没有单独上传)。",
        "面向人工使用的快捷键：保存并打开下一页、连续保存一组。2.72.0 用了 Chromium 不分配的按键，从未上传；2.73.0 于 11 月 27 日通过验收，并于 12 月 1 日进入 Firefox 商店。",
    ],
    body_nachher="""
<h2>有什么新东西（我们自己的评估）</h2>
<p>这是项目自身的评估，只与它自己的早期版本相比。没有做与其他扩展的市场比较，也不暗示任何此类比较。</p>
<ul>
<li><strong>截取作为证据，而不只是图片。</strong>时间锚把截取与一个不依赖设备时钟的时刻绑定；在 PDF 内，时间锚的戳记哈希覆盖图像数据和出处信息，而（未公开的）命令行工具另外写出带有 PDF 文件 SHA-256 的附属文件；价格只与“是否在页面和 PDF 中可见”的核对一起报告。</li>
<li><strong>引用随文件一起走。</strong>作者、DOI、许可和访问时间写在 PDF 内，旁边还有引用文件和 RIS 记录。</li>
<li><strong>遇到障碍就停下的智能体接口。</strong>智能体页面用 <code>code: consent_paywall</code> 报告同意墙，在 <code>guard=1</code> 时报告登录页（<code>sensitive</code>）；机器人检查表现为警告，命令行工具将其报告为障碍。扩展从不点击“同意”。</li>
</ul>

<h2>挫折与局限</h2>
<ul>
<li>Chrome 中的矢量 PDF 路径自 2.43.0（2026 年 9 月 27 日）起不再接入；因此有两个单元测试为红色。</li>
<li>Chrome 只有 activeTab；其智能体功能需要先有一次真实按键，在 2.68.2 的验收中 Chrome 按键套件需要重跑（5 项中 4 项，然后 5 项中 5 项）。</li>
<li>构建好的 2.67.0 包没有通过自身套件，从未上传；2.69.0 未完成全部验收；2.72.0 在上传前撤回。</li>
<li>自 2.52.0 起，Firefox 版本在安装时请求访问所有网站。自 2.34.0 起，每次截取都会向 drand 网络发送一次请求，对方能看到 IP 地址和时间。</li>
<li>真实网页上的智能体任务：2.68.1 和 2.68.2 为 10 项中 9 项，2.70.0 为 13 项中 13 项——各运行一次；零售商的机器人检查会被报告，而不是被解决。详见<a href="../nine-mistakes-our-tests-caught/">测试发现的九个错误</a>。</li>
<li>公开的源码仓库显示 2.44.0；Firefox 商店分发的是 2.73.0,Chrome 商店分发的是 2.70.0。</li>
</ul>
""",
    footer="所有行均来自项目截至 2026 年 12 月 1 日的更新日志和验收报告；测得数值是在其中所述条件下的单次测量，而非平均值。“新”指相对于扩展自身早期版本而言。对其他产品不作任何陈述。英语和德语以外的译文借助机器翻译完成，未经母语者审校。通过 About 页面联系方式提出的更正会被采纳并在此注明。 2026 年 12 月 1 日（当天稍后）补充或更正：更正了关于校验和的表述（带有 PDF 文件 SHA-256 的附属文件属于未公开的命令行工具；在 PDF 内，时间锚覆盖图像数据），明确了智能体页面的代码，并把时间锚（2.30.0，8 月 5 日）与其永久启用（2.34.0，8 月 17 日）的日期分开。",
)

# Language-specific texts for the "measured" cells that are words, not numbers (row index -> text)
MESS = {
 "en": {2: "1 request per capture", 3: "4 cases", 4: "2 unit tests red", 11: "9 errors caught", 12: "2.68.1 passed before upload; 2.68.2, 2.70.0 after", 13: "13 of 13 agent tasks"},
 "de": {2: "1 Anfrage je Aufnahme", 3: "4 Fälle", 4: "2 Einzeltests rot", 11: "9 Fehler gefunden", 12: "2.68.1 vor dem Hochladen bestanden; 2.68.2, 2.70.0 danach", 13: "13 von 13 Agenten-Aufgaben"},
 "es": {2: "1 petición por captura", 3: "4 casos", 4: "2 pruebas unitarias en rojo", 11: "9 errores encontrados", 12: "2.68.1 pasó antes de subir; 2.68.2, 2.70.0 después", 13: "13 de 13 tareas de agente"},
 "fr": {2: "1 requête par capture", 3: "4 cas", 4: "2 tests unitaires rouges", 11: "9 erreurs trouvées", 12: "2.68.1 réussie avant publication ; 2.68.2, 2.70.0 après", 13: "13 sur 13 tâches d’agent"},
 "it": {2: "1 richiesta per cattura", 3: "4 casi", 4: "2 test unitari rossi", 11: "9 errori trovati", 12: "2.68.1 superata prima del caricamento; 2.68.2, 2.70.0 dopo", 13: "13 su 13 compiti da agente"},
 "pt-BR": {2: "1 requisição por captura", 3: "4 casos", 4: "2 testes unitários vermelhos", 11: "9 erros encontrados", 12: "2.68.1 passou antes do envio; 2.68.2, 2.70.0 depois", 13: "13 de 13 tarefas de agente"},
 "ru": {2: "1 запрос на захват", 3: "4 случая", 4: "2 модульных теста красные", 11: "найдено 9 ошибок", 12: "2.68.1 прошла до загрузки; 2.68.2, 2.70.0 — после", 13: "13 из 13 задач агента"},
 "ja": {2: "取得ごとに要求1回", 3: "4ケース", 4: "単体テスト2件が赤", 11: "誤り9件を発見", 12: "2.68.1 はアップロード前に合格、2.68.2・2.70.0 は後", 13: "エージェント課題13件中13件"},
 "zh-CN": {2: "每次截取 1 次请求", 3: "4 种情形", 4: "2 个单元测试为红", 11: "发现 9 个错误", 12: "2.68.1 上传前通过；2.68.2、2.70.0 在上传后", 13: "13 项智能体任务中 13 项"},
}


FIGURES = {
 "en": [("15", "steps from 2.16.0 to 2.73.0"), ("3", "versions built and never uploaded"), ("17 s", "instead of 50 s, one pass")],
 "de": [("15", "Schritte von 2.16.0 bis 2.73.0"), ("3", "Fassungen gebaut und nie hochgeladen"), ("17 s", "statt 50 s, ein Durchgang")],
 "es": [("15", "pasos de 2.16.0 a 2.73.0"), ("3", "versiones compiladas y nunca subidas"), ("17 s", "en lugar de 50 s, una pasada")],
 "fr": [("15", "étapes de 2.16.0 à 2.73.0"), ("3", "versions construites et jamais publiées"), ("17 s", "au lieu de 50 s, un passage")],
 "it": [("15", "passi da 2.16.0 a 2.73.0"), ("3", "versioni compilate e mai caricate"), ("17 s", "invece di 50 s, un passaggio")],
 "pt-BR": [("15", "passos de 2.16.0 a 2.73.0"), ("3", "versões compiladas e nunca enviadas"), ("17 s", "em vez de 50 s, uma passada")],
 "ru": [("15", "шагов от 2.16.0 до 2.73.0"), ("3", "версии собраны и не загружались"), ("17 с", "вместо 50 с, один проход")],
 "ja": [("15", "2.16.0 から 2.73.0 までの段階"), ("3", "ビルドしたが未アップロードの版"), ("17 秒", "50 秒ではなく、1回の走査")],
 "zh-CN": [("15", "从 2.16.0 到 2.73.0 的步骤"), ("3", "已构建但从未上传的版本"), ("17 秒", "而非 50 秒，一遍完成")],
}
for _k, _v in FIGURES.items():
    T[_k]["figures"] = _v
