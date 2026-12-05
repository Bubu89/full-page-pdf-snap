# -*- coding: utf-8 -*-
"""Block "Tested with (as of 1 December 2026)": nine languages, only rows backed by raw data on the site.
Rows: (who, for, tested, [links]). Links point at raw data files. Not an assurance: see footer text."""
D = "/data/"
LINKS = {
 "acc": D + "2026-12-01-store-file-agent-tasks.json", "fol": D + "2026-12-01-follow-pages-agent-test.json",
 "chr": D + "2026-12-01-chromium-alt-shift-shortcuts.json", "mcp": D + "2026-09-07-mcp-source-capture.json",
 "rl": D + "2026-08-04-reading-list-to-bibliography-nach-ableitung.json", "and": D + "2026-08-02-android-capture-extensions.json",
}
ROWS = [  # keys of links per row
 ["acc"], ["acc", "fol"], ["acc", "chr"], ["mcp", "rl"], [], ["and"], [],
]
T = {}
T["en"] = dict(h="Tested with (as of 1 December 2026)", intro="Every line below rests on a test whose raw data are linked. Only what was run is stated.",
 th=("Who", "For what", "Tested with"),
 rows=[("People, Firefox desktop", "Saving whole pages as PDF, keyboard shortcuts", "Firefox 2.73.0, acceptance suites on the built package, 27 Nov 2026: hostile pages 86/86, agent page 10/10, shortcut 3/3, command-line wrapper 63/63. Apart from signature files, the store file matches the package (checked 1 Dec 2026)."),
 ("Agents, agent page agent.html (Firefox)", "13 tasks on public pages, evidence PDF", "13 of 13 on the store file 2.70.0, 26 Nov 2026; not re-run on 2.73.0. Following pages: 11 of 11 cases on the store file 2.73.0, local test pages, 1 Dec 2026, driven by the command-line wrapper."),
 ("People, Chrome (store: 2.73.0)", "Saving pages by key press", "Built package 2.70.0, 26 Nov 2026: hostile pages 34/34, key press and status page 5/5. Alt+Shift+letter shortcuts: assignment identical in 3 of 3 runs, 1 Dec 2026. Store file 2.73.0 (served as of 5 Dec 2026) not tested yet."),
 ("Agents, MCP server", "Turning addresses into citations (RIS)", "Server 1.29.0 with 12 tools (read from the live server, 1 Dec 2026). Source capture: 4 of 4 cases, 23 of 23 checks (7 Sep 2026, earlier version). Reading list: 14 of 20 sources as complete records (4 Aug 2026). The raw data do not name the clients used."),
 ("Students, researchers, journalism and research, archive and invoices", "Use cases derived from the functions", "Not tested on these groups. Only the reading-list run above bears on bibliographies."),
 ("Firefox for Android", "Saving pages", "Not tested on a device. The survey of 2 Aug 2026 lists declarations only."),
 ("Safari, Edge, Chrome store file 2.73.0, named AI agent products", "—", "Not tested.")],
 foot="A test result is not an assurance for other pages or versions. Limits and open points: further down on the tool page.", more="Raw data", kurz="Tested with (as of 1 December 2026): Firefox 2.73.0 acceptance suites, 13 of 13 agent tasks on the store file 2.70.0, 11 of 11 follow-page cases on 2.73.0 — a test result is not an assurance for other pages or versions.")
