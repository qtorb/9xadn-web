Canonical: https://9xadn.com/ca/estat/
Updated: 2026-12-29

# Què és real avui i què ve

Crea, replica i governa els teus organismes digitals.

Preferim dir-ho clar. Avui pots descarregar **9xADN v0.06.9** per a Windows, macOS i Linux: el creador i gestor dels teus organismes digitals personals (`.9x`), amb 7 plantilles, inclosa la de començar des de zero, regles humanes de només lectura i el panell on aproves, rebutges o pauses el que els teus assistents d’IA proposen a través de 9xADN. És una versió de proves. La validació en ordinadors reals i amb usuaris ve després, i algunes peces estan en pausa conscient fins a tenir aquestes dades.

[Descarrega 9xADN v0.06.9](https://9xadn.com/ca/descarrega/) [Com funciona](https://9xadn.com/ca/com-funciona/)

Actualitzat el 29/12/2026

> Versió vigent: v0.06.9 · Codi i CI verificats: 27 des 2026

## D’un cop d’ull

1. **Què pots provar avui (v0.06.9)**: Panell local, 7 plantilles, inclosa la de començar des de zero, [exportació/importació .9x](https://9xadn.com/ca/signals/plantilles-9x-exportables-i-limits/), regles humanes de només lectura, servidor MCP local i sincronització xifrada d’extrem a extrem i signada.
2. **Validació pendent en ordinadors reals**: Proves d’extrem a extrem en PC Windows i macOS reals amb Claude Desktop i Grok Build, captures reals del panell i signatura/notarització del codi.
3. **Fora d’abast**: Comptes al núvol, propagació no autoritzada i execució en segon pla sense la teva aprovació.


## Què ha canviat últimament

1. **31 des 2026 · v0.06.9 — Actualització automàtica i passos més clars amb la teva IA** — Quan obres la versió nova, 9xADN tanca l’anterior de manera ordenada i n’ocupa el lloc a Windows, macOS i Linux, sense perdre les teves dades. Després de copiar una pregunta, 9xADN et diu que l’enganxis a la teva IA i l’enviïs, i el panell mostra quan aquesta IA ha llegit el teu organisme. Si Claude encara fa servir una versió anterior, el panell et demana que el reiniciïs. La teva IA també rep la informació de 9xADN en llenguatge planer, sense seccions buides. Aquesta versió no està signada. **Per què:** Actualitzar no hauria de requerir passos manuals, i cada pantalla t’ha de dir què has de fer després.
2. **31 des 2026 · v0.06.8 — Icona a l’escriptori a Windows, macOS i Linux** — 9xADN posa la seva icona a l’escriptori a Windows, macOS i Linux, activada per defecte. La pots treure o tornar a posar a Ajustos, i en desinstal·lar 9xADN desapareix. Mai sobreescriu ni esborra cap fitxer teu amb el mateix nom. A Windows, la pantalla de benvinguda té l’interruptor «Posa una icona a l’escriptori», activat per defecte i visible sense fer scroll. A Linux, el text de l’entrada .desktop és en anglès, amb traducció al català i al castellà. Aquesta versió no està signada. **Per què:** Has de poder obrir 9xADN des de l’escriptori i decidir tu si la icona s’hi queda.
3. **31 des 2026 · v0.06.7 — App de Windows amb finestra pròpia i passos a totes les pantalles** — 9xADN s’instal·la a Windows, amb una entrada al menú Inici i una finestra pròpia. Cada pantalla mostra els passos: què s’ha fet, la següent acció i si pots tancar. Les notes amb paraules corrents com «masia» ja no es bloquegen com a secrets. El panell t’indica què cal fer a continuació. Obrir una petició no l’aprova mai per accident, i se t’avisa abans de perdre text no desat. Aquesta versió no està signada. **Per què:** Cada pantalla ha de deixar clar què cal fer a continuació i evitar aprovacions accidentals o la pèrdua de text.
4. **29 des 2026 · v0.06.6 — Etiquetes i plantilles més clares al panell, permisos privats a Windows i paquet per a Claude Desktop** — Ajustes > Réplica mostra una etiqueta visible al camp de la carpeta de sincronització. Una proposta només surt a l’inici del seu organisme. «Veure detall» té la mida dels altres enllaços secundaris. Defensa integral i Defensa digital tenen cadascuna el seu subtítol i la seva il·lustració, i el panell tècnic diu 10 esdeveniments tancats. A Windows, els fitxers privats tenen permisos només per a l’usuari actual, també en una carpeta personalitzada o compartida. `xen-node mcp` pot arrencar sense `--casa`, i la versió inclou un paquet per a Claude Desktop. **Per què:** Cada pantalla ha de dir clarament per a què serveix, i els fitxers privats han de continuar sent privats a tots els sistemes.
5. **29 des 2026 · v0.06.5 — App de macOS signada com a paquet sencer, i tres correccions** — L’app de macOS (Apple Silicon i Intel) ara està signada com a paquet sencer, i una app baixada ja no diu que està malmesa; com que no està notaritzada, macOS continua demanant que confirmis la primera obertura. La plantilla «Memoria compartida» crea l’organisme amb el nom en l’idioma triat, Ajustes > Réplica mostra cada ordinador emparellat una sola vegada, i un canvi pendent de la rèplica mostra el text de la regla o de la nota. **Per què:** La primera obertura en un Mac no hauria de dir que l’app està malmesa, i el panell ha de mostrar noms i canvis que es puguin llegir.
6. **29 des 2026 · v0.06.4 — Rèplica xifrada d’extrem a extrem** — La rèplica entre els teus ordinadors emparellats ara està xifrada d’extrem a extrem: cada còpia es xifra amb X25519 i XChaCha20-Poly1305 i després es signa amb Ed25519. Tots dos ordinadors s’han d’actualitzar a la v0.06.4 i intercanviar una vegada els codis d’emparellament nous. macOS i Linux tenen icones noves. **Per què:** El servei de sincronització només veu fitxers xifrats, i només els teus ordinadors emparellats poden llegir-ne el contingut.
7. **29 des 2026 · v0.06.3 — La marca 9xADN dins l’app** — El menú de l’esquerra comença amb el logotip **9xADN** (**9x** en turquesa, **ADN** en tinta). Els botons principals fan servir el turquesa de marca. La icona de l’app és el **9x** turquesa sobre blanc, a la pestanya del navegador, a l’.exe de Windows i a la safata de Windows. Les targetes de plantilles de la primera arrencada i de **+ Nou organisme** fan servir les mateixes imatges i colors d’organisme que 9xadn.com. **Per què:** L’app i el web han de semblar el mateix producte, 9xADN, des de la primera pantalla.
8. **29 des 2026 · v0.06.2 — Comença des d’una plantilla, també des del web** — La primera vegada, **Inici** pregunta **Què vols que faci el teu organisme?** i mostra targetes grans de plantilles; un clic crea l’organisme. Un enllaç de 9xadn.com obre el panell amb una plantilla preseleccionada i mostra una pantalla de confirmació: no es crea res fins que ho confirmes. Les notes d’exemple de la demo antiga ja no s’afegeixen, i una actualització no esborra mai les notes existents. Les regles de les plantilles es mostren en llenguatge planer. **Per què:** Pots començar pel resultat que vols, i confirmes abans que es creï cap organisme.
9. **29 des 2026 · v0.06.1 — Un panell guiat i pràctic** — Un botó destacat, **+ Nou organisme**, al menú de l’esquerra obre un selector guiat amb 7 plantilles, i cada plantilla explica per a què serveix. Ara cada pantalla explica què estàs veient, què hi pots fer i per què. **Memòria** inclou exemples i explica què fan **Protegeix** i **Versions anteriors**. **Exploració** et guia en 3 passos (aquest ordinador, la Wi-Fi i un web) i mostra quins ports són oberts i quin programa els ha obert. **Les teves IA** explica què llegeix cada IA, el seu estat i cada límit de lectura, i **Ajustos** explica cada targeta. **Per què:** Has d’entendre totes les pantalles i saber quin és el pas següent, sense haver-ho d’endevinar.
10. **29 des 2026 · v0.06.0 — Organisme de Defensa Integral i panell local al port 18790** — Nova plantilla `.9x` independent de **Defensa Integral**, en anglès, català i castellà, amb tres col·lectors de només lectura per a Windows, macOS i Linux: apps d’IA i servidors MCP actius, ports locals d’IA (només locals o exposats a la xarxa local) i connexions sortints a APIs d’IA. Les comprovacions de configuració només miren les metadades dels fitxers i mai llegeixen secrets. Inici i Exploració mostren els resultats en targetes clares, i **Autoritza aquesta app** marca una app com a aprovada amb un sol clic. L’adreça per defecte del panell local passa de `127.0.0.1:8790` a `127.0.0.1:18790`. **Per què:** Has de veure quines apps d’IA, ports locals d’IA i connexions d’IA hi ha al teu ordinador, mentre 9xADN només observa i no canvia res.
11. **28 des 2026 · v0.05.2 — Pestanya del navegador amb la marca i recorregut guiat de 4 passos a Inici** — La pestanya del navegador mostra ara el favicon de 9xADN, i el títol segueix la vista actual, per exemple **9xADN · Inici**. Inici mostra un recorregut numerat de 4 passos, **1 Organisme → 2 IA connectada → 3 Primera exploració → 4 Rèplica**, amb una barra de progrés, el recompte real de passos fets i el pas següent destacat. El recorregut es pot amagar i tornar a mostrar des d’Ajustos. El contingut principal queda centrat perquè les pantalles amples mantinguin una jerarquia més clara. **Per què:** Has de reconèixer 9xADN a la pestanya del navegador, i Inici ha de mostrar on ets del recorregut i què has de fer tot seguit.
12. **28 des 2026 · v0.05.1 — Interfície reconstruïda des de zero, amb un onboarding numerat de 3 passos** — El panell d’escriptori s’ha reconstruït des d’un full en blanc, amb un disseny serè d’estil MITO i una jerarquia visual clara. L’onboarding de la primera obertura mostra els passos numerats **1 Organisme · 2 Connecta una IA · 3 Primera prova** i una barra de progrés, un pas per pantalla. El selector d’idioma **EN · CA · ES** és a la capçalera, a dalt a la dreta, a totes les pantalles. Les revisions de la Wi-Fi i les auditories web es mostren en targetes llegibles, sense JSON cru, sense la marca `[EVIDENCE]` i sense cap hash tècnic; les dades tècniques queden plegades a **Veure dades tècniques**. Les regles de plantilla de Memòria segueixen l’idioma triat, **Les teves IA** té una vista pròpia i Ajustos s’organitza en 5 targetes clares. **Per què:** Qui obre 9xADN per primera vegada ha de veure on és i què ha de fer tot seguit, i cada resultat s’ha d’explicar en llenguatge planer.
13. **28 des 2026 · v0.05.0 — Onboarding guiat en 3 passos i Inici diari ultra-net** — La primera vegada que obres 9xADN, una guia sense distraccions mostra un pas per pantalla: el teu organisme, un prompt de prova MCP copiable per a Claude Desktop o Grok Build que mostra **✓ Connectat i llegit** quan l’assistent llegeix la memòria, i la primera exploració. La barra de l’onboarding té un selector **EN · CA · ES**, i la guia es pot tornar a obrir des d’Ajustos. L’Inici diari fa servir una barra lateral mínima de 4 ítems (**Inici**, **Memòria**, **Exploració** i **Ajustos**), una sola acció principal, **Explora ara**, una targeta d’aprovació només quan hi ha alguna cosa esperant la teva decisió, i la memòria recent en una llista plana. En un organisme nou, **Explora ara** obre Exploració en lloc de retornar un error. **Per què:** Qui obre 9xADN per primera vegada ha d’entendre què és i què ha de fer tot seguit, i l’Inici diari ha de mostrar només el que importa ara.
14. **28 des 2026 · v0.04.9 — Workspaces, barra lateral esquerra agrupada i 10 esdeveniments d’ús anònims de llista tancada** — Els Workspaces agrupen els organismes digitals per negoci, projecte o client, de manera que els contextos no es barregen. Els organismes existents passen a **Personal**. Un workspace buit es queda buit en lloc de mostrar un organisme d’un altre workspace, i crear un organisme amb un workspace desconegut es rebutja. La barra lateral esquerra compacta posa els selectors de workspace i d’organisme a dalt i agrupa la resta sota **Organisme** i **Sistema**, i cap a 1280×720 sense desplaçament. Les mètriques d’ús anònimes fan servir una llista tancada de 10 esdeveniments i cap identificador d’instal·lació. Els teus equips es poden marcar com a `channel: internal`, i l’últim esdeveniment es desa en local a `last-telemetry.json`. **Per què:** Els contextos de cada negoci, projecte o client han de quedar separats, el panell s’ha de poder llegir d’un cop d’ull, i has de poder veure quins esdeveniments anònims s’han enviat.
15. **28 des 2026 · v0.04.8 — Inici centrat en l’organisme, versió visible, Exploració i Rèplica a la barra lateral, i relleu en actualitzar** — Inici s’obre ara amb l’organisme actiu, amb el seu estat i una acció clara, **Explora ara** (o **Revisa les aprovacions pendents**). El peu de la barra lateral mostra sempre **9xADN v0.04.8**, i Exploració i Rèplica són elements de primer nivell de la barra lateral. El recompte de notes surt de la memòria real de l’organisme, i un assistent amb un camí MCP que apunta a una còpia antiga es mostra com a Cal reconnectar amb un sol botó Reconnecta. Quan obres un 9xADN més nou mentre en corre un d’antic, un relleu local autenticat amb testimoni (`POST /api/relleu`, només loopback) permet que el nou prengui el relleu. En arrencar, una configuració MCP que encara apunta a un binari antic de 9xADN només s’actualitza si aquesta ordre és un binari `xen-node`; un embolcall propi es deixa intacte. **Per què:** Has de veure d’un cop d’ull què fa el teu organisme i quina versió corre, sense estats contradictoris ni passos manuals quan actualitzes.
16. **28 des 2026 · v0.04.7 — Exploració programada, comprovacions de només lectura de la Wi-Fi i del web, i rèplica entre dispositius autoritzats** — Un organisme pot fer rondes d’exploració periòdiques, apagades per defecte i que «Atura tot» també atura, i registrar el que troba com a evidència. El sensor de només lectura `wifi_posture` comprova la xarxa a què està connectat aquest ordinador, el DNS, la VPN i els ports que escolta aquest mateix ordinador, sense escanejar altres dispositius. `web_launch_audit` comprova un web que autoritzis amb la llista de 20 punts abans de publicar-lo. La nova plantilla Digital Defense Explorer és disponible en anglès, català i castellà. La rèplica mitjançant una carpeta que tries només accepta instantànies signades per dispositius que has autoritzat, cadascuna signada amb la seva pròpia clau Ed25519 local, i els conflictes es resolen al panell amb Keep local o Accept replica. **Per què:** Un organisme ha de poder sortir a comprovar el teu ecosistema digital autoritzat, i moure’s entre els teus propis dispositius, sense aplicar canvis que no hagis aprovat.
17. **27 des 2026 · v0.04.6 — Windows s’obre sense consola, amb icona a la safata i una sola còpia en marxa** — L’.exe de Windows és un programa amb interfície: en obrir-lo ja no surt una finestra negra de consola. Una icona a la safata ofereix Obre 9xADN i Surt de 9xADN. Només corre una còpia alhora. La posada en marxa fa servir Comença, Connecta i Primera comprovació. La compilació de Windows es passa per Microsoft Defender i té una atestació de procedència de GitHub de l’execució 52175110867. **Per què:** La primera obertura ha de semblar una app d’escriptori, i una segona obertura ha de tornar al mateix panell.
18. **27 des 2026 · v0.04.5 — Posada en marxa guiada en tres passos: Tria, Connecta, Comprova** — Una instal·lació nova ara comença amb una posada en marxa a pantalla completa en lloc del panell complet: tries amb què començar (SEO, GEO, Google Ads o Personal), connectes Claude Desktop o Grok Build i ho comproves amb una pregunta que copies. El pas de comprovació es posa verd només quan la IA ha llegit de debò les teves regles. Si una IA encara apunta a una còpia anterior de 9xADN, Inici ofereix tornar-la a connectar, i la barra lateral fa servir noms més clars. **Per què:** En obrir-la per primera vegada, el panell no deia què calia fer ni per on començar.
19. **27 des 2026 · v0.04.4 — Comprovacions d’execució natives i accions que només s’executen després d’aprovar-les** — Els organismes poden declarar comprovacions `http_audit` de només lectura i accions aprovades. Importar una plantilla deixa aquestes capacitats inactives fins que les actives al panell. Una comprovació declarada es pot executar amb `9x_comprova_executa`; escriure una nota protegida o exportar un fitxer espera la teva aprovació, amb un diff o una vista prèvia a la targeta de decisió. **Per què:** Una plantilla ha de poder dir què cal comprovar i què cal preparar, sense donar a un assistent permís per actuar fins que tu ho decideixis.
20. **27 des 2026 · v0.04.3 — Panell nou, notes protegides per defecte i sincronització de tots els organismes** — Interfície nova del panell (Inici, Memòria, Assistents, Activitat i Configuració; el panell anterior es queda a `/tecnic`). Les notes que crees o edites queden protegides per defecte, Grok Build es reconeix pel nom, «Amaga els imports» tapa més maneres d’escriure un import, i les notes de tots els organismes arriben a l’altre ordinador aparellat. **Per què:** El panell t’ha de dir on ets i què has de fer després, el que escrius tu no ho ha de canviar un assistent, i treballar amb dos ordinadors no ha de perdre notes.
21. **26 des 2026 · v0.04.2 — Accés mínim per assistent (`acces_assistents`)** — S’han afegit filtres de lectura per assistent (nivell `core`, llista de projectes permesos, redacció d’imports i correus) a `9x_memoria_llegeix`, amb recomptes al Coverage Ledger. **Per què:** No tots els assistents d’IA necessiten veure tots els correus de clients ni tots els preus acordats.
22. **26 des 2026 · v0.04.1 — Cinc esdeveniments d’ús anònims activats per defecte** — S’han afegit 5 comptadors d’Umami Cloud d’enumeració tancada (desactivables amb 1 clic o `DO_NOT_TRACK=1`) i s’han actualitzat les FAQ i l’avís de privacitat perquè diguin «per defecte». **Per què:** Publicar sense saber si les instal·lacions connecten realment un assistent deixa la feina de producte a cegues, i l’honestedat exigeix explicar el comportament activat per defecte abans de la descàrrega.
23. **26 des 2026 · v0.04.0 — Comprovacions vives de Guardian i Sentinel** — S’ha activat el bloqueig real de contradiccions (Project / Client Guardian) i el bloqueig de secrets en fitxers (Personal Sentinel), amb governança declarativa i registre al Coverage Ledger. **Per què:** Les plantilles inicials són més útils quan les seves regles apliquen comprovacions reals dins de 9xADN, en lloc de ser notes passives.


## Publicat avui

### v0.06.9

- **9xADN v0.06.9 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), més un paquet per a Claude Desktop (.mcpb), amb les sumes SHA-256 publicades. Els paquets de l’app de macOS se signen sencers (ad hoc) en runners macOS de GitHub. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions i té una atestació de procedència de compilació de GitHub (execució 52987248545). Provada en runners de GitHub amb macOS 15 (Apple Silicon i Intel) i Windows.
- **v0.06.9 · Actualització automàtica i passos més clars amb la teva IA** La versió nova substitueix l’anterior automàticament, el panell detecta quan la teva IA ha llegit l’organisme i les preguntes copiades porten unes instruccions clares: enganxa-la i envia-la.

### v0.06.8

- **9xADN v0.06.8 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), més un paquet per a Claude Desktop (.mcpb), amb les sumes SHA-256 publicades. Els paquets de l’app de macOS se signen sencers (ad hoc) en runners macOS de GitHub. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions i té una atestació de procedència de compilació de GitHub (execució 52961802826). Provada en runners de GitHub amb macOS 15 (Apple Silicon i Intel) i Windows.
- **v0.06.8 · Icona a l’escriptori a Windows, macOS i Linux** Una icona a l’escriptori a Windows, macOS i Linux, activada per defecte, amb un interruptor a Ajustos, que desapareix en desinstal·lar i que mai toca cap fitxer teu amb el mateix nom.

