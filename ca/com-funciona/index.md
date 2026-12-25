Canonical: https://9xadn.com/ca/com-funciona/
Updated: 2026-12-25

# Com funciona 9xADN per dins

Avui, 9xADN és **xen-node v0.02.7**: la memòria local compartida i el panell de control per als teus assistents d’IA. Els assistents (Claude Desktop, Grok Build i altres clients MCP) es connecten al seu servidor MCP local, comparteixen una memòria en brots `.9x` al teu ordinador i et proposen accions. Al panell Hub veus qui fa què, i ets tu qui aprova, rebutja o pausa.
[Descarrega xen-node v0.02.7 ](https://9xadn.com/ca/xen-node/)[Veure la demo interactiva](https://9xadn.com/ca/#demo-hub)

Arquitectura hexagonal (ports i adaptadors). El nucli no sap d’on venen les dades ni on es guarden: rep peticions pels ports i aplica les regles.

D’un cop d’ull

## Com treballen junts els teus assistents amb 9xADN

Exemple: Claude Desktop desa un criteri a la memòria compartida i Grok Build el vol aplicar. 9xADN, al teu ordinador, t’ensenya la proposta i espera la teva decisió.

9xADN · El teu ordinador
9x1 acció espera el teu sí

C**Claude Desktop**Ha desat un criteri a la memòria compartida
Cu**Grok Build**Espera el teu sí per aplicar-lo
+**+ Altres clients MCP**Es connecten al mateix node local

Comparteix memòria
Llegeix la memòria
Demana permís

9x — Al teu ordinador.9x local

- Memòria compartida

- Espera el teu sí

1Pendent de la teva decisió

Cu**Grok Build** · proposa una acció

«Aplicar el criteri que Claude ha desat a la memòria compartida»
Rebutja✓ AprovaPausa

Diagrama d’exemple: Claude Desktop desa un criteri a la memòria compartida .9x de 9xADN, al teu ordinador. Grok Build llegeix aquesta memòria i demana permís per aplicar el criteri. La proposta apareix al panell, on tu decideixes: Aprova, Rebutja o Pausa. Altres clients MCP es poden connectar al mateix node local.

Pas a pas

## Tres passos: connecta, comparteix i decideix

És com un control de trànsit aeri, no com una presó: 9xADN no mata processos ni bloqueja el sistema operatiu. Els assistents que es connecten al seu servidor MCP local hi proposen les accions, i ets tu qui decideix.
7eines MCP

Estat, memòria compartida (llegir i desar), reserves d’intenció (reclamar i alliberar) i accions (proposar i consultar l’estat).1panell per decidir

El Hub visual mostra els assistents connectats al teu node local i les propostes que esperen el teu sí: Aprova, Rebutja o Pausa.0núvols obligatoris

La memòria `.9x` viu al teu ordinador. 9xADN no té telemetria.

1. **Connecta**

Vincula els teus clients MCP (Claude Desktop, Grok Build…) al servidor MCP local de 9xADN. El servidor ofereix 7 eines MCP: estat, llegir i desar la memòria, reclamar i alliberar reserves, i proposar accions i consultar-ne l’estat.

2. **Comparteix**

Els assistents llegeixen i desen la memòria compartida `.9x`, i reserven un recurs amb un lease d’intenció abans de treballar-hi perquè dos no es trepitgin. Cada entrada registra quin agent l’ha escrita, des de quin dispositiu i quan.

3. **Decideix**

Quan un assistent proposa una acció, la veus al panell i l’aproves o la rebutges. L’assistent mai no l’aprova. Amb «Pausa la coordinació» atures temporalment tota la coordinació que passa per 9xADN.

El panell

## El panell Hub: veure, aprovar i pausar

### El Hub visual

Les targetes dels assistents que fan servir la porta MCP envolten el node «9xADN · El teu ordinador». Les línies turquesa indiquen memòria o activitat; l’ambre discontinu, que una acció espera el teu sí; el gris, que la coordinació està pausada.

### Aprova o Rebutja

Sota el Hub hi ha la franja d’aprovacions. Cada proposta hi espera la teva decisió, d’un sol ús. Si no hi ha res pendent, ho diu: «Tot al dia · Cap acció pendent».

### Pausa la coordinació

El botó de pausa és sempre a dalt. Mentre és actiu, 9xADN rebutja les escriptures a la memòria compartida, les reserves i les propostes que li arriben pel MCP. No tanca els teus assistents.

### Tanca 9xADN

Al final, «Tanca 9xADN» demana confirmació i atura el programa de manera ordenada, sense terminal.

### Quatre pestanyes secundàries

Memòria compartida (.9x), reserves i activitat, carpetes i sincronització, i connectar assistents (MCP): tot el detall, sense embrutar la vista principal.

L’arquitectura

## Per sota, un organisme de brots .9x

La memòria de 9xADN viu en brots `.9x`: peces petites amb identitat pròpia que es poden verificar i replicar entre els teus propis dispositius. Per això la teva memòria és local i teva, i no depèn del núvol d’un sol proveïdor d’IA.

### Nucli hexagonal en Go

El nucli i els casos d’ús són en Go, amb la biblioteca estàndard, i parlen amb la resta només a través de ports: el servidor MCP, el panell, els fitxers i la bústia de sincronització.

### Xifrat d’extrem a extrem

Si sincronitzes entre els teus dispositius, els brots `.9x` es xifren per a cada node destinatari amb X25519 i es signen amb Ed25519, i viatgen per una carpeta que ja sincronitzis.

### Registre encadenat amb SHA-256

Cada entrada del registre enllaça amb l’anterior mitjançant el seu hash SHA-256, de manera que es pot comprovar que no s’ha alterat ni truncat.

### Secrets fora

La memòria compartida refusa secrets, tokens i claus, i els tokens de les reserves no viatgen en la sincronització.

La visió dels organismes digitals i el laboratori obert continuen a la demo interactiva del panell de brots i a Signals.
[Demo interactiva del panell de brots ](https://9xadn.com/beta/brots/)[El laboratori, a Signals ](https://9xadn.com/ca/signals/)

Transparència

## Què no fa 9xADN

- **No és un antivirus ni un bloqueig del sistema operatiu.** El control és cooperatiu: només governa el que passa pel seu servidor MCP. Si un assistent té accés directe al disc fora de 9xADN, el sistema no l’atura.

- **«Pausa la coordinació» no tanca els teus assistents.** Pausa la coordinació: mentre és actiu, 9xADN rebutja les escriptures, les reserves i les propostes que li arriben pel MCP.

- **No és un núvol.** No hi ha cap núvol obligatori ni telemetria, però el que envies a un assistent remot, com Claude o ChatGPT, continua anant a aquell proveïdor com sempre.

- **No està signat.** La v0.02.7 és una versió de proves sense signatura de codi: Windows o macOS poden mostrar-te un avís la primera vegada que l’obris.

---
Beta amb compte: t’aviso quan obri https://9xadn.com/ca/com-funciona/#llista · hola@9xadn.com