T["de"] = dict(h="Getestet mit (Stand 1. Dezember 2026)", intro="Jede Zeile beruht auf einem Test, dessen Rohdaten verlinkt sind. Genannt wird nur, was ausgeführt wurde.",
 th=("Wer", "Wofür", "Getestet mit"),
 rows=[("Menschen, Firefox am Desktop", "Ganze Seiten als PDF sichern, Tastenkürzel", "Firefox 2.73.0, Abnahme-Suiten am gebauten Paket, 27.11.2026: feindliche Seiten 86/86, Agenten-Seite 10/10, Tastenkürzel 3/3, Befehlszeilenwerkzeug 63/63. Bis auf Signaturdateien entspricht die Store-Datei dem Paket (geprüft 1.12.2026)."),
 ("Agenten, Agenten-Seite agent.html (Firefox)", "13 Aufgaben auf öffentlichen Seiten, Beleg-PDF", "13 von 13 an der Store-Datei 2.70.0, 26.11.2026; an 2.73.0 nicht erneut gelaufen. Folgeseiten: 11 von 11 Fällen an der Store-Datei 2.73.0, lokale Testseiten, 1.12.2026, angesteuert über das Befehlszeilenwerkzeug."),
 ("Menschen, Chrome (Store: 2.73.0)", "Seiten per Tastendruck sichern", "Gebautes Paket 2.70.0, 26.11.2026: feindliche Seiten 34/34, Tastendruck und Statusseite 5/5. Alt+Shift+Buchstabe: Belegung in 3 von 3 Läufen gleich, 1.12.2026. Store-Datei 2.73.0 (ausgeliefert, Stand 5.12.2026) noch nicht getestet."),
 ("Agenten, MCP-Server", "Adressen in Zitationen (RIS) umwandeln", "Server 1.29.0 mit 12 Werkzeugen (am Live-Server gelesen, 1.12.2026). Quellensicherung: 4 von 4 Fällen, 23 von 23 Prüfungen (7.9.2026, frühere Fassung). Leseliste: 14 von 20 Quellen als vollständige Nachweise (4.8.2026). Welche Clients genutzt wurden, nennen die Rohdaten nicht."),
 ("Studierende, Forschende, Journalismus und Recherche, Archiv und Rechnungen", "Anwendungsfälle aus den Funktionen", "An diesen Gruppen nicht getestet. Nur der Leselisten-Lauf oben betrifft Literaturverzeichnisse."),
 ("Firefox für Android", "Seiten sichern", "Nicht auf einem Gerät getestet. Die Erhebung vom 2.8.2026 listet nur Erklärungen."),
 ("Safari, Edge, Chrome-Store-Datei 2.73.0, namentlich genannte KI-Agenten-Produkte", "—", "Nicht getestet.")],
 foot="Ein Testergebnis ist keine Zusicherung für andere Seiten oder Versionen. Grenzen und offene Punkte: weiter unten auf der Werkzeugseite.", more="Rohdaten", kurz="Getestet mit (Stand 1. Dezember 2026): Abnahme-Suiten Firefox 2.73.0, 13 von 13 Agenten-Aufgaben an der Store-Datei 2.70.0, 11 von 11 Folgeseiten-Fälle an 2.73.0 — ein Testergebnis ist keine Zusicherung für andere Seiten oder Versionen.")

def _t(h, intro, th, rows, foot, more, kurz): return dict(h=h, intro=intro, th=th, rows=rows, foot=foot, more=more, kurz=kurz)

T["es"] = _t("Probado con (a 1 de diciembre de 2026)", "Cada línea se basa en una prueba cuyos datos brutos están enlazados. Solo se indica lo que se ejecutó.", ("Quién", "Para qué", "Probado con"),
 [("Personas, Firefox de escritorio", "Guardar páginas completas como PDF, atajos de teclado", "Firefox 2.73.0, suites de aceptación sobre el paquete compilado, 27 nov 2026: páginas hostiles 86/86, página de agente 10/10, atajo 3/3, herramienta de línea de comandos 63/63. Salvo los archivos de firma, el archivo de la tienda coincide con el paquete (comprobado el 1 dic 2026)."),
  ("Agentes, página de agente agent.html (Firefox)", "13 tareas en páginas públicas, PDF de prueba", "13 de 13 con el archivo de la tienda 2.70.0, 26 nov 2026; no repetido con 2.73.0. Páginas siguientes: 11 de 11 casos con el archivo de la tienda 2.73.0, páginas de prueba locales, 1 dic 2026, a través de la herramienta de línea de comandos."),
  ("Personas, Chrome (tienda: 2.73.0)", "Guardar páginas con una pulsación de tecla", "Paquete compilado 2.70.0, 26 nov 2026: páginas hostiles 34/34, pulsación y página de estado 5/5. Atajos Alt+Shift+letra: asignación idéntica en 3 de 3 ejecuciones, 1 dic 2026. Archivo de la tienda 2.73.0 (publicado, a 5 dic 2026) aún no probado."),
  ("Agentes, servidor MCP", "Convertir direcciones en citas (RIS)", "Servidor 1.29.0 con 12 herramientas (leído del servidor en vivo, 1 dic 2026). Captura de fuentes: 4 de 4 casos, 23 de 23 comprobaciones (7 sep 2026, versión anterior). Lista de lectura: 14 de 20 fuentes como registros completos (4 ago 2026). Los datos brutos no nombran los clientes usados."),
  ("Estudiantes, investigadores, periodismo e investigación, archivo y facturas", "Casos de uso derivados de las funciones", "No probado con estos grupos. Solo la ejecución de la lista de lectura de arriba afecta a las bibliografías."),
  ("Firefox para Android", "Guardar páginas", "No probado en un dispositivo. El estudio del 2 ago 2026 solo lista declaraciones."),
  ("Safari, Edge, archivo de Chrome 2.73.0, productos de agentes de IA con nombre", "—", "No probado.")],
 "Un resultado de prueba no es una garantía para otras páginas o versiones. Límites y puntos abiertos: más abajo en la página de la herramienta.", "Datos brutos",
 "Probado con (a 1 de diciembre de 2026): suites de aceptación de Firefox 2.73.0, 13 de 13 tareas de agente con el archivo de la tienda 2.70.0, 11 de 11 casos de páginas siguientes con 2.73.0; un resultado de prueba no es una garantía para otras páginas o versiones.")
