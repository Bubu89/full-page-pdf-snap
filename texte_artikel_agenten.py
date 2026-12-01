# -*- coding: utf-8 -*-
"""Texts for for-agents/follow-pages/ (1 December 2026), nine languages.

Own test run on the Firefox store file 2.73.0 (raw data docs/data/2026-12-01-follow-pages-agent-test.json).
The add-on's agent page and the NON-PUBLIC command-line wrapper are kept apart on purpose.
"""
DATUM = "2026-12-01"
SLUG = "follow-pages"
DATEN = "/data/2026-12-01-follow-pages-agent-test.json"
# (key, result cell, seconds) — language-neutral; the case label comes per language
ZEILEN = [
    ("chain", "next: p2.html", "4.3"), ("chain_last", "next: –", "4.3"), ("numbers", "next: num3.html · nextFrom: numbers", "4.3"),
    ("range", "next: r2.html · nextFrom: numbers", "4.0"), ("plain", "next: –", "4.2"), ("login", "exit 7 · code: sensitive", "4.4"),
    ("missing", "exit 6 · HTTP 404 · warning", "4.5"), ("local", "exit 2", "0.1"), ("parallel", "3 results", "5.8"),
    ("sess1", "Firefox started", "3.7"), ("sess2", "Firefox reused", "1.6"),
]
T = {}

T["en"] = dict(
    title="Following pages as an agent: navigation map, text mode and wrapper exit codes — tested on the Firefox store file 2.73.0",
    short="Following pages as an agent: navigation map and text mode",
    desc="What the add-on's agent page returns for the next page (link, page numbers, range bar), what only the non-public command-line wrapper adds (exit codes, evidence file), and an own run of 11 cases on the Firefox store file 2.73.0: 11 of 11 as expected.",
    standfirst="An agent that has to read a hit list, a thread or a chapter needs three things: the address of the next page, a reason to stop, and a record of what it read. This note separates what the browser add-on does from what only our command-line wrapper does, and shows an own test run.",
    meta="Tested 1 December 2026 on the file the Firefox store serves for 2.73.0 · local test pages, one run each",
    figures=[("11 of 11", "cases gave the expected result"), ("3", "ways the next page was found: link, page numbers, range bar"), ("1.6 s", "follow-up call with Firefox kept open")],
    kopf=("Case", "Result", "Seconds"),
    faelle=dict(chain="Link chain, page 1 of 4 (rel=next)", chain_last="Link chain, last page", numbers="Numbered page bar, page 2 of 4", range="Range bar “1–50 | 51–100 | 101–150”, first range", plain="Page without any next sign", login="Login page (password field)", missing="Missing page", local="Local address without the permission flag", parallel="Three pages in parallel", sess1="Session: first call", sess2="Session: follow-up call"),
    body="""
<div class="box"><h3>Who does what</h3><p><strong>The add-on (agent page <code>agent.html</code>, Firefox):</strong> text mode <code>text=1</code> without a PDF, the result with <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code>; <code>nextFrom: "numbers"</code> when the next page comes from a page bar), headings, links with a role, <code>httpStatus</code>, <code>warning</code> and <code>code</code>, <code>dismiss=1</code> (declines consent banners, never accepts) and <code>guard=1</code> (refuses login and payment pages). <strong>Only the non-public command-line wrapper:</strong> the exit codes (2 local address, 6 error page, 7 sensitive page), the barrier message, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> and the evidence file <code>.snap.json</code> with the SHA-256 of the PDF file. The add-on alone does not write that file.</p></div>

<h2>Steps for an agent</h2>
<ol>
<li>Open <code>agent.html?url=&lt;address&gt;&amp;text=1&amp;guard=1</code> of the extension.</li>
<li>Read <code>httpStatus</code>, <code>warning</code> and <code>code</code> first. Stop at a consent wall (<code>consent_paywall</code>), a login page (<code>sensitive</code>), an error page or a bot check (it shows up in <code>warning</code>).</li>
<li>Take <code>navigation.next</code>. If it is empty, this is the last page. Otherwise open that address the same way.</li>
<li>Keep the addresses already read and stop on a repeat.</li>
<li>Wait between pages: the add-on has no minimum pause (the wrapper has <code>--pace</code>).</li>
</ol>

<h2>Own test run</h2>
<p>The file served by the Firefox store for 2.73.0 (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 without a window, 13 small local test pages written for this run: four linked by <code>rel="next"</code>, four with a numbered page bar, three with a range bar, one without any sign, one with a password field. One run per case; the seconds are those of the whole wrapper call including the browser start.</p>
{TABELLE}
<p>Every case gave the result expected beforehand. A range bar is reported with <code>nextFrom: "numbers"</code>, the same source as a page bar.</p>

<h2>Limits</h2>
<ul>
<li>Local test pages and one run each: this shows the behaviour on the structures built, not on the web.</li>
<li>Not part of this run: <code>dismiss=1</code> on a real consent banner, real public sites, Chrome (the agent page needs a real key press there), the PDF capture and the evidence file.</li>
<li>The wrapper is not public; the add-on does not provide exit codes or the evidence file.</li>
<li>Every capture also fetches a public time anchor from the drand network, which sees the IP address and the time.</li>
<li>Follow pages only where you may, at a pace the site tolerates, and within its terms.</li>
</ul>
""",
    footer="Raw data: /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). The statements describe one run on the date given. “New” means new compared with the extension's own earlier versions; nothing is said about other products. Translations other than English and German are machine-assisted and not checked by native speakers. Corrections via the contact on the About page are taken up and noted here.",
)

