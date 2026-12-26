Canonical: https://9xadn.com/ca/signals/
Updated: 2026-12-26

# Signals

Crea, replica i governa els teus organismes digitals.

El quadern de marca i arquitectura de 9xADN: per què construïm organismes digitals, què prenem d’ARTEX i de Letta AI i on són els límits honestos.

Nota 1 · 26/12/2026

## Per què organismes digitals, i no orquestradors estàtics

La majoria de configuracions d’IA actuals són fluxos: una cadena de prompts, eines i passos muntada dins d’una app o d’un núvol. Funcionen fins que canvies d’app, de model o de proveïdor. Llavors el context, les regles i les decisions que has construït es queden enrere, tancats dins del producte d’algú altre.

Un organisme digital `.9x` parteix de l’altre extrem. És una entitat personal portable i xifrada que viu als teus propis dispositius. Té un nom, una missió, regles humanes i una memòria, i canvia a mesura que el corregeixes. Els models d’IA que el llegeixen i hi treballen són intercanviables: pots canviar d’IA sense perdre el teu criteri.

Per això 9xADN és un creador i gestor d’organismes digitals, i no un orquestrador més. A la v0.03.0 ja pots crear organismes des de zero o des d’una plantilla inicial, canviar d’un a l’altre, pausar-los, hibernar-los, exportar-los i eliminar-los, i governar des d’un sol panell el que els assistents proposen a través de 9xADN.

Un organisme no és lliure de fer el que vulgui. Viu només als teus dispositius autoritzats, replica dades `.9x` xifrades i mai executables, i tot el que es proposa a través de 9xADN espera la teva aprovació.

Nota 2 · 26/12/2026

## Sobre les espatlles d’ARTEX i Letta AI

9xADN es basa en dues línies públiques de treball sobre agents d’IA i memòria.

**Letta AI** va demostrar que un agent pot mantenir una memòria persistent que sobreviu entre models i sessions, que la memòria es pot compartir i que alguns blocs de memòria es poden marcar com a només lectura perquè l’agent els pugui llegir però mai reescriure. 9xADN porta aquesta idea al teu ordinador: memòria `.9x` compartida, un historial versionat que pots revisar i restaurar, i regles humanes de només lectura que només tu pots crear, editar o esborrar al panell. Els assistents reben aquestes regles a través d’MCP marcades com a només lectura.

**ARTEX** treballa des d’un altre angle: el model proposa, l’arnès fa complir. Separa el que un model sap del que pretén fer, fa servir reserves (leases) perquè la feina no xoqui, manté els secrets aïllats i demana evidències verificables. 9xADN segueix la mateixa línia en local: els assistents proposen accions a través de 9xADN, les reserves eviten que dos assistents treballin alhora sobre el mateix recurs, la memòria compartida rebutja secrets, tokens i claus, i cada proposta espera al panell fins que l’aproves o la rebutges.

Juntes descriuen el que necessita un organisme digital: una memòria que continua sent teva i aprèn de les teves correccions, i un arnès que manté les propostes dels models sota les teves regles.

Nota 3 · 26/12/2026

## Plantilles .9x gratuïtes exportables i límits honestos

Un organisme digital s’entén millor quan pots començar a partir d’un. La v0.03.0 inclou tres plantilles inicials:

- **Multi-LLM Context** · «Canvia d’IA, no de criteri.» Criteris compartits, regles humanes de només lectura i aprovacions MCP entre Claude Desktop, Grok Build i altres assistents MCP locals. Disponible avui.
- **Project / Client Guardian** · un organisme dedicat a un sol projecte o client, amb regles humanes per revisar preus, abast i decisions abans de lliurar res.
- **Personal Sentinel** · un organisme d’higiene local amb regles humanes per vigilar carpetes clau, mantenir els secrets fora de notes i fitxers compartits i demanar permís abans de canviar fitxers.

Qualsevol organisme es pot exportar com a fitxer `.9x-template.json` gratuït, i una plantilla es pot importar amb un clic. L’exportació només conté el nom, la missió i les regles humanes: mai notes privades, mai secrets. 9xADN comprova el format i la mida (64 KiB com a màxim) d’una plantilla importada i rebutja els secrets.

Replicar, a 9xADN, vol dir que dades `.9x` xifrades es mouen entre els teus propis dispositius autoritzats. Mai vol dir executables, i mai vol dir estendre’s a dispositius que no són teus. Avui, la sincronització entre els teus dispositius cobreix l’organisme inicial, Multi-LLM Context; la sincronització dels organismes addicionals vindrà després.

I els límits continuen sent els mateixos: 9xADN no és un antivirus i no bloqueja el que un assistent fa directament al disc fora de 9xADN. La teva aprovació cobreix el que els assistents proposen a través de 9xADN. La v0.03.0 és una versió de proves sense signatura de codi, i la validació en ordinadors Windows i macOS reals encara està pendent.

## Prova-ho amb l’organisme inicial

Descarrega 9xADN v0.03.0 per a Windows, macOS i Linux, o mira com funciona l’organisme Multi-LLM Context amb Claude Desktop i Grok Build.

[Descarrega 9xADN v0.03.0](https://9xadn.com/ca/xen-node/) · [Com funciona](https://9xadn.com/ca/com-funciona/)