T["fr"] = _t("Testé avec (au 1er décembre 2026)", "Chaque ligne repose sur un test dont les données brutes sont liées. Seul ce qui a été exécuté est indiqué.", ("Qui", "Pour quoi", "Testé avec"),
 [("Personnes, Firefox de bureau", "Enregistrer des pages entières en PDF, raccourcis clavier", "Firefox 2.73.0, suites d’acceptation sur le paquet construit, 27 nov. 2026 : pages hostiles 86/86, page agent 10/10, raccourci 3/3, outil en ligne de commande 63/63. Hors fichiers de signature, le fichier du store correspond au paquet (vérifié le 1er déc. 2026)."),
  ("Agents, page agent agent.html (Firefox)", "13 tâches sur des pages publiques, PDF de preuve", "13 sur 13 avec le fichier du store 2.70.0, 26 nov. 2026 ; non rejoué avec 2.73.0. Pages suivantes : 11 cas sur 11 avec le fichier du store 2.73.0, pages de test locales, 1er déc. 2026, pilotées par l’outil en ligne de commande."),
  ("Personnes, Chrome (store : 2.73.0)", "Enregistrer des pages par touche", "Paquet construit 2.70.0, 26 nov. 2026 : pages hostiles 34/34, touche et page d’état 5/5. Raccourcis Alt+Shift+lettre : attribution identique dans 3 exécutions sur 3, 1er déc. 2026. Fichier du store 2.73.0 (en ligne, au 5 déc. 2026) pas encore testé."),
  ("Agents, serveur MCP", "Transformer des adresses en citations (RIS)", "Serveur 1.29.0 avec 12 outils (lu sur le serveur en ligne, 1er déc. 2026). Saisie de sources : 4 cas sur 4, 23 contrôles sur 23 (7 sept. 2026, version antérieure). Liste de lecture : 14 sources sur 20 en notices complètes (4 août 2026). Les données brutes ne nomment pas les clients utilisés."),
  ("Étudiants, chercheurs, journalisme et recherche, archives et factures", "Cas d’usage déduits des fonctions", "Non testé auprès de ces groupes. Seule l’exécution de la liste de lecture ci-dessus concerne les bibliographies."),
  ("Firefox pour Android", "Enregistrer des pages", "Non testé sur un appareil. L’enquête du 2 août 2026 ne liste que des déclarations."),
  ("Safari, Edge, fichier Chrome 2.73.0, produits d’agents IA nommés", "—", "Non testé.")],
 "Un résultat de test n’est pas une garantie pour d’autres pages ou versions. Limites et points ouverts : plus bas sur la page de l’outil.", "Données brutes",
 "Testé avec (au 1er décembre 2026) : suites d’acceptation Firefox 2.73.0, 13 tâches d’agent sur 13 avec le fichier du store 2.70.0, 11 cas de pages suivantes sur 11 avec 2.73.0 ; un résultat de test n’est pas une garantie pour d’autres pages ou versions.")