T["de"] = dict(
    title="Folgeseiten per Agent: Navigationskarte, Textmodus und Rückgabewerte des Werkzeugs — getestet an der Firefox-Store-Datei 2.73.0",
    short="Folgeseiten per Agent: Navigationskarte und Textmodus",
    desc="Was die Agenten-Seite des Add-ons für die nächste Seite liefert (Verweis, Seitenzahlen, Bereichsleiste), was nur das nicht öffentliche Befehlszeilenwerkzeug ergänzt (Rückgabewerte, Beleg-Datei) und ein eigener Lauf mit 11 Fällen an der Firefox-Store-Datei 2.73.0: 11 von 11 wie erwartet.",
    standfirst="Ein Agent, der eine Trefferliste, einen Strang oder ein Kapitel lesen soll, braucht drei Dinge: die Adresse der nächsten Seite, einen Grund zum Anhalten und einen Nachweis, was er gelesen hat. Diese Notiz trennt, was das Browser-Add-on tut, von dem, was nur unser Befehlszeilenwerkzeug tut, und zeigt einen eigenen Testlauf.",
    meta="Getestet am 1. Dezember 2026 an der Datei, die der Firefox-Store für 2.73.0 ausliefert · lokale Testseiten, je ein Lauf",
    figures=[("11 von 11", "Fälle mit dem erwarteten Ergebnis"), ("3", "Wege zur nächsten Seite: Verweis, Seitenzahlen, Bereichsleiste"), ("1,6 s", "Folgeaufruf bei offen gehaltenem Firefox")],
    kopf=("Fall", "Ergebnis", "Sekunden"),
    faelle=dict(chain="Verweiskette, Seite 1 von 4 (rel=next)", chain_last="Verweiskette, letzte Seite", numbers="Nummerierte Seitenleiste, Seite 2 von 4", range="Bereichsleiste „1–50 | 51–100 | 101–150“, erster Bereich", plain="Seite ohne jedes Weiter-Zeichen", login="Anmeldeseite (Passwortfeld)", missing="Fehlende Seite", local="Lokale Adresse ohne Freigabe-Schalter", parallel="Drei Seiten parallel", sess1="Sitzung: erster Aufruf", sess2="Sitzung: Folgeaufruf"),
    body="""
<div class="box"><h3>Wer was tut</h3><p><strong>Das Add-on (Agenten-Seite <code>agent.html</code>, Firefox):</strong> Textmodus <code>text=1</code> ohne PDF, das Ergebnis mit <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code>; <code>nextFrom: "numbers"</code>, wenn die nächste Seite aus einer Seitenleiste kommt), Überschriften, Verweise mit Rolle, <code>httpStatus</code>, <code>warning</code> und <code>code</code>, <code>dismiss=1</code> (lehnt Zustimmungsbanner ab, stimmt nie zu) und <code>guard=1</code> (weist Anmelde- und Zahlungsseiten ab). <strong>Nur das nicht öffentliche Befehlszeilenwerkzeug:</strong> die Rückgabewerte (2 lokale Adresse, 6 Fehlerseite, 7 sensible Seite), die Schranken-Meldung, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> und die Beleg-Datei <code>.snap.json</code> mit der SHA-256 der PDF-Datei. Das Add-on allein schreibt diese Datei nicht.</p></div>

<h2>Schritte für einen Agenten</h2>
<ol>
<li><code>agent.html?url=&lt;Adresse&gt;&amp;text=1&amp;guard=1</code> der Erweiterung öffnen.</li>
<li>Zuerst <code>httpStatus</code>, <code>warning</code> und <code>code</code> lesen. Anhalten bei einer Zustimmungswand (<code>consent_paywall</code>), einer Anmeldeseite (<code>sensitive</code>), einer Fehlerseite oder einer Bot-Prüfung (steht in <code>warning</code>).</li>
<li><code>navigation.next</code> nehmen. Ist es leer, ist dies die letzte Seite. Sonst diese Adresse genauso öffnen.</li>
<li>Schon gelesene Adressen merken und bei einer Wiederholung anhalten.</li>
<li>Zwischen den Seiten warten: Das Add-on hat keine Mindestpause (das Werkzeug hat <code>--pace</code>).</li>
</ol>

<h2>Eigener Testlauf</h2>
<p>Die Datei, die der Firefox-Store für 2.73.0 ausliefert (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 ohne Fenster, 13 kleine lokale Testseiten für diesen Lauf: vier mit <code>rel="next"</code> verkettet, vier mit nummerierter Seitenleiste, drei mit Bereichsleiste, eine ohne jedes Zeichen, eine mit Passwortfeld. Ein Lauf je Fall; die Sekunden gelten für den ganzen Aufruf des Werkzeugs samt Browserstart.</p>
{TABELLE}
<p>Jeder Fall ergab das vorher erwartete Ergebnis. Eine Bereichsleiste wird mit <code>nextFrom: "numbers"</code> gemeldet, derselben Quelle wie eine Seitenleiste.</p>

<h2>Grenzen</h2>
<ul>
<li>Lokale Testseiten und je ein Lauf: Das zeigt das Verhalten an den gebauten Strukturen, nicht im Web.</li>
<li>Nicht Teil dieses Laufs: <code>dismiss=1</code> an einem echten Zustimmungsbanner, echte öffentliche Seiten, Chrome (die Agenten-Seite braucht dort einen echten Tastendruck), die PDF-Aufnahme und die Beleg-Datei.</li>
<li>Das Werkzeug ist nicht öffentlich; das Add-on liefert weder Rückgabewerte noch die Beleg-Datei.</li>
<li>Jede Aufnahme holt außerdem einen öffentlichen Zeitanker vom drand-Netz, das IP-Adresse und Uhrzeit sieht.</li>
<li>Folgeseiten nur dort holen, wo es erlaubt ist, in einem Tempo, das die Seite verträgt, und im Rahmen ihrer Bedingungen.</li>
</ul>
""",
    footer="Rohdaten: /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). Die Aussagen beschreiben einen Lauf am genannten Tag. „Neu“ heißt neu gegenüber den eigenen früheren Fassungen der Erweiterung; über andere Produkte wird nichts ausgesagt. Übersetzungen außer Englisch und Deutsch sind maschinengestützt und nicht muttersprachlich geprüft. Korrekturen über den Kontakt auf der Seite „Offenlegung“ werden übernommen und hier vermerkt.",
)