### v0.06.7

- **9xADN v0.06.7 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), més un paquet per a Claude Desktop (.mcpb), amb les sumes SHA-256 publicades. Els paquets de l’app de macOS se signen sencers (ad hoc) en runners macOS de GitHub. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions i té una atestació de procedència de compilació de GitHub (execució 52917219664). Provada en runners de GitHub amb macOS 15 (Apple Silicon i Intel) i Windows.
- **v0.06.7 · App de Windows i passos a totes les pantalles** Una app de Windows instal·lada amb entrada al menú Inici i finestra pròpia, passos a totes les pantalles, menys falsos positius al filtre de secrets i protecció contra aprovacions accidentals i la pèrdua de text no desat.

### v0.06.6

- **9xADN v0.06.6 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), més un paquet per a Claude Desktop (.mcpb), amb les sumes SHA-256 publicades. Els paquets de l’app de macOS se signen sencers (ad hoc) en runners macOS de GitHub. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions i té una atestació de procedència de compilació de GitHub (execució 52620840659). Provada en runners de GitHub amb macOS 15 (Apple Silicon i Intel) i Windows.
- **v0.06.6 · Panell més clar i permisos privats a Windows** El camp de la carpeta de sincronització amb etiqueta, propostes només al seu organisme, plantilles de defensa diferenciades, 10 esdeveniments al panell tècnic, fitxers privats només per a l’usuari actual a Windows i un paquet per a Claude Desktop.