T["it"] = _t("Testato con (al 1° dicembre 2026)", "Ogni riga si basa su un test i cui dati grezzi sono collegati. Si indica solo ciò che è stato eseguito.", ("Chi", "Per cosa", "Testato con"),
 [("Persone, Firefox desktop", "Salvare pagine intere come PDF, scorciatoie da tastiera", "Firefox 2.73.0, suite di accettazione sul pacchetto compilato, 27 nov 2026: pagine ostili 86/86, pagina agente 10/10, scorciatoia 3/3, strumento da riga di comando 63/63. Esclusi i file di firma, il file dello store corrisponde al pacchetto (verificato il 1° dic 2026)."),
  ("Agenti, pagina agente agent.html (Firefox)", "13 compiti su pagine pubbliche, PDF di prova", "13 su 13 con il file dello store 2.70.0, 26 nov 2026; non rieseguito con 2.73.0. Pagine successive: 11 casi su 11 con il file dello store 2.73.0, pagine di prova locali, 1° dic 2026, pilotate dallo strumento da riga di comando."),
  ("Persone, Chrome (store: 2.73.0)", "Salvare pagine con un tasto", "Pacchetto compilato 2.70.0, 26 nov 2026: pagine ostili 34/34, tasto e pagina di stato 5/5. Scorciatoie Alt+Shift+lettera: assegnazione identica in 3 esecuzioni su 3, 1° dic 2026. File dello store 2.73.0 (pubblicato, al 5 dic 2026) non ancora testato."),
  ("Agenti, server MCP", "Trasformare indirizzi in citazioni (RIS)", "Server 1.29.0 con 12 strumenti (letto dal server live, 1° dic 2026). Cattura delle fonti: 4 casi su 4, 23 controlli su 23 (7 set 2026, versione precedente). Lista di lettura: 14 fonti su 20 come record completi (4 ago 2026). I dati grezzi non nominano i client usati."),
  ("Studenti, ricercatori, giornalismo e ricerca, archivio e fatture", "Casi d’uso derivati dalle funzioni", "Non testato su questi gruppi. Solo l’esecuzione della lista di lettura qui sopra riguarda le bibliografie."),
  ("Firefox per Android", "Salvare pagine", "Non testato su un dispositivo. L’indagine del 2 ago 2026 elenca solo dichiarazioni."),
  ("Safari, Edge, file Chrome 2.73.0, prodotti di agenti IA nominati", "—", "Non testato.")],
 "Un risultato di test non è una garanzia per altre pagine o versioni. Limiti e punti aperti: più in basso nella pagina dello strumento.", "Dati grezzi",
 "Testato con (al 1° dicembre 2026): suite di accettazione di Firefox 2.73.0, 13 compiti agente su 13 con il file dello store 2.70.0, 11 casi di pagine successive su 11 con 2.73.0; un risultato di test non è una garanzia per altre pagine o versioni.")
T["pt-BR"] = _t("Testado com (em 1º de dezembro de 2026)", "Cada linha se baseia em um teste cujos dados brutos estão ligados. Só se informa o que foi executado.", ("Quem", "Para quê", "Testado com"),
 [("Pessoas, Firefox no computador", "Salvar páginas inteiras como PDF, atalhos de teclado", "Firefox 2.73.0, suítes de aceitação no pacote compilado, 27 nov 2026: páginas hostis 86/86, página de agente 10/10, atalho 3/3, ferramenta de linha de comando 63/63. Exceto os arquivos de assinatura, o arquivo da loja corresponde ao pacote (verificado em 1º dez 2026)."),
  ("Agentes, página de agente agent.html (Firefox)", "13 tarefas em páginas públicas, PDF de prova", "13 de 13 no arquivo da loja 2.70.0, 26 nov 2026; não repetido na 2.73.0. Páginas seguintes: 11 de 11 casos no arquivo da loja 2.73.0, páginas de teste locais, 1º dez 2026, conduzidos pela ferramenta de linha de comando."),
  ("Pessoas, Chrome (loja: 2.73.0)", "Salvar páginas com uma tecla", "Pacote compilado 2.70.0, 26 nov 2026: páginas hostis 34/34, tecla e página de status 5/5. Atalhos Alt+Shift+letra: atribuição idêntica em 3 de 3 execuções, 1º dez 2026. Arquivo da loja 2.73.0 (entregue, em 5 dez 2026) ainda não testado."),
  ("Agentes, servidor MCP", "Transformar endereços em citações (RIS)", "Servidor 1.29.0 com 12 ferramentas (lido do servidor ao vivo, 1º dez 2026). Captura de fontes: 4 de 4 casos, 23 de 23 verificações (7 set 2026, versão anterior). Lista de leitura: 14 de 20 fontes como registros completos (4 ago 2026). Os dados brutos não nomeiam os clientes usados."),
  ("Estudantes, pesquisadores, jornalismo e pesquisa, arquivo e faturas", "Casos de uso derivados das funções", "Não testado com esses grupos. Só a execução da lista de leitura acima diz respeito a bibliografias."),
  ("Firefox para Android", "Salvar páginas", "Não testado em um aparelho. O levantamento de 2 ago 2026 lista apenas declarações."),
  ("Safari, Edge, arquivo Chrome 2.73.0, produtos de agentes de IA nomeados", "—", "Não testado.")],
 "Um resultado de teste não é garantia para outras páginas ou versões. Limites e pontos em aberto: mais abaixo na página da ferramenta.", "Dados brutos",
 "Testado com (em 1º de dezembro de 2026): suítes de aceitação do Firefox 2.73.0, 13 de 13 tarefas de agente no arquivo da loja 2.70.0, 11 de 11 casos de páginas seguintes na 2.73.0; um resultado de teste não é garantia para outras páginas ou versões.")