T["es"] = dict(
    title="Seguir páginas como agente: mapa de navegación, modo texto y códigos de salida de la herramienta — probado con el archivo de la tienda de Firefox 2.73.0",
    short="Seguir páginas como agente: mapa de navegación y modo texto",
    desc="Qué devuelve la página de agente de la extensión para la página siguiente (enlace, números de página, barra de rangos), qué añade solo la herramienta de línea de comandos no pública (códigos de salida, archivo de prueba) y una ejecución propia de 11 casos con el archivo de la tienda de Firefox 2.73.0: 11 de 11 como se esperaba.",
    standfirst="Un agente que debe leer una lista de resultados, un hilo o un capítulo necesita tres cosas: la dirección de la página siguiente, un motivo para detenerse y un registro de lo leído. Esta nota separa lo que hace la extensión del navegador de lo que solo hace nuestra herramienta de línea de comandos, y muestra una prueba propia.",
    meta="Probado el 1 de diciembre de 2026 con el archivo que sirve la tienda de Firefox para 2.73.0 · páginas de prueba locales, una ejecución cada una",
    figures=[("11 de 11", "casos con el resultado esperado"), ("3", "vías a la página siguiente: enlace, números de página, barra de rangos"), ("1,6 s", "llamada siguiente con Firefox abierto")],
    kopf=("Caso", "Resultado", "Segundos"),
    faelle=dict(chain="Cadena de enlaces, página 1 de 4 (rel=next)", chain_last="Cadena de enlaces, última página", numbers="Barra de páginas numerada, página 2 de 4", range="Barra de rangos «1–50 | 51–100 | 101–150», primer rango", plain="Página sin ninguna señal de continuación", login="Página de inicio de sesión (campo de contraseña)", missing="Página inexistente", local="Dirección local sin el indicador de permiso", parallel="Tres páginas en paralelo", sess1="Sesión: primera llamada", sess2="Sesión: llamada siguiente"),
    body="""
<div class="box"><h3>Quién hace qué</h3><p><strong>La extensión (página de agente <code>agent.html</code>, Firefox):</strong> modo texto <code>text=1</code> sin PDF, el resultado con <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code>; <code>nextFrom: "numbers"</code> cuando la página siguiente sale de una barra de páginas), encabezados, enlaces con rol, <code>httpStatus</code>, <code>warning</code> y <code>code</code>, <code>dismiss=1</code> (rechaza banners de consentimiento, nunca acepta) y <code>guard=1</code> (rechaza páginas de acceso y de pago). <strong>Solo la herramienta de línea de comandos no pública:</strong> los códigos de salida (2 dirección local, 6 página de error, 7 página sensible), el aviso de barrera, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> y el archivo de prueba <code>.snap.json</code> con el SHA-256 del archivo PDF. La extensión por sí sola no escribe ese archivo.</p></div>

<h2>Pasos para un agente</h2>
<ol>
<li>Abrir <code>agent.html?url=&lt;dirección&gt;&amp;text=1&amp;guard=1</code> de la extensión.</li>
<li>Leer primero <code>httpStatus</code>, <code>warning</code> y <code>code</code>. Detenerse ante un muro de consentimiento (<code>consent_paywall</code>), una página de acceso (<code>sensitive</code>), una página de error o una comprobación anti-bots (aparece en <code>warning</code>).</li>
<li>Tomar <code>navigation.next</code>. Si está vacío, es la última página. Si no, abrir esa dirección del mismo modo.</li>
<li>Recordar las direcciones ya leídas y detenerse ante una repetición.</li>
<li>Esperar entre páginas: la extensión no tiene pausa mínima (la herramienta tiene <code>--pace</code>).</li>
</ol>

<h2>Prueba propia</h2>
<p>El archivo que sirve la tienda de Firefox para 2.73.0 (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 sin ventana, 13 pequeñas páginas de prueba locales escritas para esta ejecución: cuatro enlazadas con <code>rel="next"</code>, cuatro con barra de páginas numerada, tres con barra de rangos, una sin ninguna señal y una con campo de contraseña. Una ejecución por caso; los segundos son los de toda la llamada de la herramienta, incluido el arranque del navegador.</p>
{TABELLE}
<p>Todos los casos dieron el resultado esperado de antemano. Una barra de rangos se notifica con <code>nextFrom: "numbers"</code>, la misma fuente que una barra de páginas.</p>

<h2>Límites</h2>
<ul>
<li>Páginas de prueba locales y una ejecución cada una: muestra el comportamiento en las estructuras construidas, no en la web.</li>
<li>No forman parte de esta ejecución: <code>dismiss=1</code> en un banner de consentimiento real, sitios públicos reales, Chrome (allí la página de agente necesita una pulsación real), la captura en PDF y el archivo de prueba.</li>
<li>La herramienta no es pública; la extensión no ofrece códigos de salida ni el archivo de prueba.</li>
<li>Cada captura también obtiene un ancla temporal pública de la red drand, que ve la dirección IP y la hora.</li>
<li>Siga páginas solo donde esté permitido, a un ritmo que el sitio tolere y dentro de sus condiciones.</li>
</ul>
""",
    footer="Datos brutos: /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). Las afirmaciones describen una ejecución en la fecha indicada. «Nuevo» significa nuevo respecto a las versiones anteriores de la propia extensión; no se afirma nada sobre otros productos. Las traducciones distintas del inglés y el alemán se hicieron con ayuda automática y no las han revisado hablantes nativos. Las correcciones a través del contacto de la página About se recogen y se anotan aquí.",
)