### v0.06.5

- **9xADN v0.06.5 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. Els paquets de l’app de macOS se signen sencers (ad hoc) en runners macOS de GitHub. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52563138491). Provada en runners de GitHub amb macOS 15 (Apple Silicon i Intel) i Windows.
- **v0.06.5 · App de macOS signada com a paquet sencer, i tres correccions** Una app de Mac baixada ja no diu que està malmesa, l’organisme de memòria compartida amb el nom en el teu idioma, una fila per ordinador emparellat i el text d’un canvi pendent.

### v0.06.4

- **9xADN v0.06.4 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52548207402).
- **v0.06.4 · Rèplica xifrada d’extrem a extrem** Rèplica xifrada i signada entre ordinadors emparellats, i icones noves per a macOS i Linux.

### v0.06.3

- **9xADN v0.06.3 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52537866488).
- **v0.06.3 · La marca 9xADN dins l’app** Logotip 9xADN al menú lateral, turquesa de marca als botons principals, icona de l’app amb el 9x turquesa i targetes de plantilles amb les mateixes imatges i colors d’organisme que el web.

### v0.06.2

- **9xADN v0.06.2 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52503424761).
- **v0.06.2 · Comença des d’una plantilla, també des del web** Targetes de plantilles a la primera arrencada, enllaços d’activació des del web amb pantalla de confirmació, sense notes d’exemple noves i sense esborrar les notes existents, i regles de plantilla en llenguatge planer.

