"""Texts of the box "Today: version X in Firefox and Chrome" (nine languages), written 5 December 2026.

Used by stand_heute.py. Every figure carries its date and the version it was measured on; sources:
  86 of 86, 13 of 13, 11 of 11  -> texte_geprueft.py / data/2026-12-01-store-file-agent-tasks.json,
                                   data/2026-12-01-follow-pages-agent-test.json
  Alt+Shift+J / M, 20 pages     -> how-to/save-a-hit-list-page-by-page/, store manifests 2.73.0 (Firefox and Chrome)
  list-dom since 2.71.0         -> data/2026-12-01-version-history-2-16-to-2-73.json
When a store delivers a new version: change VERSION / the "new" lines here, then  python3 stand_heute.py --anwenden
"""

VERSION = "2.73.0"
AMO = "https://addons.mozilla.org/firefox/addon/full_page_pdf_snap_webpagesave/"
CWS = "https://chromewebstore.google.com/detail/ekjbgcdhpgijhbepkagefnkdbdfjpehn"

# voll: hub and tool pages.  kurz: older notes, measurements and how-tos.
# {v} version · {amo} {cws} store links · <kbd>/<code>/<a> are kept as markup
T = {
 "en": dict(
  h="Today: version {v} in Firefox and Chrome",
  lead="Save a whole web page as one PDF, with its address and the retrieval date, from the toolbar, the right-click menu or Alt+Shift+Y. No charge, no account, no analytics.",
  ff="Add to Firefox", ch="Add to Chrome", ag="For AI agents",
  neu_h="New in 2.73",
  neu=['<kbd>Alt+Shift+J</kbd> saves the page and opens the next one; <kbd>Alt+Shift+M</kbd> saves a series of up to 20 pages (default 5). Tested in Firefox; in Chrome a series saves one page (the extension has no access to all websites there), and Alt+Shift+J is not tested in Chrome. <a href="/how-to/save-a-hit-list-page-by-page/">How to</a>',
       'For agents: products are read from visible lists when a page has no structured data, marked <code>list-dom</code> (since 2.71.0).'],
  mess='Measured: <span class="ok">✓ 86 of 86</span> hostile test pages (Firefox 2.73.0, 27 Nov 2026) · <span class="ok">✓ 11 of 11</span> follow-page cases (Firefox store file 2.73.0, 1 Dec 2026) · <span class="ok">✓ 13 of 13</span> agent tasks on public pages (Firefox store file 2.70.0, 26 Nov 2026). <a href="/tools/full-page-pdf-snap/#getestet">What was tested and what was not</a>',
  grenze="Limits: pages that keep growing end at 40,000 px and are reported as cut off; every capture fetches one public time anchor from the drand network, which sees the IP address and the time; the Chrome store file 2.73.0 and Firefox for Android are not tested yet.",
  kurz='<strong>Today:</strong> Full Page PDF Snap {v} in Firefox and Chrome. New: <kbd>Alt+Shift+J</kbd> saves a page and opens the next one, <kbd>Alt+Shift+M</kbd> saves a series (tested in Firefox).',
  kurz_n='Unless stated otherwise, the figures on this page were measured on the date given here, not with {v}. Current versions: <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "de": dict(
  h="Stand heute: Version {v} in Firefox und Chrome",
  lead="Eine ganze Webseite als ein PDF sichern, mit Adresse und Abrufdatum, über die Symbolleiste, das Kontextmenü oder Alt+Umschalt+Y. Ohne Kosten, ohne Konto, ohne Analyse.",
  ff="Zu Firefox hinzufügen", ch="Zu Chrome hinzufügen", ag="Für KI-Agenten",
  neu_h="Neu in 2.73",
  neu=['<kbd>Alt+Umschalt+J</kbd> sichert die Seite und öffnet die nächste; <kbd>Alt+Umschalt+M</kbd> sichert eine Serie von bis zu 20 Seiten (Standard 5). In Firefox getestet; in Chrome sichert eine Serie nur eine Seite (dort fehlt der Zugriff auf alle Websites), und Alt+Umschalt+J ist in Chrome nicht getestet. <a href="/how-to/save-a-hit-list-page-by-page/">Anleitung</a>',
       'Für Agenten: Hat eine Seite keine strukturierten Daten, werden Produkte aus sichtbaren Listen gelesen, gekennzeichnet mit <code>list-dom</code> (seit 2.71.0).'],
  mess='Gemessen: <span class="ok">✓ 86 von 86</span> feindliche Testseiten (Firefox 2.73.0, 27.11.2026) · <span class="ok">✓ 11 von 11</span> Folgeseiten-Fälle (Firefox-Store-Datei 2.73.0, 1.12.2026) · <span class="ok">✓ 13 von 13</span> Agenten-Aufgaben auf öffentlichen Seiten (Firefox-Store-Datei 2.70.0, 26.11.2026). <a href="/tools/full-page-pdf-snap/#getestet">Was getestet wurde und was nicht</a>',
  grenze="Grenzen: Seiten, die immer weiter wachsen, enden bei 40.000 px und werden als abgeschnitten gemeldet; jede Aufnahme holt einen öffentlichen Zeitanker aus dem drand-Netz, das IP-Adresse und Uhrzeit sieht; die Chrome-Store-Datei 2.73.0 und Firefox für Android sind noch nicht getestet.",
  kurz='<strong>Stand heute:</strong> Full Page PDF Snap {v} in Firefox und Chrome. Neu: <kbd>Alt+Umschalt+J</kbd> sichert eine Seite und öffnet die nächste, <kbd>Alt+Umschalt+M</kbd> sichert eine Serie (in Firefox getestet).',
  kurz_n='Soweit nicht anders angegeben, wurden die Zahlen auf dieser Seite am hier genannten Datum gemessen, nicht mit {v}. Aktuelle Versionen: <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "es": dict(
  h="Hoy: versión {v} en Firefox y Chrome",
  lead="Guarda una página web entera como un solo PDF, con su dirección y la fecha de consulta, desde la barra de herramientas, el menú contextual o Alt+Mayús+Y. Sin coste, sin cuenta, sin analítica.",
  ff="Añadir a Firefox", ch="Añadir a Chrome", ag="Para agentes de IA",
  neu_h="Novedades de 2.73",
  neu=['<kbd>Alt+Mayús+J</kbd> guarda la página y abre la siguiente; <kbd>Alt+Mayús+M</kbd> guarda una serie de hasta 20 páginas (5 por defecto). Probado en Firefox; en Chrome una serie guarda una sola página (allí la extensión no tiene acceso a todos los sitios) y Alt+Mayús+J no se ha probado en Chrome. <a href="/how-to/save-a-hit-list-page-by-page/">Guía</a>',
       'Para agentes: si una página no tiene datos estructurados, los productos se leen de listas visibles, marcados con <code>list-dom</code> (desde 2.71.0).'],
  mess='Medido: <span class="ok">✓ 86 de 86</span> páginas de prueba hostiles (Firefox 2.73.0, 27 nov 2026) · <span class="ok">✓ 11 de 11</span> casos de páginas siguientes (archivo de la tienda de Firefox 2.73.0, 1 dic 2026) · <span class="ok">✓ 13 de 13</span> tareas de agente en páginas públicas (archivo de la tienda de Firefox 2.70.0, 26 nov 2026). <a href="/tools/full-page-pdf-snap/#getestet">Qué se probó y qué no</a>',
  grenze="Límites: las páginas que no dejan de crecer terminan en 40.000 px y se marcan como cortadas; cada captura obtiene un ancla de tiempo pública de la red drand, que ve la dirección IP y la hora; el archivo de la tienda de Chrome 2.73.0 y Firefox para Android aún no se han probado.",
  kurz='<strong>Hoy:</strong> Full Page PDF Snap {v} en Firefox y Chrome. Novedad: <kbd>Alt+Mayús+J</kbd> guarda una página y abre la siguiente, <kbd>Alt+Mayús+M</kbd> guarda una serie (probado en Firefox).',
  kurz_n='Salvo indicación contraria, las cifras de esta página se midieron en la fecha indicada aquí, no con {v}. Versiones actuales: <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "fr": dict(
  h="Aujourd’hui : version {v} dans Firefox et Chrome",
  lead="Enregistrez une page web entière en un seul PDF, avec son adresse et la date de consultation, depuis la barre d’outils, le menu contextuel ou Alt+Maj+Y. Sans frais, sans compte, sans statistiques.",
  ff="Ajouter à Firefox", ch="Ajouter à Chrome", ag="Pour les agents IA",
  neu_h="Nouveau dans 2.73",
  neu=['<kbd>Alt+Maj+J</kbd> enregistre la page et ouvre la suivante ; <kbd>Alt+Maj+M</kbd> enregistre une série de 20 pages au plus (5 par défaut). Testé dans Firefox ; dans Chrome, une série n’enregistre qu’une page (l’extension n’y a pas accès à tous les sites) et Alt+Maj+J n’y est pas testé. <a href="/how-to/save-a-hit-list-page-by-page/">Mode d’emploi</a>',
       'Pour les agents : quand une page n’a pas de données structurées, les produits sont lus dans les listes visibles, marqués <code>list-dom</code> (depuis 2.71.0).'],
  mess='Mesuré : <span class="ok">✓ 86 sur 86</span> pages de test hostiles (Firefox 2.73.0, 27 nov. 2026) · <span class="ok">✓ 11 sur 11</span> cas de pages suivantes (fichier du store Firefox 2.73.0, 1er déc. 2026) · <span class="ok">✓ 13 sur 13</span> tâches d’agent sur des pages publiques (fichier du store Firefox 2.70.0, 26 nov. 2026). <a href="/tools/full-page-pdf-snap/#getestet">Ce qui a été testé et ce qui ne l’a pas été</a>',
  grenze="Limites : les pages qui ne cessent de s’allonger s’arrêtent à 40 000 px et sont signalées comme coupées ; chaque capture récupère une ancre temporelle publique auprès du réseau drand, qui voit l’adresse IP et l’heure ; le fichier du store Chrome 2.73.0 et Firefox pour Android ne sont pas encore testés.",
  kurz='<strong>Aujourd’hui :</strong> Full Page PDF Snap {v} dans Firefox et Chrome. Nouveau : <kbd>Alt+Maj+J</kbd> enregistre une page et ouvre la suivante, <kbd>Alt+Maj+M</kbd> enregistre une série (testé dans Firefox).',
  kurz_n='Sauf mention contraire, les chiffres de cette page ont été mesurés à la date indiquée ici, pas avec {v}. Versions actuelles : <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "it": dict(
  h="Oggi: versione {v} in Firefox e Chrome",
  lead="Salva un’intera pagina web come un unico PDF, con il suo indirizzo e la data di consultazione, dalla barra degli strumenti, dal menu contestuale o con Alt+Maiusc+Y. Senza costi, senza account, senza analisi.",
  ff="Aggiungi a Firefox", ch="Aggiungi a Chrome", ag="Per agenti IA",
  neu_h="Novità della 2.73",
  neu=['<kbd>Alt+Maiusc+J</kbd> salva la pagina e apre la successiva; <kbd>Alt+Maiusc+M</kbd> salva una serie fino a 20 pagine (5 di default). Testato in Firefox; in Chrome una serie salva una sola pagina (lì l’estensione non ha accesso a tutti i siti) e Alt+Maiusc+J non è testato in Chrome. <a href="/how-to/save-a-hit-list-page-by-page/">Guida</a>',
       'Per gli agenti: se una pagina non ha dati strutturati, i prodotti vengono letti dagli elenchi visibili, contrassegnati con <code>list-dom</code> (dalla 2.71.0).'],
  mess='Misurato: <span class="ok">✓ 86 su 86</span> pagine di test ostili (Firefox 2.73.0, 27 nov 2026) · <span class="ok">✓ 11 su 11</span> casi di pagine successive (file dello store Firefox 2.73.0, 1° dic 2026) · <span class="ok">✓ 13 su 13</span> compiti agente su pagine pubbliche (file dello store Firefox 2.70.0, 26 nov 2026). <a href="/tools/full-page-pdf-snap/#getestet">Cosa è stato testato e cosa no</a>',
  grenze="Limiti: le pagine che continuano a crescere si fermano a 40.000 px e vengono segnalate come tagliate; ogni acquisizione recupera un’ancora temporale pubblica dalla rete drand, che vede l’indirizzo IP e l’ora; il file dello store di Chrome 2.73.0 e Firefox per Android non sono ancora testati.",
  kurz='<strong>Oggi:</strong> Full Page PDF Snap {v} in Firefox e Chrome. Novità: <kbd>Alt+Maiusc+J</kbd> salva una pagina e apre la successiva, <kbd>Alt+Maiusc+M</kbd> salva una serie (testato in Firefox).',
  kurz_n='Salvo diversa indicazione, i valori di questa pagina sono stati misurati alla data indicata qui, non con la {v}. Versioni attuali: <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "ja": dict(
  h="現在:Firefox と Chrome でバージョン {v}",
  lead="ウェブページ全体を、アドレスと取得日付きの1つの PDF として保存できます。ツールバー、右クリックメニュー、または Alt+Shift+Y から。料金不要、アカウント不要、解析なし。",
  ff="Firefox に追加", ch="Chrome に追加", ag="AI エージェント向け",
  neu_h="2.73 の新機能",
  neu=['<kbd>Alt+Shift+J</kbd> でページを保存して次のページを開き、<kbd>Alt+Shift+M</kbd> で最大 20 ページ(既定 5)を続けて保存します。Firefox で確認済み。Chrome では拡張機能がすべてのサイトにアクセスできないため、連続保存は1ページだけになります。Chrome での Alt+Shift+J は未テストです。<a href="/how-to/save-a-hit-list-page-by-page/">使い方</a>',
       'エージェント向け:構造化データのないページでは、表示されているリストから商品を読み取り、<code>list-dom</code> と表示します(2.71.0 から)。'],
  mess='測定結果:<span class="ok">✓ 86 / 86</span> 敵対的テストページ(Firefox 2.73.0、2026年11月27日) · <span class="ok">✓ 11 / 11</span> 続きのページのケース(Firefox ストアファイル 2.73.0、2026年12月1日) · <span class="ok">✓ 13 / 13</span> 公開ページでのエージェントタスク(Firefox ストアファイル 2.70.0、2026年11月26日)。<a href="/tools/full-page-pdf-snap/#getestet">テストしたこと・していないこと</a>',
  grenze="制限:伸び続けるページは 40,000 px で終わり、途中で切れたと報告されます。各キャプチャは drand ネットワークから公開タイムアンカーを1回取得し、そのサービスには IP アドレスと時刻が見えます。Chrome のストアファイル 2.73.0 と Android 版 Firefox はまだテストしていません。",
  kurz='<strong>現在:</strong>Full Page PDF Snap {v} が Firefox と Chrome で利用できます。新機能:<kbd>Alt+Shift+J</kbd> でページを保存して次を開き、<kbd>Alt+Shift+M</kbd> で連続保存(Firefox で確認済み)。',
  kurz_n='特に記載のない限り、このページの数値はここに記した日付に測定したもので、{v} によるものではありません。現在のバージョン:<a href="/.well-known/extension-versions.json">extension-versions.json</a>。'),
 "pt-BR": dict(
  h="Hoje: versão {v} no Firefox e no Chrome",
  lead="Salve uma página web inteira como um único PDF, com o endereço e a data de acesso, pela barra de ferramentas, pelo menu de contexto ou com Alt+Shift+Y. Sem custo, sem conta, sem análise.",
  ff="Adicionar ao Firefox", ch="Adicionar ao Chrome", ag="Para agentes de IA",
  neu_h="Novo na 2.73",
  neu=['<kbd>Alt+Shift+J</kbd> salva a página e abre a próxima; <kbd>Alt+Shift+M</kbd> salva uma série de até 20 páginas (padrão 5). Testado no Firefox; no Chrome uma série salva só uma página (lá a extensão não tem acesso a todos os sites), e Alt+Shift+J não foi testado no Chrome. <a href="/how-to/save-a-hit-list-page-by-page/">Como fazer</a>',
       'Para agentes: quando uma página não tem dados estruturados, os produtos são lidos de listas visíveis, marcados com <code>list-dom</code> (desde a 2.71.0).'],
  mess='Medido: <span class="ok">✓ 86 de 86</span> páginas de teste hostis (Firefox 2.73.0, 27 nov 2026) · <span class="ok">✓ 11 de 11</span> casos de páginas seguintes (arquivo da loja do Firefox 2.73.0, 1º dez 2026) · <span class="ok">✓ 13 de 13</span> tarefas de agente em páginas públicas (arquivo da loja do Firefox 2.70.0, 26 nov 2026). <a href="/tools/full-page-pdf-snap/#getestet">O que foi testado e o que não foi</a>',
  grenze="Limites: páginas que não param de crescer terminam em 40.000 px e são indicadas como cortadas; cada captura busca uma âncora de tempo pública na rede drand, que vê o endereço IP e o horário; o arquivo da loja do Chrome 2.73.0 e o Firefox para Android ainda não foram testados.",
  kurz='<strong>Hoje:</strong> Full Page PDF Snap {v} no Firefox e no Chrome. Novo: <kbd>Alt+Shift+J</kbd> salva uma página e abre a próxima, <kbd>Alt+Shift+M</kbd> salva uma série (testado no Firefox).',
  kurz_n='Salvo indicação em contrário, os números desta página foram medidos na data indicada aqui, não com a {v}. Versões atuais: <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "ru": dict(
  h="Сейчас: версия {v} в Firefox и Chrome",
  lead="Сохраните веб-страницу целиком в один PDF — с её адресом и датой обращения — через панель инструментов, контекстное меню или Alt+Shift+Y. Без оплаты, без учётной записи, без аналитики.",
  ff="Добавить в Firefox", ch="Добавить в Chrome", ag="Для ИИ-агентов",
  neu_h="Новое в 2.73",
  neu=['<kbd>Alt+Shift+J</kbd> сохраняет страницу и открывает следующую; <kbd>Alt+Shift+M</kbd> сохраняет серию до 20 страниц (по умолчанию 5). Проверено в Firefox; в Chrome серия сохраняет только одну страницу (там у расширения нет доступа ко всем сайтам), Alt+Shift+J в Chrome не проверялось. <a href="/how-to/save-a-hit-list-page-by-page/">Инструкция</a>',
       'Для агентов: если на странице нет структурированных данных, товары считываются из видимых списков с пометкой <code>list-dom</code> (с 2.71.0).'],
  mess='Измерено: <span class="ok">✓ 86 из 86</span> враждебных тестовых страниц (Firefox 2.73.0, 27 ноя 2026) · <span class="ok">✓ 11 из 11</span> случаев следующих страниц (файл магазина Firefox 2.73.0, 1 дек 2026) · <span class="ok">✓ 13 из 13</span> задач агента на публичных страницах (файл магазина Firefox 2.70.0, 26 ноя 2026). <a href="/tools/full-page-pdf-snap/#getestet">Что проверено, а что нет</a>',
  grenze="Ограничения: страницы, которые растут без конца, обрываются на 40 000 px и помечаются как обрезанные; каждый снимок запрашивает публичную метку времени в сети drand, которая видит IP-адрес и время; файл магазина Chrome 2.73.0 и Firefox для Android ещё не проверялись.",
  kurz='<strong>Сейчас:</strong> Full Page PDF Snap {v} в Firefox и Chrome. Новое: <kbd>Alt+Shift+J</kbd> сохраняет страницу и открывает следующую, <kbd>Alt+Shift+M</kbd> сохраняет серию (проверено в Firefox).',
  kurz_n='Если не указано иное, цифры на этой странице измерены в указанную здесь дату, а не с версией {v}. Текущие версии: <a href="/.well-known/extension-versions.json">extension-versions.json</a>.'),
 "zh-CN": dict(
  h="当前:Firefox 和 Chrome 均为 {v} 版",
  lead="把整个网页保存为一个 PDF,附带网址和访问日期;可通过工具栏、右键菜单或 Alt+Shift+Y 操作。不收费,无需账户,无统计分析。",
  ff="添加到 Firefox", ch="添加到 Chrome", ag="面向 AI 智能体",
  neu_h="2.73 新功能",
  neu=['<kbd>Alt+Shift+J</kbd> 保存当前页并打开下一页;<kbd>Alt+Shift+M</kbd> 连续保存最多 20 页(默认 5 页)。已在 Firefox 中测试;在 Chrome 中扩展无权访问所有网站,系列只保存一页,Alt+Shift+J 在 Chrome 中尚未测试。<a href="/how-to/save-a-hit-list-page-by-page/">使用方法</a>',
       '面向智能体:页面没有结构化数据时,从可见列表中读取商品,并标记为 <code>list-dom</code>(自 2.71.0 起)。'],
  mess='实测:<span class="ok">✓ 86/86</span> 个恶意测试页面(Firefox 2.73.0,2026 年 11 月 27 日) · <span class="ok">✓ 11/11</span> 个后续页面用例(Firefox 商店文件 2.73.0,2026 年 12 月 1 日) · <span class="ok">✓ 13/13</span> 项公开页面上的智能体任务(Firefox 商店文件 2.70.0,2026 年 11 月 26 日)。<a href="/tools/full-page-pdf-snap/#getestet">测试了什么、没有测试什么</a>',
  grenze="限制:不断变长的页面在 40,000 px 处截止,并提示已被截断;每次截取都会从 drand 网络获取一个公开时间锚,该服务能看到 IP 地址和时间;Chrome 商店文件 2.73.0 和 Android 版 Firefox 尚未测试。",
  kurz='<strong>当前:</strong>Full Page PDF Snap {v} 已用于 Firefox 和 Chrome。新功能:<kbd>Alt+Shift+J</kbd> 保存一页并打开下一页,<kbd>Alt+Shift+M</kbd> 连续保存(已在 Firefox 中测试)。',
  kurz_n='除非另有说明,本页数据均在此处所注日期测得,而非使用 {v}。当前版本:<a href="/.well-known/extension-versions.json">extension-versions.json</a>。'),
}