T["fr"] = dict(
    title="Suivre les pages en agent : carte de navigation, mode texte et codes de sortie de l’outil — testé sur le fichier du store Firefox 2.73.0",
    short="Suivre les pages en agent : carte de navigation et mode texte",
    desc="Ce que la page agent de l’extension renvoie pour la page suivante (lien, numéros de page, barre de plages), ce que seul l’outil en ligne de commande non public ajoute (codes de sortie, fichier de preuve) et une exécution propre de 11 cas sur le fichier du store Firefox 2.73.0 : 11 sur 11 comme prévu.",
    standfirst="Un agent qui doit lire une liste de résultats, un fil ou un chapitre a besoin de trois choses : l’adresse de la page suivante, une raison de s’arrêter et une trace de ce qu’il a lu. Cette note sépare ce que fait l’extension du navigateur de ce que fait seulement notre outil en ligne de commande, et montre un test propre.",
    meta="Testé le 1er décembre 2026 sur le fichier que le store Firefox sert pour 2.73.0 · pages de test locales, une exécution chacune",
    figures=[("11 sur 11", "cas avec le résultat attendu"), ("3", "voies vers la page suivante : lien, numéros de page, barre de plages"), ("1,6 s", "appel suivant avec Firefox gardé ouvert")],
    kopf=("Cas", "Résultat", "Secondes"),
    faelle=dict(chain="Chaîne de liens, page 1 sur 4 (rel=next)", chain_last="Chaîne de liens, dernière page", numbers="Barre de pages numérotée, page 2 sur 4", range="Barre de plages « 1–50 | 51–100 | 101–150 », première plage", plain="Page sans aucun signe de suite", login="Page de connexion (champ de mot de passe)", missing="Page inexistante", local="Adresse locale sans l’option d’autorisation", parallel="Trois pages en parallèle", sess1="Session : premier appel", sess2="Session : appel suivant"),
    body="""
<div class="box"><h3>Qui fait quoi</h3><p><strong>L’extension (page agent <code>agent.html</code>, Firefox) :</strong> mode texte <code>text=1</code> sans PDF, le résultat avec <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code> ; <code>nextFrom: "numbers"</code> quand la page suivante vient d’une barre de pages), titres, liens avec rôle, <code>httpStatus</code>, <code>warning</code> et <code>code</code>, <code>dismiss=1</code> (refuse les bannières de consentement, n’accepte jamais) et <code>guard=1</code> (refuse les pages de connexion et de paiement). <strong>Seulement l’outil en ligne de commande non public :</strong> les codes de sortie (2 adresse locale, 6 page d’erreur, 7 page sensible), le message de barrière, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> et le fichier de preuve <code>.snap.json</code> avec le SHA-256 du fichier PDF. L’extension seule n’écrit pas ce fichier.</p></div>

<h2>Étapes pour un agent</h2>
<ol>
<li>Ouvrir <code>agent.html?url=&lt;adresse&gt;&amp;text=1&amp;guard=1</code> de l’extension.</li>
<li>Lire d’abord <code>httpStatus</code>, <code>warning</code> et <code>code</code>. S’arrêter devant un mur de consentement (<code>consent_paywall</code>), une page de connexion (<code>sensitive</code>), une page d’erreur ou une vérification anti-robots (elle apparaît dans <code>warning</code>).</li>
<li>Prendre <code>navigation.next</code>. S’il est vide, c’est la dernière page. Sinon, ouvrir cette adresse de la même façon.</li>
<li>Retenir les adresses déjà lues et s’arrêter en cas de répétition.</li>
<li>Attendre entre les pages : l’extension n’a pas de pause minimale (l’outil a <code>--pace</code>).</li>
</ol>

<h2>Test propre</h2>
<p>Le fichier que le store Firefox sert pour 2.73.0 (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 sans fenêtre, 13 petites pages de test locales écrites pour cette exécution : quatre liées par <code>rel="next"</code>, quatre avec une barre de pages numérotée, trois avec une barre de plages, une sans aucun signe, une avec un champ de mot de passe. Une exécution par cas ; les secondes valent pour l’appel entier de l’outil, démarrage du navigateur compris.</p>
{TABELLE}
<p>Chaque cas a donné le résultat attendu à l’avance. Une barre de plages est signalée avec <code>nextFrom: "numbers"</code>, la même source qu’une barre de pages.</p>

<h2>Limites</h2>
<ul>
<li>Pages de test locales et une exécution chacune : cela montre le comportement sur les structures construites, pas sur le web.</li>
<li>Hors de cette exécution : <code>dismiss=1</code> sur une vraie bannière de consentement, de vrais sites publics, Chrome (la page agent y exige une vraie frappe), la capture PDF et le fichier de preuve.</li>
<li>L’outil n’est pas public ; l’extension ne fournit ni codes de sortie ni fichier de preuve.</li>
<li>Chaque capture récupère aussi une ancre temporelle publique auprès du réseau drand, qui voit l’adresse IP et l’heure.</li>
<li>Ne suivez des pages que là où c’est permis, à un rythme que le site tolère et dans le cadre de ses conditions.</li>
</ul>
""",
    footer="Données brutes : /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). Les énoncés décrivent une exécution à la date indiquée. « Nouveau » signifie nouveau par rapport aux versions antérieures de l’extension elle-même ; rien n’est affirmé sur d’autres produits. Les traductions autres que l’anglais et l’allemand ont été faites avec une aide automatique et n’ont pas été relues par des locuteurs natifs. Les corrections envoyées via le contact de la page About sont reprises et signalées ici.",
)