### v0.06.1

- **9xADN v0.06.1 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52487427653).
- **v0.06.1 · Un panell guiat i pràctic** Botó destacat + Nou organisme amb selector guiat de plantilles, explicacions a totes les pantalles, exemples a Memòria, Exploració guiada en 3 passos amb els ports i els programes que els han obert, i explicacions més clares a Les teves IA i Ajustos.

### v0.06.0

- **9xADN v0.06.0 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52474690459).
- **v0.06.0 · Organisme de Defensa Integral i panell local al port 18790** Nova plantilla .9x de Defensa Integral en anglès, català i castellà, col·lectors de només lectura d’apps d’IA i servidors MCP actius, ports locals d’IA i connexions sortints a APIs d’IA, Autoritza aquesta app amb un clic i panell local per defecte a 127.0.0.1:18790.

### v0.05.2

- **9xADN v0.05.2 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52370017184).
- **v0.05.2 · Pestanya del navegador amb la marca i recorregut guiat de 4 passos a Inici** Favicon de 9xADN i títols dinàmics de cada vista a la pestanya del navegador, recorregut numerat de 4 passos a Inici amb barra de progrés i el pas següent destacat, i disposició centrada per a pantalles amples.

### v0.05.1

- **9xADN v0.05.1 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52360340734).
- **v0.05.1 · Interfície reconstruïda des de zero, amb un onboarding numerat de 3 passos** Passos d’onboarding numerats amb barra de progrés, selector d’idioma a la capçalera a dalt a la dreta, targetes llegibles de Wi-Fi i d’auditoria web sense JSON cru, regles de plantilla traduïdes a Memòria, vista pròpia de Les teves IA i Ajustos organitzat en 5 targetes.

