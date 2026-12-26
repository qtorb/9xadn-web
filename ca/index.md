Canonical: https://9xadn.com/ca/
Updated: 2026-12-26

# Crea, replica i governa els teus organismes digitals.

Una memòria local i unes regles humanes per als assistents d’IA del teu ordinador.

Un organisme digital (`.9x`) és un conjunt local de fitxers amb un nom, una missió, una memòria i regles de només lectura que només tu pots editar. Claude Desktop, Grok Build i altres assistents MCP locals treballen sobre el mateix organisme, i res del que proposen a través de 9xADN no s’aplica fins que tu ho aproves.

Només dades, als teus propis dispositius. La sincronització opcional entre ordinadors que aparelles tu mateix va xifrada d’extrem a extrem: mai executables.

[Descarrega 9xADN](https://9xadn.com/ca/xen-node/#descarrega) [Prova la demo interactiva](https://9xadn.com/ca/#demo-hub)

Versió de proves gratuïta v0.04.2, sense signatura · Windows, macOS, Linux · necessita Claude Desktop, Grok Build o un altre assistent MCP local.


La plataforma

## Crear, replicar i governar: els tres pilars de 9xADN

### Crear

Crea organismes digitals personals (`.9x`) des de zero o des d’una plantilla inicial gratuïta. Cada organisme té el seu nom, la seva missió, la seva memòria i les seves regles humanes, i des del panell pots canviar d’organisme, pausar-lo, hibernar-lo, exportar-lo o eliminar-lo.

### Replicar

Els teus organismes són portables: es repliquen com a dades `.9x` xifrades entre els teus propis dispositius autoritzats, mai com a executables. A la v0.04.2, la sincronització xifrada d’extrem a extrem entre els teus dispositius cobreix tots els organismes.

### Governar

Tu continues manant. Les regles humanes de només lectura, inspirades en [Letta AI](https://docs.letta.com/guides/agents/memory-blocks), només les pots editar tu al panell, i cada acció que els assistents proposen a través de 9xADN espera la teva aprovació al panell. Vegeu la [Nota 4 · Regles humanes de només lectura per a assistents d’IA](https://9xadn.com/ca/signals/regles-humanes-nomes-lectura-ia/).


Exemples · plantilles .9x inicials gratuïtes i exportables

## Tres plantilles inicials: exemples del que pots construir dins de 9xADN

Cada plantilla és un genoma de partida: un nom, una missió i regles humanes de només lectura. Crea’n un organisme amb un clic, adapta’l i exporta’l com a fitxer `.9x-template.json` per compartir-lo.

### Comença aquí · Plantilla inicial #1 · Multi-LLM Context

Disponible avui a la v0.04.2 · “Canvia d’IA, no de criteri.”

Criteris compartits, regles humanes de només lectura i aprovacions MCP entre Claude Desktop, Grok Build i altres assistents MCP locals. És l’organisme inicial que conserva la teva memòria compartida existent, i la plantilla `.9x` gratuïta hi és inclosa i es pot exportar.

**Exemple:** desa una nota del projecte amb Claude Desktop i després demana a Grok Build que la llegeixi, sense enganxar-la en un xat nou.

### Plantilla #2 · Project / Client Guardian

Plantilla inicial inclosa a la v0.04.2

Un organisme dedicat a un sol projecte o client, amb regles humanes per revisar preus, abast i decisions abans de lliurar res. Des de la v0.04.0, impedeix que un assistent sobreescrigui amb un valor diferent un preu, cost, abast, termini o decisió registrats, i li demana que proposi el canvi amb evidències perquè l’aprovis.

**Exemple:** el preu acordat és de 1.200 €. Si un assistent intenta sobreescriure’l amb 900 € a través de 9xADN, Guardian bloqueja la sobreescriptura i manté els 1.200 € registrats.

### Plantilla #3 · Personal Sentinel

Plantilla inicial inclosa a la v0.04.2

Un organisme d’higiene local amb regles humanes per vigilar carpetes clau, mantenir els secrets fora de notes i fitxers compartits i demanar-te aprovació abans de canviar fitxers. Des de la v0.04.0, bloqueja les propostes i les còpies de carpetes de fitxers de text que contenen un secret real, i no es proposa ni s’executa cap còpia de carpetes mentre tots els organismes Sentinel estan pausats o hibernats.

**Exemple:** quan 9xADN detecta un secret en un fitxer de text dins d’una carpeta vigilada, Sentinel impedeix copiar-lo a través de 9xADN.

Les tres plantilles venen incloses a la v0.04.2. Les comprovacions només s’apliquen a l’activitat que passa per 9xADN. Més informació sobre l’exportació de plantilles i els seus límits: [Nota 3 · Plantilles .9x gratuïtes exportables i límits honestos](https://9xadn.com/ca/signals/plantilles-9x-exportables-i-limits/).

Per què organismes digitals

## Per què organismes digitals, i no un altre orquestrador estàtic

Un orquestrador encadena passos dins d’una app o d’un núvol. Si canvies d’app, de model o de proveïdor, el flux es queda enrere. Un organisme digital `.9x` és una altra cosa: és una entitat personal portable que viu als teus dispositius; les seves dades viatgen xifrades quan es mouen entre ells. Conserva la teva memòria, la teva missió i les teves regles humanes, i evoluciona amb les teves correccions.

Els models d’IA que fas servir passen a ser intercanviables. El teu organisme continua sent teu, i només actua a través de 9xADN amb la teva aprovació. La [Nota 1 · Per què organismes digitals, i no orquestradors estàtics](https://9xadn.com/ca/signals/organismes-digitals-no-orquestradors/) ho explica a Signals.

### Memòria persistent i regles humanes de només lectura, amb inspiració de [Letta AI](https://docs.letta.com/guides/agents/memory-blocks)

[Letta AI](https://docs.letta.com/guides/agents/memory-blocks) va demostrar que els agents poden mantenir una memòria persistent compartida entre models i sessions, amb blocs de memòria que l’agent pot llegir però no editar. 9xADN porta aquesta idea al teu ordinador: memòria `.9x` compartida, historial versionat i regles humanes de només lectura que només tu pots editar al panell. Per comparar-los costat per costat, llegeix la [Nota 5 · 9xADN vs. Letta AI](https://9xadn.com/ca/signals/9xadn-vs-letta-ai/).

### Els assistents proposen, tu decideixes

A 9xADN, els assistents proposen, les reserves (leases) eviten que dos xoquin, els secrets es queden fora de la memòria i cada proposta que arriba a 9xADN espera la teva decisió al panell.

[Llegeix Signals: el quadern de marca i arquitectura de 9xADN](https://9xadn.com/ca/signals/)

Demo interactiva · Exemple: Plantilla inicial #1 · Multi-LLM Context

## Mira la Plantilla #1 en acció: una memòria, dos assistents

Aquesta demo mostra només un exemple del que pots construir dins de 9xADN: la Plantilla inicial #1, l’organisme Multi-LLM Context («Canvia d’IA, no de criteri.»), amb dades d’exemple (projecte Tramuntana). No es connecta a cap assistent ni desa res: reprodueix, pas a pas, el que fa aquest organisme al teu ordinador.

Simulació amb dades d’exemple del projecte Tramuntana. Escena 1: Claude Desktop desa un criteri a la memòria compartida .9x. Escena 2: Grok Build llegeix aquesta nota sense copiar i enganxar. Escena 3: Grok Build proposa substituir «formació en IA» per «programa d’adopció de la IA» i tu tries Aprova, Rebutja o Pausa.

Escena 1 · Desa un criteri amb Claude

Memòria compartida · projecte Tramuntana

«To de la proposta Tramuntana: clar, directe i sense exageracions.»

Desada per Claude Desktop · editable

Claude Desktop desa a la memòria compartida un criteri de redacció del projecte Tramuntana. La nota queda al teu ordinador, i la pots llegir i editar.

Següent: canvia a Grok Build →

Escena 2 · Canvia a Grok Build

Memòria compartida · projecte Tramuntana

«To de la proposta Tramuntana: clar, directe i sense exageracions.»

Desada per Claude Desktop · editable

Obres Grok Build i li demanes que continuï la proposta Tramuntana. Grok Build llegeix el mateix criteri de la memòria compartida, sense que hagis de copiar i enganxar res.

Següent: decideix →

Escena 3 · Decideix

Grok Build et proposa un canvi concret. No s’aplica res fins que tu decideixes.

GB**Grok Build** · proposa una acció

«Substituir “formació en IA” per “programa d’adopció de la IA” a la proposta Tramuntana»

✓ AprovaRebutjaPausa

✓ Has aprovat aquesta proposta

En aquesta simulació no s’aplica cap canvi. A l’app real, 9xADN registra el teu sí per a aquesta proposta concreta; no dona permís per a res més.

Torna a començar[Descarrega 9xADN](https://9xadn.com/ca/xen-node/#descarrega)

✕ Has rebutjat aquesta proposta

El canvi no s’aplica a través de 9xADN. La nota de Tramuntana continua a la memòria compartida.

Torna a començar[Descarrega 9xADN](https://9xadn.com/ca/xen-node/#descarrega)

❚❚ Coordinació pausada

Mentre la coordinació està pausada, 9xADN rebutja les escriptures, les reserves i les propostes que li arriben a través de 9xADN, i aquesta proposta continua pendent. La pausa no tanca Grok Build.

Torna a començar[Descarrega 9xADN](https://9xadn.com/ca/xen-node/#descarrega)

Simulació amb dades d’exemple del projecte Tramuntana. Escena 1: Claude Desktop desa un criteri a la memòria compartida .9x. Escena 2: Grok Build llegeix aquesta nota sense copiar i enganxar. Escena 3: Grok Build proposa substituir «formació en IA» per «programa d’adopció de la IA» i tu tries Aprova, Rebutja o Pausa.

En poques paraules

## Què és 9xADN? El creador i gestor dels teus organismes digitals personals (.9x)

9xADN és un programa local petit per a Windows, macOS i Linux que s’obre amb un doble clic i mostra el panell al navegador. A la v0.04.2 crees organismes digitals des de zero o des d’una plantilla inicial, canvies d’un a l’altre i els pauses, hibernes, exportes o elimines. Cada organisme té el seu nom, la seva missió, les seves regles humanes de només lectura i la seva memòria en fitxers `.9x` locals.

Els assistents es connecten a l’organisme actiu a través d’MCP, el protocol obert que permet que aplicacions d’IA d’escriptori com Claude Desktop i Grok Build es connectin a eines locals. Al panell aproves o rebutges el que et proposen a través de 9xADN.

9xADN no té cap núvol obligatori. Des de la v0.04.1, l’app d’escriptori envia per defecte 5 esdeveniments d’ús anònims a Umami Cloud, sense cap dada personal. Els pots desactivar amb un clic al peu del panell, o amb DO_NOT_TRACK=1 o XEN_TELEMETRIA=0. El que envies a un assistent remot, com Claude o ChatGPT, continua anant a aquell proveïdor com sempre.

Pas a pas

## Com funciona la Plantilla #1 (Multi-LLM Context) dins de 9xADN

Així és com la Plantilla inicial #1, l’organisme Multi-LLM Context, connecta els teus assistents dins de 9xADN. Tres passos: connecta, comparteix i decideix. Tu continues decidint què s’aplica a través de 9xADN.

1. **Connecta**

   Connecta Claude Desktop, Grok Build o un altre assistent d’escriptori compatible a 9xADN. La configuració guiada ho fa amb un clic i desa una còpia de seguretat de la configuració de l’assistent.
2. **Comparteix**

   Els assistents llegeixen i desen notes a la memòria compartida, i poden reservar un recurs abans de treballar-hi perquè dos no es trepitgin.
3. **Decideix**

   Quan un assistent proposa una acció a través de 9xADN, la veus al panell i l’aproves o la rebutges. Amb «Pausa la coordinació» atures temporalment tota la coordinació que passa per 9xADN.

Transparència

## Què no és 9xADN?

- **No és un antivirus ni un bloqueig del sistema operatiu.** La teva aprovació només cobreix el que els assistents proposen a través de 9xADN. Si un assistent té accés directe al disc fora de 9xADN, el sistema no l’atura.
- **«Pausa la coordinació» no tanca els teus assistents.** Mentre és actiu, 9xADN rebutja les escriptures, les reserves i les propostes que li arriben dels assistents.
- **No és una eina de còpies de seguretat de carpetes.** Les carpetes són només el lloc on viuen les teves dades; el valor són els teus organismes: la seva memòria, les seves regles i la teva aprovació.
- **No és un núvol.** No hi ha cap núvol obligatori. Des de la v0.04.1, l’app d’escriptori envia per defecte 5 esdeveniments d’ús anònims a Umami Cloud; els pots desactivar amb un clic. El que envies a una IA remota arriba a aquell proveïdor com sempre.
- **La governança personalitzada encara no viatja amb la sincronització.** A la v0.04.2, la sincronització xifrada d’extrem a extrem entre els teus dispositius cobreix tots els organismes, incloent-hi les marques de només lectura, el projecte, les regles humanes, els camps temporals i els esborrats. La governança declarativa personalitzada encara no viatja amb aquesta sincronització: a l’altre dispositiu s’aplica la governança per defecte de la plantilla d’origen.

Nou · versió de proves

## Descarrega 9xADN v0.04.2

El programa local de 9xADN per a Windows, macOS i Linux. Versió de proves, sense signatura de codi: Windows o macOS poden mostrar-te un avís la primera vegada.

[Descarrega per a Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/xen-node-windows-amd64.exe)[Tria la descàrrega per al teu Mac](https://9xadn.com/ca/xen-node/#descarrega)[Descarrega per a Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/9xADN-linux-amd64.deb)

Mac amb processador Intel: [versió Intel](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/9xADN-macos-intel.zip). Altres Linux (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/9xADN-linux-amd64.tar.gz). [Com instal·lar-lo pas a pas](https://9xadn.com/ca/xen-node/#descarrega) i comprovar la suma SHA-256.

Preguntes freqüents

## Preguntes sobre 9xADN

### Què és 9xADN?

9xADN és el creador i gestor dels teus organismes digitals personals (.9x): una app local per a Windows, macOS i Linux. A la v0.04.2 pots crear, canviar, pausar, hibernar, exportar i governar organismes, amb regles humanes de només lectura i un panell on aproves o rebutges el que els assistents et proposen a través de 9xADN. És una versió de proves gratuïta.

### Què és un organisme digital a 9xADN?

Un organisme digital personal .9x és una entitat local amb un nom, una missió, regles humanes de només lectura i la seva pròpia memòria. El crees des de zero o des d’una plantilla inicial, i des del panell el pots canviar, pausar, hibernar, exportar o eliminar. Viu al teu ordinador i només actua amb la teva aprovació. No és un organisme digital en el sentit de la vida artificial (programes que es repliquen sols, com Avida o Tierra): un organisme `.9x` són dades i regles, mai codi que es copia a si mateix.

### Quines són les plantilles inicials?

La v0.04.2 inclou tres plantilles inicials: Multi-LLM Context («Canvia d’IA, no de criteri.»), Project / Client Guardian i Personal Sentinel. Pots crear un organisme a partir de qualsevol d’elles amb un clic.

### Què inclou una plantilla .9x exportada?

L’exportació genera un fitxer .9x-template.json amb el nom, la missió, la plantilla d’origen, les regles humanes, les regles de governança opcionals i les metadades de format de l’organisme. Mai no inclou notes privades, memòria, historial ni secrets. Pots importar una plantilla .9x amb un clic: 9xADN en comprova el format i la mida (64 KiB com a màxim) i rebutja els secrets.

### Què són les regles humanes de només lectura?

Són regles que només tu pots crear, editar o esborrar al panell. Els assistents les reben a través d’MCP marcades com a només lectura i no les poden canviar.

### Què passa si un organisme està pausat o hibernat?

Si l’organisme actiu està pausat o hibernat, 9xADN rebutja les escriptures a la memòria, les reserves i les propostes d’acció que li arriben a través d’MCP.

### La sincronització entre dispositius cobreix tots els organismes?

Sí. A la v0.04.2, la sincronització xifrada d’extrem a extrem entre els teus dispositius cobreix tots els organismes, incloent-hi les marques de només lectura, el projecte, les regles humanes, els camps temporals i els esborrats, i respecta els organismes pausats o hibernats. Un límit: la governança declarativa personalitzada encara no viatja amb aquesta sincronització, de manera que a l’altre dispositiu s’aplica la governança per defecte de la plantilla d’origen.

### Què és MCP?

MCP és el protocol obert que permet que aplicacions d’IA d’escriptori com Claude Desktop i Grok Build es connectin a eines locals. 9xADN el fa servir perquè els assistents compatibles puguin llegir i desar la memòria compartida i proposar-te accions perquè les aprovis.

### 9xADN és un servidor de memòria MCP?

Sí, i més. 9xADN executa un servidor MCP (Model Context Protocol) local al teu ordinador, amb 7 eines per a l’estat, la memòria compartida, les reserves i les aprovacions. Claude Desktop, Grok Build i altres assistents amb MCP local llegeixen i desen la mateixa memòria .9x. A més d’aquesta memòria, 9xADN hi afegeix regles humanes de només lectura que els assistents no poden editar i un panell on aproves o rebutges el que proposen.

### Funciona amb ChatGPT o Gemini?

9xADN funciona directament amb Claude Desktop, Grok Build i qualsevol assistent d’escriptori compatible amb servidors MCP locals. ChatGPT web i Gemini web avui no tenen connexió MCP local directa. Allà, fes servir el botó d’un clic «Copia resum en Markdown» del panell i enganxa el resum al xat.

### És gratuït? És codi obert?

És una versió de proves gratuïta (v0.04.2). El codi font és públic a github.com/qtorb/9xadn; de moment tots els drets són reservats i encara no s’ha triat llicència.

### En què es diferencia 9xADN d’un orquestrador d’agents?

Un orquestrador d’agents encadena passos, prompts i eines dins d’una app o d’un núvol, i aquest flux es queda enrere quan canvies d’app, de model o de proveïdor. 9xADN és el creador i gestor local dels teus organismes digitals personals (.9x): cada organisme conserva el seu nom, la seva missió, la seva memòria i les seves regles humanes de només lectura als teus propis dispositius, els models d’IA que hi treballen són intercanviables i cada acció que els assistents proposen a través de 9xADN espera la teva aprovació.

### 9xADN és el mateix que Multi-LLM Context?

No. Multi-LLM Context («Canvia d’IA, no de criteri.») és la Plantilla inicial #1, un exemple del que pots crear dins de 9xADN: un organisme que comparteix criteris, regles humanes de només lectura i aprovacions MCP entre Claude Desktop, Grok Build i altres assistents MCP locals. 9xADN és el lloc local on crees, repliques i governes organismes digitals, i inclou tres plantilles inicials.

### En què es diferencia de la memòria integrada de cada IA?

Cada IA guarda la seva memòria dins del seu propi servei. Un organisme digital de 9xADN guarda la teva memòria, la missió i les regles humanes en fitxers .9x locals al teu ordinador, perquè diversos assistents puguin llegir i actualitzar el mateix context i el teu criteri continuï sent teu quan canviïs d’IA.

### L’assistent la llegeix automàticament?

Depèn de l’assistent. Alguns la llegeixen quan és rellevant; també li pots demanar directament que consulti la teva memòria de 9xADN.

### Està xifrada al disc?

Es guarda localment al teu ordinador i no s’envia a cap servidor de 9xADN. Quan sincronitzes entre els teus dispositius, les dades viatgen xifrades d’extrem a extrem. Els fitxers locals depenen del xifratge de disc del teu sistema operatiu (FileVault, BitLocker o LUKS).

### Com el desinstal·lo?

Tanca 9xADN, desconnecta els assistents des del panell (o restaura la còpia de seguretat de configuració .9xadn.bak) i elimina l’app o el programa i la carpeta de dades locals.

### Què fa el botó «Pausa la coordinació»?

Pausa la coordinació: mentre és actiu, 9xADN rebutja les escriptures a la memòria compartida, les reserves de recursos i les propostes d’acció que li arriben dels assistents.

### Les meves dades surten del meu ordinador?

Els teus organismes, la seva memòria i les seves regles es queden al teu ordinador, i 9xADN no té cap núvol obligatori. Des de la v0.04.1, l’app d’escriptori envia per defecte 5 esdeveniments d’ús anònims a Umami Cloud (inici de l’app, organisme creat, assistent connectat, sincronització aparellada, plantilla exportada), mai noms d’organismes, rutes de fitxers, regles ni contingut de la memòria. Els pots desactivar amb un clic al peu del panell, o amb DO_NOT_TRACK=1. Si sincronitzes entre els teus dispositius, les dades viatgen xifrades d’extrem a extrem per una carpeta que ja sincronitzis. El que envies a un assistent remot, com Claude o ChatGPT, continua anant a aquell proveïdor com sempre.