T["it"] = dict(
    title="Seguire le pagine come agente: mappa di navigazione, modalità testo e codici di uscita dello strumento — provato sul file dello store di Firefox 2.73.0",
    short="Seguire le pagine come agente: mappa di navigazione e modalità testo",
    desc="Cosa restituisce la pagina agente dell’estensione per la pagina successiva (link, numeri di pagina, barra di intervalli), cosa aggiunge solo lo strumento da riga di comando non pubblico (codici di uscita, file di prova) e un’esecuzione propria di 11 casi sul file dello store di Firefox 2.73.0: 11 su 11 come previsto.",
    standfirst="Un agente che deve leggere un elenco di risultati, una discussione o un capitolo ha bisogno di tre cose: l’indirizzo della pagina successiva, un motivo per fermarsi e una traccia di ciò che ha letto. Questa nota separa ciò che fa l’estensione del browser da ciò che fa solo il nostro strumento da riga di comando, e mostra una prova propria.",
    meta="Provato il 1° dicembre 2026 sul file che lo store di Firefox serve per la 2.73.0 · pagine di prova locali, una esecuzione ciascuna",
    figures=[("11 su 11", "casi con il risultato atteso"), ("3", "vie verso la pagina successiva: link, numeri di pagina, barra di intervalli"), ("1,6 s", "chiamata successiva con Firefox tenuto aperto")],
    kopf=("Caso", "Risultato", "Secondi"),
    faelle=dict(chain="Catena di link, pagina 1 di 4 (rel=next)", chain_last="Catena di link, ultima pagina", numbers="Barra di pagine numerata, pagina 2 di 4", range="Barra di intervalli «1–50 | 51–100 | 101–150», primo intervallo", plain="Pagina senza alcun segno di prosecuzione", login="Pagina di accesso (campo password)", missing="Pagina inesistente", local="Indirizzo locale senza l’opzione di permesso", parallel="Tre pagine in parallelo", sess1="Sessione: prima chiamata", sess2="Sessione: chiamata successiva"),
    body="""
<div class="box"><h3>Chi fa cosa</h3><p><strong>L’estensione (pagina agente <code>agent.html</code>, Firefox):</strong> modalità testo <code>text=1</code> senza PDF, il risultato con <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code>; <code>nextFrom: "numbers"</code> quando la pagina successiva viene da una barra di pagine), titoli, link con ruolo, <code>httpStatus</code>, <code>warning</code> e <code>code</code>, <code>dismiss=1</code> (rifiuta i banner di consenso, non accetta mai) e <code>guard=1</code> (rifiuta le pagine di accesso e di pagamento). <strong>Solo lo strumento da riga di comando non pubblico:</strong> i codici di uscita (2 indirizzo locale, 6 pagina di errore, 7 pagina sensibile), il messaggio di barriera, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> e il file di prova <code>.snap.json</code> con lo SHA-256 del file PDF. L’estensione da sola non scrive quel file.</p></div>

<h2>Passaggi per un agente</h2>
<ol>
<li>Aprire <code>agent.html?url=&lt;indirizzo&gt;&amp;text=1&amp;guard=1</code> dell’estensione.</li>
<li>Leggere prima <code>httpStatus</code>, <code>warning</code> e <code>code</code>. Fermarsi davanti a un muro di consenso (<code>consent_paywall</code>), a una pagina di accesso (<code>sensitive</code>), a una pagina di errore o a un controllo anti-bot (compare in <code>warning</code>).</li>
<li>Prendere <code>navigation.next</code>. Se è vuoto, è l’ultima pagina. Altrimenti aprire quell’indirizzo allo stesso modo.</li>
<li>Ricordare gli indirizzi già letti e fermarsi a una ripetizione.</li>
<li>Attendere tra le pagine: l’estensione non ha una pausa minima (lo strumento ha <code>--pace</code>).</li>
</ol>

<h2>Prova propria</h2>
<p>Il file che lo store di Firefox serve per la 2.73.0 (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 senza finestra, 13 piccole pagine di prova locali scritte per questa esecuzione: quattro collegate con <code>rel="next"</code>, quattro con barra di pagine numerata, tre con barra di intervalli, una senza alcun segno e una con campo password. Una esecuzione per caso; i secondi valgono per l’intera chiamata dello strumento, avvio del browser incluso.</p>
{TABELLE}
<p>Ogni caso ha dato il risultato atteso in anticipo. Una barra di intervalli viene segnalata con <code>nextFrom: "numbers"</code>, la stessa fonte di una barra di pagine.</p>

<h2>Limiti</h2>
<ul>
<li>Pagine di prova locali e una esecuzione ciascuna: mostra il comportamento sulle strutture costruite, non sul web.</li>
<li>Non fanno parte di questa esecuzione: <code>dismiss=1</code> su un vero banner di consenso, siti pubblici reali, Chrome (lì la pagina agente richiede una pressione reale), la cattura in PDF e il file di prova.</li>
<li>Lo strumento non è pubblico; l’estensione non fornisce codici di uscita né il file di prova.</li>
<li>Ogni cattura recupera inoltre un’àncora temporale pubblica dalla rete drand, che vede l’indirizzo IP e l’ora.</li>
<li>Segui le pagine solo dove è consentito, a un ritmo che il sito tollera e nel rispetto delle sue condizioni.</li>
</ul>
""",
    footer="Dati grezzi: /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). Le affermazioni descrivono una esecuzione alla data indicata. «Nuovo» significa nuovo rispetto alle versioni precedenti dell’estensione stessa; non si afferma nulla su altri prodotti. Le traduzioni diverse da inglese e tedesco sono state fatte con assistenza automatica e non controllate da madrelingua. Le correzioni tramite il contatto della pagina About vengono recepite e annotate qui.",
)

T["pt-BR"] = dict(
    title="Seguir páginas como agente: mapa de navegação, modo texto e códigos de saída da ferramenta — testado no arquivo da loja do Firefox 2.73.0",
    short="Seguir páginas como agente: mapa de navegação e modo texto",
    desc="O que a página de agente da extensão devolve para a próxima página (link, números de página, barra de intervalos), o que só a ferramenta de linha de comando não pública acrescenta (códigos de saída, arquivo de prova) e uma execução própria de 11 casos no arquivo da loja do Firefox 2.73.0: 11 de 11 como esperado.",
    standfirst="Um agente que precisa ler uma lista de resultados, um tópico ou um capítulo precisa de três coisas: o endereço da próxima página, um motivo para parar e um registro do que leu. Esta nota separa o que a extensão do navegador faz do que só a nossa ferramenta de linha de comando faz, e mostra um teste próprio.",
    meta="Testado em 1º de dezembro de 2026 no arquivo que a loja do Firefox serve para a 2.73.0 · páginas de teste locais, uma execução cada",
    figures=[("11 de 11", "casos com o resultado esperado"), ("3", "caminhos até a próxima página: link, números de página, barra de intervalos"), ("1,6 s", "chamada seguinte com o Firefox mantido aberto")],
    kopf=("Caso", "Resultado", "Segundos"),
    faelle=dict(chain="Cadeia de links, página 1 de 4 (rel=next)", chain_last="Cadeia de links, última página", numbers="Barra de páginas numerada, página 2 de 4", range="Barra de intervalos «1–50 | 51–100 | 101–150», primeiro intervalo", plain="Página sem nenhum sinal de continuação", login="Página de login (campo de senha)", missing="Página inexistente", local="Endereço local sem a opção de permissão", parallel="Três páginas em paralelo", sess1="Sessão: primeira chamada", sess2="Sessão: chamada seguinte"),
    body="""
<div class="box"><h3>Quem faz o quê</h3><p><strong>A extensão (página de agente <code>agent.html</code>, Firefox):</strong> modo texto <code>text=1</code> sem PDF, o resultado com <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code>; <code>nextFrom: "numbers"</code> quando a próxima página vem de uma barra de páginas), títulos, links com papel, <code>httpStatus</code>, <code>warning</code> e <code>code</code>, <code>dismiss=1</code> (recusa banners de consentimento, nunca aceita) e <code>guard=1</code> (recusa páginas de login e de pagamento). <strong>Só a ferramenta de linha de comando não pública:</strong> os códigos de saída (2 endereço local, 6 página de erro, 7 página sensível), a mensagem de barreira, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> e o arquivo de prova <code>.snap.json</code> com o SHA-256 do arquivo PDF. A extensão sozinha não grava esse arquivo.</p></div>

<h2>Passos para um agente</h2>
<ol>
<li>Abrir <code>agent.html?url=&lt;endereço&gt;&amp;text=1&amp;guard=1</code> da extensão.</li>
<li>Ler primeiro <code>httpStatus</code>, <code>warning</code> e <code>code</code>. Parar diante de um muro de consentimento (<code>consent_paywall</code>), uma página de login (<code>sensitive</code>), uma página de erro ou uma checagem anti-robô (aparece em <code>warning</code>).</li>
<li>Pegar <code>navigation.next</code>. Se estiver vazio, é a última página. Senão, abrir esse endereço do mesmo modo.</li>
<li>Guardar os endereços já lidos e parar numa repetição.</li>
<li>Esperar entre as páginas: a extensão não tem pausa mínima (a ferramenta tem <code>--pace</code>).</li>
</ol>

<h2>Teste próprio</h2>
<p>O arquivo que a loja do Firefox serve para a 2.73.0 (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 sem janela, 13 pequenas páginas de teste locais escritas para esta execução: quatro encadeadas com <code>rel="next"</code>, quatro com barra de páginas numerada, três com barra de intervalos, uma sem nenhum sinal e uma com campo de senha. Uma execução por caso; os segundos valem para a chamada inteira da ferramenta, incluindo a inicialização do navegador.</p>
{TABELLE}
<p>Todos os casos deram o resultado esperado de antemão. Uma barra de intervalos é informada com <code>nextFrom: "numbers"</code>, a mesma fonte de uma barra de páginas.</p>

<h2>Limites</h2>
<ul>
<li>Páginas de teste locais e uma execução cada: isto mostra o comportamento nas estruturas construídas, não na web.</li>
<li>Fora desta execução: <code>dismiss=1</code> num banner de consentimento real, sites públicos reais, Chrome (lá a página de agente exige uma tecla real), a captura em PDF e o arquivo de prova.</li>
<li>A ferramenta não é pública; a extensão não fornece códigos de saída nem o arquivo de prova.</li>
<li>Cada captura também busca uma âncora de tempo pública na rede drand, que vê o endereço IP e a hora.</li>
<li>Siga páginas só onde for permitido, num ritmo que o site tolere e dentro dos seus termos.</li>
</ul>
""",
    footer="Dados brutos: /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). As afirmações descrevem uma execução na data indicada. «Novo» significa novo em relação às versões anteriores da própria extensão; nada se afirma sobre outros produtos. Traduções além de inglês e alemão foram feitas com auxílio automático e não revisadas por falantes nativos. Correções enviadas pelo contato da página About são acolhidas e registradas aqui.",
)