### v0.05.0

- **9xADN v0.05.0 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52350890103).
- **v0.05.0 · Onboarding guiat en 3 passos i Inici diari ultra-net** Onboarding sense distraccions amb un pas per pantalla, prompt de prova MCP copiable, detecció de la lectura en directe i selector EN · CA · ES. Barra lateral mínima de 4 ítems, una targeta d’aprovació només quan hi ha alguna cosa pendent, memòria recent en llista plana i Explora ara que obre Exploració en un organisme nou.

### v0.04.9

- **9xADN v0.04.9 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52303205056).
- **v0.04.9 · Workspaces, barra lateral esquerra agrupada i 10 esdeveniments d’ús anònims de llista tancada** Els Workspaces separen els organismes de cada negoci, projecte o client, i els organismes existents passen a Personal. Barra lateral esquerra compacta amb selectors de workspace i d’organisme i grups Organisme i Sistema, que cap a 1280×720 sense desplaçament. Llista tancada de 10 esdeveniments d’ús anònims, sense identificador d’instal·lació, channel internal per als teus equips i una còpia local last-telemetry.json.

### v0.04.8

- **9xADN v0.04.8 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows és un programa amb interfície gràfica compilat per GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52288015113).
- **v0.04.8 · Inici centrat en l’organisme, versió visible, Exploració i Rèplica de primer nivell, i relleu en actualitzar** Inici centrat en l’organisme actiu amb Explora ara. 9xADN v0.04.8 sempre visible al peu de la barra lateral. Exploració i Rèplica com a elements de primer nivell. Recomptes de notes i estats dels assistents coherents. Relleu local autenticat amb testimoni d’una còpia antiga en execució, i autoreparació segura del camí MCP que només reescriu binaris xen-node.

### v0.04.7

- **9xADN v0.04.7 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows el compila GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52253500483).
- **v0.04.7 · Exploració programada, wifi_posture, web_launch_audit i rèplica entre dispositius autoritzats** Rondes d’exploració periòdiques amb detecció estable de canvis, apagades per defecte. Dos sensors nous de només lectura: wifi_posture (només aquest ordinador) i web_launch_audit de 20 punts. Plantilla Digital Defense Explorer (EN/CA/ES). Rèplica d’organismes .9x entre dispositius autoritzats mitjançant una carpeta que tries, amb signatures Ed25519 i resolució humana de conflictes.

### v0.04.6