T["ru"] = _t("Проверено с (по состоянию на 1 декабря 2026)", "Каждая строка опирается на тест, исходные данные которого приведены по ссылке. Указано только то, что выполнялось.", ("Кто", "Для чего", "Проверено с"),
 [("Люди, Firefox на компьютере", "Сохранение страниц целиком в PDF, горячие клавиши", "Firefox 2.73.0, приёмочные наборы на собранном пакете, 27 ноя 2026: враждебные страницы 86/86, страница агента 10/10, сочетание клавиш 3/3, инструмент командной строки 63/63. Кроме файлов подписи, файл магазина совпадает с пакетом (проверено 1 дек 2026)."),
  ("Агенты, страница агента agent.html (Firefox)", "13 задач на публичных страницах, PDF-подтверждение", "13 из 13 на файле магазина 2.70.0, 26 ноя 2026; на 2.73.0 не перезапускалось. Следующие страницы: 11 из 11 случаев на файле магазина 2.73.0, локальные тестовые страницы, 1 дек 2026, через инструмент командной строки."),
  ("Люди, Chrome (магазин: 2.73.0)", "Сохранение страниц нажатием клавиши", "Собранный пакет 2.70.0, 26 ноя 2026: враждебные страницы 34/34, нажатие и страница состояния 5/5. Сочетания Alt+Shift+буква: назначение одинаково в 3 из 3 запусков, 1 дек 2026. Файл магазина 2.73.0 (выпущен, по состоянию на 5 дек 2026) ещё не проверялся."),
  ("Агенты, MCP-сервер", "Превращение адресов в цитаты (RIS)", "Сервер 1.29.0, 12 инструментов (прочитано с рабочего сервера, 1 дек 2026). Сохранение источников: 4 из 4 случаев, 23 из 23 проверок (7 сен 2026, более ранняя версия). Список чтения: 14 из 20 источников как полные записи (4 авг 2026). Исходные данные не называют использованные клиенты."),
  ("Студенты, исследователи, журналистика и поиск, архив и счета", "Сценарии, выведенные из функций", "На этих группах не проверялось. К библиографиям относится только прогон списка чтения выше."),
  ("Firefox для Android", "Сохранение страниц", "На устройстве не проверялось. Обзор от 2 авг 2026 перечисляет только заявления."),
  ("Safari, Edge, файл Chrome 2.73.0, названные продукты ИИ-агентов", "—", "Не проверялось.")],
 "Результат теста не является гарантией для других страниц или версий. Ограничения и открытые вопросы: ниже на странице инструмента.", "Исходные данные",
 "Проверено с (по состоянию на 1 декабря 2026): приёмочные наборы Firefox 2.73.0, 13 из 13 задач агента на файле магазина 2.70.0, 11 из 11 случаев следующих страниц на 2.73.0; результат теста не является гарантией для других страниц или версий.")