T["ru"] = dict(
    title="Переход по страницам как агент: карта навигации, текстовый режим и коды выхода инструмента — проверено на файле магазина Firefox 2.73.0",
    short="Переход по страницам как агент: карта навигации и текстовый режим",
    desc="Что страница агента расширения возвращает для следующей страницы (ссылка, номера страниц, панель диапазонов), что добавляет только непубличный инструмент командной строки (коды выхода, файл доказательства) и собственный прогон из 11 случаев на файле магазина Firefox 2.73.0: 11 из 11 как ожидалось.",
    standfirst="Агенту, который должен прочитать список результатов, ветку или главу, нужны три вещи: адрес следующей страницы, причина остановиться и запись того, что прочитано. Эта заметка отделяет то, что делает расширение браузера, от того, что делает только наш инструмент командной строки, и показывает собственный тестовый прогон.",
    meta="Проверено 1 декабря 2026 на файле, который магазин Firefox отдаёт для 2.73.0 · локальные тестовые страницы, по одному прогону",
    figures=[("11 из 11", "случаев с ожидаемым результатом"), ("3", "пути к следующей странице: ссылка, номера страниц, панель диапазонов"), ("1,6 с", "повторный вызов при открытом Firefox")],
    kopf=("Случай", "Результат", "Секунды"),
    faelle=dict(chain="Цепочка ссылок, страница 1 из 4 (rel=next)", chain_last="Цепочка ссылок, последняя страница", numbers="Нумерованная панель страниц, страница 2 из 4", range="Панель диапазонов «1–50 | 51–100 | 101–150», первый диапазон", plain="Страница без признака продолжения", login="Страница входа (поле пароля)", missing="Несуществующая страница", local="Локальный адрес без ключа разрешения", parallel="Три страницы параллельно", sess1="Сессия: первый вызов", sess2="Сессия: повторный вызов"),
    body="""
<div class="box"><h3>Кто что делает</h3><p><strong>Расширение (страница агента <code>agent.html</code>, Firefox):</strong> текстовый режим <code>text=1</code> без PDF, результат с <code>navigation</code> (<code>next</code>, <code>prev</code>, <code>search</code>, <code>forms</code>; <code>nextFrom: "numbers"</code>, если следующая страница взята из панели страниц), заголовки, ссылки с ролью, <code>httpStatus</code>, <code>warning</code> и <code>code</code>, <code>dismiss=1</code> (отклоняет баннеры согласия, никогда не соглашается) и <code>guard=1</code> (отказывается от страниц входа и оплаты). <strong>Только непубличный инструмент командной строки:</strong> коды выхода (2 локальный адрес, 6 страница ошибки, 7 чувствительная страница), сообщение о барьере, <code>--follow</code>, <code>--set</code>, <code>--pace</code>, <code>--session</code> и файл доказательства <code>.snap.json</code> с SHA-256 файла PDF. Само расширение этот файл не пишет.</p></div>

<h2>Шаги для агента</h2>
<ol>
<li>Открыть <code>agent.html?url=&lt;адрес&gt;&amp;text=1&amp;guard=1</code> расширения.</li>
<li>Сначала прочитать <code>httpStatus</code>, <code>warning</code> и <code>code</code>. Остановиться у стены согласия (<code>consent_paywall</code>), страницы входа (<code>sensitive</code>), страницы ошибки или проверки на ботов (она видна в <code>warning</code>).</li>
<li>Взять <code>navigation.next</code>. Если пусто — это последняя страница. Иначе открыть этот адрес тем же способом.</li>
<li>Запоминать уже прочитанные адреса и остановиться при повторе.</li>
<li>Ждать между страницами: у расширения нет минимальной паузы (у инструмента есть <code>--pace</code>).</li>
</ol>

<h2>Собственный тестовый прогон</h2>
<p>Файл, который магазин Firefox отдаёт для 2.73.0 (SHA-256 <code>3854bc2f…18ac5</code>), Firefox 146.0.1 без окна, 13 маленьких локальных тестовых страниц, написанных для этого прогона: четыре связаны через <code>rel="next"</code>, четыре с нумерованной панелью страниц, три с панелью диапазонов, одна без признаков, одна с полем пароля. По одному прогону на случай; секунды относятся ко всему вызову инструмента, включая запуск браузера.</p>
{TABELLE}
<p>Каждый случай дал результат, ожидавшийся заранее. Панель диапазонов сообщается с <code>nextFrom: "numbers"</code>, тот же источник, что и у панели страниц.</p>

<h2>Ограничения</h2>
<ul>
<li>Локальные тестовые страницы и по одному прогону: это показывает поведение на построенных структурах, а не в вебе.</li>
<li>Не входит в этот прогон: <code>dismiss=1</code> на настоящем баннере согласия, настоящие публичные сайты, Chrome (там странице агента нужно реальное нажатие клавиши), захват PDF и файл доказательства.</li>
<li>Инструмент не публичен; расширение не даёт ни кодов выхода, ни файла доказательства.</li>
<li>Каждый захват также получает публичный якорь времени от сети drand, которая видит IP-адрес и время.</li>
<li>Переходите по страницам только там, где это разрешено, в темпе, который терпит сайт, и в рамках его условий.</li>
</ul>
""",
    footer="Исходные данные: /data/2026-12-01-follow-pages-agent-test.json (CC BY 4.0). Утверждения описывают один прогон в указанный день. «Новое» означает новое по сравнению с прежними версиями самого расширения; о других продуктах ничего не утверждается. Переводы, кроме английского и немецкого, выполнены с машинной помощью и не проверены носителями языка. Исправления через контакт на странице About принимаются и отмечаются здесь.",
)