- **9xADN v0.04.6 per a Windows, macOS i Linux** Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows el compila GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub (execució 52175110867).
- **v0.04.6 · Windows amb interfície, icona a la safata, una sola instància i posada en marxa més clara** En obrir l’.exe de Windows ja no surt una finestra negra de consola. Una icona a la safata ofereix Obre 9xADN i Surt de 9xADN, i només corre una còpia alhora. La posada en marxa és Comença, Connecta i Primera comprovació. Les plantilles de nivell 2 continuen requerint la v0.04.4.

### v0.04.5

- **9xADN v0.04.5 per a Windows, macOS i Linux**Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows el compila i el comprova GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub.
- **v0.04.5 · Posada en marxa guiada en tres passos, Torna a connectar i barra lateral més clara**En una primera obertura, o quan les dades anteriors no s’havien fet servir mai, el panell obre una posada en marxa a pantalla completa: 1 Tria (Guardià SEO tècnic, GEO: entitat i autoritat, Google Ads: rendiment o Personal, amb les plantilles reals de nivell 2 i el teu domini), 2 Connecta (Claude Desktop o Grok Build) i 3 Comprova (una pregunta per copiar; el pas es posa verd només quan la IA ha llegit de debò les teves regles). Si una IA encara apunta a una còpia anterior de 9xADN, Inici ofereix tornar-la a connectar. La barra lateral fa servir noms més clars (Regles i notes, Les teves IA, Ajuda) i cap en una pantalla de portàtil de 1280×720. A Configuració hi ha Repeteix la posada en marxa.

### v0.04.4

- **9xADN v0.04.4 per a Windows, macOS i Linux**Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows el compila i el comprova GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub.
- **v0.04.4 · Comprovacions d’execució natives, accions aprovades i plantilles de nivell 2**Un organisme pot declarar comprovacions http_audit de només lectura i accions aprovades (aplica_nota i exporta_artefacte). Importar una plantilla no activa mai aquestes capacitats: queden inactives fins que prems Activa al panell. Un assistent connectat pot executar una comprovació declarada amb 9x_comprova_executa. Els canvis que escriuen una nota protegida o exporten un CSV o un JSON només s’executen quan els aproves, i la targeta de decisió mostra el diff o la vista prèvia. Les plantilles de nivell 2 de SEO, GEO i Google Ads requereixen la v0.04.4.

### v0.04.3

- **9xADN v0.04.3 per a Windows, macOS i Linux**Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades. L’.exe de Windows el compila i el comprova GitHub Actions, es passa per Microsoft Defender i té una atestació de procedència de compilació de GitHub.
- **v0.04.3 · Panell nou, les notes que escrius queden protegides i sincronització de tots els organismes**El panell té una interfície nova: Inici, Memòria, Assistents, Activitat i Configuració, en anglès, català i castellà; el panell anterior es queda a /tecnic, dins de Configuració > Opcions tècniques. Les notes que crees o edites queden protegides («només lectura») per defecte. Grok Build es reconeix pel nom, i un assistent només compta com a connectat si ha llegit la memòria després de connectar-lo. «Amaga els imports» ara també tapa imports escrits com «12.400 euros», «15 k€», «12 400 €» i amb espais Unicode. Les notes de tots els organismes, no només del primer, arriben ara a l’altre ordinador aparellat. Una nota protegida editada a l’altre ordinador continua sense sobreescriure’s aquí.

### v0.04.2

- **9xADN v0.04.2 per a Windows, macOS i Linux**Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades.
- **v0.04.2 · Accés mínim per assistent (lectures acotades i redacció)**Amb acces_assistents a la governança d’un organisme, pots limitar, per a cada assistent (Claude Desktop, Grok Build, altres o tots), què retorna 9x_memoria_llegeix: només la memòria core i només els projectes que permetis. Els imports i les adreces de correu es poden amagar a la resposta. Els fitxers del disc no es modifiquen mai, i cada lectura filtrada queda registrada al Coverage Ledger només amb recomptes. Sense acces_assistents, les lectures es comporten exactament com abans.

### v0.04.1

- **9xADN v0.04.1 per a Windows, macOS i Linux**Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades.
- **v0.04.1 · Mètriques d’ús anònimes activades per defecte (desactivació amb 1 clic)**A partir de la v0.04.1, l’app d’escriptori pot enviar mètriques d’ús anònimes activades per defecte (desactivació amb 1 clic) a Umami Cloud (app.9xadn.com): 5 esdeveniments bàsics (app_start, app_organism_created, app_assistant_connected, app_sync_paired i app_template_exported) només amb la versió de l’app, el sistema operatiu, l’arquitectura i etiquetes d’una llista tancada, i sense cap dada personal (mai noms d’organismes, rutes de fitxers, regles ni contingut de la memòria). Estan actives per defecte i es poden desactivar amb l’interruptor d’1 clic a dalt de tot d’Ajustos (EN / CA / ES) o definint DO_NOT_TRACK=1 o XEN_TELEMETRIA=0.

### v0.04.0

- **9xADN v0.04.0 per a Windows, macOS i Linux**Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades.
- **v0.04.0 · Memòria core i archive, consolidació, Coverage Ledger i plantilles vives**La memòria es divideix en notes core, que es retornen per defecte, i notes archive, que es retornen en cercar. La consolidació local determinista proposa passar a l’arxiu les entrades caducades, duplicades o substituïdes i elevar a regla humana els rebutjos repetits; no canvia res fins que ho apliques o ho descartes al panell. El Coverage Ledger registra cada decisió del harness amb la regla que l’ha permès o bloquejat, i l’historial de regles humanes té versions. Els organismes poden tenir governança declarativa (eines permeses, evidència requerida). Project / Client Guardian bloqueja les contradiccions amb preus, costos, abast, terminis o decisions registrats, i Personal Sentinel bloqueja els fitxers de text que contenen un secret real i atura les còpies de carpetes mentre està pausat o hibernat. Límit: la governança i els ajustos d’accés mínim per assistent es queden a l’ordinador on els configures.