T["ja"] = _t("検証環境(2026年12月1日時点)", "各行は、生データへリンクした検証に基づきます。実行したことだけを記載しています。", ("誰が", "何のために", "検証環境"),
 [("人、デスクトップ版 Firefox", "ページ全体の PDF 保存、キーボードショートカット", "Firefox 2.73.0、ビルド済みパッケージでの受け入れスイート(2026年11月27日):敵対的ページ 86/86、エージェントページ 10/10、ショートカット 3/3、コマンドラインツール 63/63。署名ファイルを除き、ストアのファイルはパッケージと一致(2026年12月1日確認)。"),
  ("エージェント、エージェントページ agent.html(Firefox)", "公開ページでの13タスク、証拠 PDF", "ストアファイル 2.70.0 で 13 件中 13 件(2026年11月26日)。2.73.0 では再実行していません。続きのページ:ストアファイル 2.73.0 で 11 ケース中 11 件、ローカルのテストページ、2026年12月1日、コマンドラインツール経由。"),
  ("人、Chrome(ストア:2.73.0)", "キー操作でのページ保存", "ビルド済みパッケージ 2.70.0(2026年11月26日):敵対的ページ 34/34、キー操作とステータスページ 5/5。Alt+Shift+文字のショートカット:3回中3回で割り当てが同一(2026年12月1日)。ストアファイル 2.73.0(2026年12月5日時点で配信中)は未検証。"),
  ("エージェント、MCP サーバー", "アドレスを引用(RIS)に変換", "サーバー 1.29.0、ツール 12 件(稼働中のサーバーから読み取り、2026年12月1日)。情報源の取得:4 ケース中 4、23 項目中 23(2026年9月7日、以前の版)。読書リスト:20 件中 14 件が完全なレコード(2026年8月4日)。使用したクライアントは生データに記載がありません。"),
  ("学生、研究者、報道・調査、アーカイブと請求書", "機能から導いた利用場面", "これらの利用者では未検証。参考文献に関係するのは上の読書リストの実行のみです。"),
  ("Android 版 Firefox", "ページの保存", "端末では未検証。2026年8月2日の調査は宣言を列挙したのみです。"),
  ("Safari、Edge、Chrome ストアファイル 2.73.0、名指しされた AI エージェント製品", "—", "未検証。")],
 "検証結果は、他のページやバージョンを保証するものではありません。限界と未解決の点:ツールのページの下の方に記載しています。", "生データ",
 "検証環境(2026年12月1日時点):Firefox 2.73.0 の受け入れスイート、ストアファイル 2.70.0 でのエージェントタスク 13 件中 13 件、2.73.0 での続きのページ 11 ケース中 11 件。検証結果は他のページやバージョンを保証するものではありません。")
T["zh-CN"] = _t("测试环境(截至 2026 年 12 月 1 日)", "下面每一行都基于一项测试,原始数据已附链接。只陈述实际运行过的内容。", ("谁", "用于什么", "测试环境"),
 [("个人用户,桌面版 Firefox", "将整页保存为 PDF、键盘快捷键", "Firefox 2.73.0,在构建好的软件包上运行验收套件,2026 年 11 月 27 日:恶意页面 86/86,智能体页面 10/10,快捷键 3/3,命令行工具 63/63。除签名文件外,商店文件与软件包一致(2026 年 12 月 1 日核对)。"),
  ("智能体,智能体页面 agent.html(Firefox)", "在公开页面上完成 13 项任务,证据 PDF", "在商店文件 2.70.0 上 13 项中 13 项通过,2026 年 11 月 26 日;未在 2.73.0 上重跑。后续页面:在商店文件 2.73.0 上 11 个用例中 11 个通过,本地测试页,2026 年 12 月 1 日,通过命令行工具驱动。"),
  ("个人用户,Chrome(商店:2.73.0)", "按键保存页面", "构建好的软件包 2.70.0,2026 年 11 月 26 日:恶意页面 34/34,按键与状态页 5/5。Alt+Shift+字母快捷键:3 次运行中 3 次分配一致,2026 年 12 月 1 日。商店文件 2.73.0(截至 2026 年 12 月 5 日已上线)尚未测试。"),
  ("智能体,MCP 服务器", "把网址转换为引文(RIS)", "服务器 1.29.0,12 个工具(从线上服务器读取,2026 年 12 月 1 日)。来源抓取:4 个用例中 4 个、23 项检查中 23 项通过(2026 年 9 月 7 日,较早版本)。阅读清单:20 个来源中 14 个得到完整记录(2026 年 8 月 4 日)。原始数据未说明使用了哪些客户端。"),
  ("学生、研究人员、新闻与调研、归档与发票", "由功能推导出的使用场景", "未在这些人群上测试。只有上面的阅读清单运行与参考文献有关。"),
  ("Android 版 Firefox", "保存页面", "未在设备上测试。2026 年 8 月 2 日的调查只列出了声明。"),
  ("Safari、Edge、Chrome 商店文件 2.73.0、点名的 AI 智能体产品", "—", "未测试。")],
 "测试结果不能作为对其他页面或版本的保证。局限与未决事项:见工具页面下方。", "原始数据",
 "测试环境(截至 2026 年 12 月 1 日):Firefox 2.73.0 验收套件,在商店文件 2.70.0 上 13 项智能体任务中 13 项通过,在 2.73.0 上 11 个后续页面用例中 11 个通过;测试结果不能作为对其他页面或版本的保证。")