T["ja"] = dict(
    title="エージェントとして続きのページをたどる:ナビゲーションマップ、テキストモード、ツールの終了コード — Firefox ストアのファイル 2.73.0 で検証",
    short="エージェントとして続きのページをたどる:ナビゲーションマップとテキストモード",
    desc="拡張機能のエージェントページが次のページについて返すもの(リンク、ページ番号、範囲バー)、非公開のコマンドラインツールだけが加えるもの(終了コード、証拠ファイル)、Firefox ストアのファイル 2.73.0 での独自の11ケースの実行:11件中11件が期待どおり。",
    standfirst="検索結果、スレッド、章を読むエージェントには3つのものが必要です:次のページのアドレス、止まる理由、読んだものの記録。このノートは、ブラウザー拡張機能が行うことと、私たちのコマンドラインツールだけが行うことを分け、独自のテスト実行を示します。",
    meta="2026年12月1日、Firefox ストアが 2.73.0 として配布するファイルで検証 · ローカルのテストページ、各1回の実行",
    figures=[("11件中11件", "期待どおりだったケース"), ("3", "次のページへの経路:リンク、ページ番号、範囲バー"), ("1.6 秒", "Firefox を開いたままの2回目の呼び出し")],
    kopf=("ケース", "結果", "秒"),
    faelle=dict(chain="リンクの連鎖、4ページ中1ページ目(rel=next)", chain_last="リンクの連鎖、最後のページ", numbers="番号付きページバー、4ページ中2ページ目", range="範囲バー「1–50 | 51–100 | 101–150」、最初の範囲", plain="続きの目印がまったくないページ", login="ログインページ(パスワード欄)", missing="存在しないページ", local="許可フラグなしのローカルアドレス", parallel="3ページを並行", sess1="セッション:最初の呼び出し", sess2="セッション:2回目の呼び出し"),
    body="""
<div class="box"><h3>誰が何をするか</h3><p><strong>拡張機能(エージェントページ <code>agent.html</code>、Firefox):</strong>PDF なしのテキストモード <code>text=1</code>、<code>navigation</code>(<code>next</code>、<code>prev</code>、<code>search</code>、<code>forms</code>。次のページがページバーに由来する場合は <code>nextFrom: "numbers"</code>)を含む結果、見出し、役割付きのリンク、<code>httpStatus</code>、<code>warning</code>、<code>code</code>、<code>dismiss=1</code>(同意バナーを拒否し、決して同意しない)、<code>guard=1</code>(ログインと支払いのページを拒否)。<strong>非公開のコマンドラインツールだけ:</strong>終了コード(2 ローカルアドレス、6 エラーページ、7 機微なページ)、障壁の通知、<code>--follow</code>、<code>--set</code>、<code>--pace</code>、<code>--session</code>、PDF ファイルの SHA-256 を持つ証拠ファイル <code>.snap.json</code>。拡張機能単体ではこのファイルを書きません。</p></div>

<h2>エージェントの手順</h2>
<ol>
<li>拡張機能の <code>agent.html?url=&lt;アドレス&gt;&amp;text=1&amp;guard=1</code> を開く。</li>
<li>まず <code>httpStatus</code>、<code>warning</code>、<code>code</code> を読む。同意の壁(<code>consent_paywall</code>)、ログインページ(<code>sensitive</code>)、エラーページ、ボット確認(<code>warning</code> に現れる)で止まる。</li>
<li><code>navigation.next</code> を取る。空なら最後のページ。そうでなければ、同じ方法でそのアドレスを開く。</li>
<li>すでに読んだアドレスを覚え、繰り返したら止まる。</li>
<li>ページの間は待つ:拡張機能には最小間隔がない(ツールには <code>--pace</code> がある)。</li>
</ol>

<h2>独自のテスト実行</h2>
<p>Firefox ストアが 2.73.0 として配布するファイル(SHA-256 <code>3854bc2f…18ac5</code>)、ウィンドウなしの Firefox 146.0.1、この実行のために書いた13個の小さなローカルテストページ:4つは <code>rel="next"</code> でつながり、4つは番号付きページバー、3つは範囲バー、1つは目印なし、1つはパスワード欄付き。ケースごとに1回の実行。秒数はブラウザーの起動を含むツール呼び出し全体のものです。</p>
{TABELLE}
<p>どのケースも事前に期待した結果になりました。範囲バーは、ページバーと同じ由来の <code>nextFrom: "numbers"</code> で報告されます。</p>

<h2>限界</h2>
<ul>
<li>ローカルのテストページで各1回:これは作った構造での動作を示すもので、ウェブ上での動作ではありません。</li>
<li>この実行に含まれないもの:実際の同意バナーでの <code>dismiss=1</code>、実際の公開サイト、Chrome(そこではエージェントページに実際のキー入力が必要)、PDF の取得と証拠ファイル。</li>
<li>ツールは非公開で、拡張機能は終了コードも証拠ファイルも提供しません。</li>
<li>各取得は公開の時刻アンカーを drand ネットワークから取得し、そのネットワークには IP アドレスと時刻が見えます。</li>
<li>許可されている場所でのみ、サイトが耐えられる速さで、その利用条件の範囲内で続きのページをたどってください。</li>
</ul>
""",
    footer="生データ:/data/2026-12-01-follow-pages-agent-test.json(CC BY 4.0)。記述は上記の日付の1回の実行についてです。「新しい」とは拡張機能自身の過去の版と比べて新しいという意味で、他の製品については何も述べません。英語とドイツ語以外の翻訳は機械の支援によるもので、ネイティブスピーカーの確認は受けていません。About ページの連絡先から寄せられた訂正は反映し、ここに記録します。",
)