### v0.03.x

- **v0.03.0 · Creador i gestor d’organismes digitals**Des del panell pots crear, canviar, pausar, reprendre, hibernar i esborrar organismes digitals personals (.9x). Hi ha tres plantilles de partida: Multi-LLM Context, Project / Client Guardian i Personal Sentinel. Pots exportar un organisme com a plantilla .9x gratuïta (nom, missió, plantilla d’origen, regles humanes, regles de governança opcionals i metadades de format, mai notes privades, memòria ni historial) i importar una plantilla amb un clic. Les regles humanes només es poden editar al panell; els assistents les reben per MCP com a només lectura. Si l’organisme actiu està pausat o hibernat, l’MCP rebutja les escriptures de memòria, les reserves i les propostes d’acció. La memòria compartida existent es manté a Multi-LLM Context. La sincronització entre els teus dispositius encara només cobreix aquest organisme inicial.
- **v0.03.1 · Correccions dels organismes**Les regles humanes arriben intactes als assistents per MCP, encara que esmentin paraules com «password» o «token». L’organisme inicial Multi-LLM Context arrenca amb les seves dues regles de sèrie, esborrar-lo també n’elimina la memòria tal com diu el diàleg, les respostes MCP mostren l’organisme actiu i el seu estat, el panell refresca els organismes, i un organisme pausat bloqueja l’alliberament d’intents i la sincronització.
- **v0.03.2 · Encaminament per organisme, memòria bi-temporal, paquets .9x i sincronització**Totes les eines MCP accepten un paràmetre d’organisme, i les reserves i els descartes es desen per organisme. Els assistents reben per MCP la teva condició «Reconsidera si…». Pots editar el nom, la missió i els trets opcionals d’un organisme. La memòria és bi-temporal (valid_from, valid_until, superseded_by, as_of). Un organisme es pot exportar i importar com a paquet .9x complet, a més de les plantilles gratuïtes netes, i la sincronització entre els teus dispositius es va ampliar a tots els organismes, incloent-hi les seves regles humanes i notes.

### Anteriors

- **v0.2.4 · Panell visual**El panell mostra els assistents connectats al voltant de 9xADN al teu ordinador; quan hi ha una acció pendent, la targeta de decisió surt per sobre del diagrama dels teus assistents.
- **v0.2.0 · 7 eines MCP**Estat, memòria compartida (llegir i desar), reserves (reclamar i alliberar) i accions (proposar i consultar-ne l’estat).
- **v0.2.0 · Memòria compartida .9x**El que desa un assistent, un altre ho pot llegir. Cada entrada registra quin assistent l’ha escrita.
- **v0.2.0 · Reserves**Un assistent reserva un recurs abans de treballar-hi perquè dos no hi treballin alhora.
- **v0.2.0 · Porta d’aprovació**Les accions proposades esperen el teu sí al panell; l’assistent mai no les aprova.
- **Tancament a la v0.2.3 · Pausa a la v0.2.4 · Pausa i tancament ordenat**«Pausa la coordinació» suspèn la coordinació que passa per 9xADN, i «Tanca 9xADN» atura el programa amb confirmació.
- **v0.2.5 · Memòria editable + «Només lectura»**Des del panell pots llegir, crear, editar i esborrar les notes de la memòria compartida .9x, i marcar criteris com a «Només lectura»: els assistents els poden llegir, però no sobreescriure.
- **v0.2.5 · Connexió MCP en 1 clic**Connecta Claude Desktop o Grok Build des del panell, sense editar JSON. Abans desa una còpia de seguretat amb data (.9xadn.bak) de la configuració i conserva els altres servidors.
- **v0.2.5 · Panell en CA · ES · EN**El panell de 9xADN es pot fer servir en català, castellà i anglès amb el selector d’idioma de la barra superior.
- **v0.2.6 · Onboarding guiat en 4 passos**El primer ús guia per la memòria compartida: connectar el primer assistent, reiniciar-lo, crear la primera nota compartida i comprovar que es pot llegir.
- **v0.2.6 · Estats de connexió honestos i «Desconnecta»**El panell distingeix «No configurat», «Configurat · pendent de comprovació» i «Connexió verificada», segons l’activitat MCP real. «Desconnecta» treu només l’entrada de 9xADN de la configuració de l’assistent, amb còpia de seguretat.
- **v0.2.6 · Quadern de memòria amb notes protegides**La memòria es presenta com un quadern de notes del dia a dia, amb «Títol de la nota». Pots marcar una nota amb «Impedeix que els assistents modifiquin aquesta nota», i queda amb la insígnia «Protegida contra canvis de les IA».
- **v0.2.6 · Contrast WCAG 2.2 AA**Botons primaris i enllaços amb contrast suficient per a AA, i controls d’almenys 44 px.
- **v0.2.6 · Registre d’activitat MCP endurit**El registre local que permet distingir una connexió verificada només desa clients coneguts (Claude, Grok Build o desconegut) i eines conegudes, sense noms d’agent arbitraris.
- **v0.02.8 · Criteris amb excepció**«Nou criteri» a la memòria compartida desa un projecte, la regla i, si cal, una excepció. Queda com una nota normal en un format llegible, i Claude Desktop i Grok Build llegeixen la regla i l’excepció juntes. Les notes existents i «Només lectura» continuen funcionant.
- **v0.02.8 · Copia resum en Markdown**Un clic copia els criteris i les notes triats en Markdown, sense dates, rutes ni identificadors interns, per enganxar-los a ChatGPT web o Gemini web o enviar-los a un col·laborador.
- **v0.02.8 · Comptadors d’ús estrictament locals**La targeta discreta «Ús local» compta dies actius, sessions, lectures de la memòria en un dia posterior, assistents verificats, notes i criteris desats i resums copiats. Només es desen al teu ordinador, no s’envien enlloc i es reinicien en un clic.
- **v0.02.9 · Filtre per projecte**9x_memoria_llegeix accepta un filtre opcional «projecte» perquè un assistent llegeixi només les notes i els criteris d’un projecte; sense filtre, torna totes les entrades com sempre. El panell afegeix una barra de filtre per projecte damunt la memòria compartida. El filtre és voluntari, no un control d’accés.
- **v0.02.9 · «Reconsidera si…» en rebutjar**Quan rebutges una proposta, pots afegir una condició opcional d’una línia. Els rebutjos es desen localment i es mostren a «Descartes i reconsideració», i els pots esborrar.
- **v0.02.9 · «Per què ha tornat a passar?», diagnòstic local**Una comprovació determinista que només s’executa al teu ordinador, sense cap model extern ni xarxa, compara les notes i els criteris desats amb l’última lectura de la memòria d’un assistent i dona un de cinc resultats amb un pas següent.
- **v0.02.10 · Memòria versionada amb Abans / Ara i restauració**9xADN desa automàticament l’historial local de cada nota o criteri quan s’edita o s’esborra. «Historial (N)» mostra cada versió anterior amb la comparació Abans / Ara, i «Restaura aquesta versió» en recupera una; la restauració també queda desada, així que es pot desfer. Les notes esborrades es poden recuperar amb un clic.
- **v0.02.10 · Instruccions de consulta MCP automàtiques**Quan un assistent es connecta, el servidor MCP envia el camp estàndard «instructions» perquè llegeixi els criteris i les excepcions desats abans de treballar en un projecte. També ofereix el prompt «consulta_criteris», i el panell té el botó «Copia instrucció per a l’assistent» per als assistents que no llegeixen les instruccions sols.
- **v0.02.11 · Retocs d’UX i accessibilitat**El panell està traduït del tot en anglès, català i castellà, el focus de teclat es veu a Aprova i Rebutja, Rebutja funciona amb un sol clic (la condició opcional «Reconsidera si…» queda a «Rebutja amb condició…»), les etiquetes dels criteris compleixen el contrast WCAG AA i els controls fan com a mínim 44 px. La capçalera de Memòria manté «+ Nou criteri» i «Copia resum en Markdown», amb la resta d’accions en un menú «⋯», i «Ús local» i «Descartes i reconsideració» passen a Activitat.
- **Web · Demo interactiva a la portada**Tres escenes amb dades d’exemple, al navegador, sense instal·lar res.


## Següent

3

- **Validació en ordinadors reals**Provar la v0.06.9 en Windows i macOS reals, amb dos assistents (Claude Desktop i Grok Build) en un cas real de memòria compartida i aprovació.
- **Validació amb 5 persones**Sessions curtes amb persones que fan servir dues o més IAs al dia, per veure on es queden: instal·lació, MCP o valor.
- **Guia visual dels avisos**Captures reals dels avisos de SmartScreen (Windows) i Gatekeeper (macOS) per afegir una mini-guia a la descàrrega.

## En pausa conscient

2

- **Relay remot (server-beta)**L’aprovació remota des del mòbil fora de casa queda congelada fins a validar l’ús local.
- **Signatura de codi de pagament**Ajornada fins que es demostri un ús recurrent real. Mentrestant, Windows o macOS poden avisar la primera vegada.

## El que 9xADN no fa

- No és un antivirus ni un bloqueig del sistema operatiu: la teva aprovació només cobreix el que els teus assistents proposen a través de 9xADN.
- «Pausa la coordinació» no tanca els teus assistents: pausa la coordinació que passa per 9xADN.
- No impedeix que el que envies a un assistent remot, com Claude o ChatGPT, arribi a aquell proveïdor com sempre.
- Encara no té signatura de codi: és una versió de proves.

## Què ja és real i què volem validar

### Ja publicat

- Memòria compartida entre assistentsEn fitxers .9x al teu ordinador, sense núvol obligatori i, des de la v0.04.1, amb mètriques d’ús anònimes activades per defecte (desactivació amb 1 clic) que pots desactivar.
- Tu decideixes al panellAprova, Rebutja o Pausa, en un sol lloc.
- Sincronització xifrada d’extrem a extrem i signada entre els teus dispositiusLes dades viatgen per una carpeta que ja sincronitzis. Cada ordinador emparellat xifra d’extrem a extrem el que comparteix per als teus altres ordinadors emparellats i ho signa (Ed25519). Només s’accepten dades signades pels ordinadors emparellats. El servei de sincronització només veu fitxers xifrats. Només dades, mai executables. Només s’actualitzen els organismes que ja existeixen a l’altre ordinador amb el mateix identificador. La governança i els ajustos d’accés mínim per assistent es queden a l’ordinador on els configures.

### El que volem validar

- Que s’instal·li sense friccióEn Windows i macOS reals, amb els avisos del sistema.
- Que la memòria compartida sigui útilEntre dues IAs, en feina real del dia a dia.
- Que el panell s’entenguiQui treballa, qui espera permís i què comparteixen, d’un cop d’ull.
- Que hi hagi ús recurrentAbans d’afegir funcions noves o pagar la signatura de codi.

[Com funciona 9xADN v0.06.9](https://9xadn.com/ca/com-funciona/)