T["zh-CN"] = dict(
    title="以智能体身份跟随后续页面:导航图、文本模式与工具退出码——在 Firefox 商店文件 2.73.0 上测试",
    short="以智能体身份跟随后续页面:导航图与文本模式",
    desc="扩展的智能体页面为下一页返回什么(链接、页码、区间栏),只有未公开的命令行工具才增加什么(退出码、证据文件),以及在 Firefox 商店文件 2.73.0 上对 11 个用例的自行运行:11 个中 11 个符合预期。",
    standfirst="需要读取搜索结果、主题帖或章节的智能体需要三样东西:下一页的地址、停下来的理由,以及所读内容的记录。本文把浏览器扩展所做的事与只有我们的命令行工具才做的事分开,并展示一次自行测试。",
    meta="2026 年 12 月 1 日在 Firefox 商店为 2.73.0 分发的文件上测试 · 本地测试页,各运行一次",
    figures=[("11/11", "个用例结果符合预期"), ("3", "种找到下一页的方式:链接、页码、区间栏"), ("1.6 秒", "保持 Firefox 打开时的后续调用")],
    kopf=("用例", "结果", "秒"),
    faelle=dict(chain="链接链,第 1 页(共 4 页,rel=next)", chain_last="链接链,最后一页", numbers="带编号的页码栏,第 2 页(共 4 页)", range="区间栏“1–50 | 51–100 | 101–150”,第一个区间", plain="没有任何后续标记的页面", login="登录页(密码框)", missing="不存在的页面", local="不带许可开关的本地地址", parallel="三个页面并行", sess1="会话:第一次调用", sess2="会话:后续调用"),
    body="""
<div class="box"><h3>谁做什么</h3><p><strong>扩展(智能体页面 <code>agent.html</code>,Firefox):</strong>不生成 PDF 的文本模式 <code>text=1</code>,带有 <code>navigation</code> 的结果(<code>next</code>、<code>prev</code>、<code>search</code>、<code>forms</code>;当下一页来自页码栏时为 <code>nextFrom: "numbers"</code>),标题、带角色的链接、<code>httpStatus</code>、<code>warning</code> 和 <code>code</code>,<code>dismiss=1</code>(拒绝同意横幅,从不同意)以及 <code>guard=1</code>(拒绝登录和付款页面)。<strong>只有未公开的命令行工具:</strong>退出码(2 本地地址,6 错误页,7 敏感页),障碍提示,<code>--follow</code>、<code>--set</code>、<code>--pace</code>、<code>--session</code>,以及带有 PDF 文件 SHA-256 的证据文件 <code>.snap.json</code>。扩展本身不会写这个文件。</p></div>

<h2>智能体的步骤</h2>
<ol>
<li>打开扩展的 <code>agent.html?url=&lt;地址&gt;&amp;text=1&amp;guard=1</code>。</li>
<li>先读 <code>httpStatus</code>、<code>warning</code> 和 <code>code</code>。遇到同意墙(<code>consent_paywall</code>)、登录页(<code>sensitive</code>)、错误页或机器人检查(出现在 <code>warning</code> 中)就停下。</li>
<li>取 <code>navigation.next</code>。为空则是最后一页;否则用同样的方式打开该地址。</li>
<li>记住已读过的地址,遇到重复就停下。</li>
<li>页面之间要等待:扩展没有最小间隔(工具有 <code>--pace</code>)。</li>
</ol>

<h2>自行测试</h2>
<p>Firefox 商店为 2.73.0 分发的文件(SHA-256 <code>3854bc2f…18ac5</code>),无窗口的 Firefox 146.0.1,为这次运行编写的 13 个小型本地测试页:四个通过 <code>rel="next"</code> 相连,四个带编号页码栏,三个带区间栏,一个没有任何标记,一个带密码框。每个用例运行一次;秒数是包含浏览器启动在内的整个工具调用的用时。</p>
{TABELLE}
<p>每个用例都得到了事先预期的结果。区间栏以 <code>nextFrom: "numbers"</code> 报告,与页码栏来源相同。</p>

<h2>局限</h2>
<ul>
<li>本地测试页,每个运行一次:这说明的是在所构建结构上的行为,而不是网络上的行为。</li>
<li>不属于这次运行:在真实同意横幅上使用 <code>dismiss=1</code>、真实的公开网站、Chrome(那里智能体页面需要真实按键)、PDF 截取和证据文件。</li>
<li>该工具未公开;扩展不提供退出码,也不提供证据文件。</li>
<li>每次截取还会从 drand 网络获取公开的时间锚,该网络能看到 IP 地址和时间。</li>
<li>只在被允许的地方跟随页面,速度要在网站可承受范围内,并遵守其使用条款。</li>
</ul>
""",
    footer="原始数据:/data/2026-12-01-follow-pages-agent-test.json(CC BY 4.0)。这些陈述描述的是所注日期的一次运行。“新”指相对于扩展自身早期版本而言;对其他产品不作任何陈述。英语和德语以外的译文借助机器翻译完成,未经母语者审校。通过 About 页面联系方式提出的更正会被采纳并在此注明。",
)
