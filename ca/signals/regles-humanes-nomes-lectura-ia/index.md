Canonical: https://9xadn.com/ca/signals/regles-humanes-nomes-lectura-ia/
Updated: 2026-12-26

[← Totes les notes de Signals](https://9xadn.com/ca/signals/) · Nota 4 · 26/12/2026

Per [Albert Garcia Pujadas](https://www.qtorb.com/)

Verificat contra el codi: v0.06.10 · 27 des 2026

# Regles humanes de només lectura per a assistents d’IA

Crea, replica i governa els teus organismes digitals.

Si treballes amb més d’un assistent d’IA, per exemple Claude Desktop i Grok Build, sovint acaben compartint les mateixes notes i regles. El problema comença quan cada assistent també pot editar aquestes regles. Un assistent reformula una regla perquè encaixi amb la tasca que té al davant, un altre la «millora» més tard i un tercer llegeix el resultat com si l’haguessis escrit tu. Res no es trenca de manera visible. Les regles simplement deriven, sessió rere sessió, lluny del que vas decidir.

La solució és separar el que els assistents poden canviar del que només pots canviar tu. Els [blocs de memòria de Letta AI](https://docs.letta.com/guides/agents/memory-blocks) ho fan amb una marca `read_only`: els blocs es poden llegir i escriure per defecte, però quan un bloc és de només lectura, l’agent no el pot actualitzar. Letta ho proposa per a polítiques compartides que tots els agents han de llegir però cap no ha de reescriure. Aquesta idea va inspirar les regles humanes de només lectura de 9xADN.

## Com funcionen les regles humanes de només lectura a 9xADN v0.06.10

- **Desades amb l’organisme.** Cada organisme digital guarda les seves regles humanes a `organismes.json`, un fitxer local al teu ordinador.
- **Visibles per als assistents, marcades com a només lectura.** Quan un assistent crida `9x_memoria_llegeix`, rep les regles humanes de l’organisme actiu (o de l’organisme que demana), cadascuna marcada `read_only: true`.
- **Cap eina MCP no les pot escriure.** Cap eina del Model Context Protocol no pot crear, canviar ni esborrar una regla humana. Els assistents poden llegir les regles i se’ls demana que les respectin, però no les poden editar.
- **Només les edites tu.** Només tu pots crear, editar o esborrar regles humanes, al panell local.
- **Historial de versions.** Cada edició o esborrat que fas queda desat a `regles-historial.json`, amb el text d’abans i de després, perquè puguis revisar com ha canviat una regla. Aquest historial té un límit, no és il·limitat: `regles-historial.json` conserva com a màxim els 200 canvis més recents de tots els teus organismes i no passa de 128 KiB, i quan s’arriba a qualsevol dels dos límits s’eliminen els canvis més antics. El panell mostra els 20 canvis més recents de cada organisme.

## Qui pot fer què amb les regles humanes

| Actor | Què pot fer |
| --- | --- |
| **Persona (panell local)** | Llegir, crear, editar i esborrar regles humanes; pausar o hibernar organismes; aprovar o rebutjar els canvis que els assistents proposen a través d’MCP. |
| **Assistent d’IA connectat (per MCP local)** | Llegir les regles humanes, marcades `read_only: true`, i la vista de la memòria que té autoritzada, subjecta a l’accés mínim per assistent; proposar canvis amb `9x_accio_proposa`, que esperen la teva decisió; mai crear, editar ni esborrar regles humanes directament, perquè cap eina MCP no les pot escriure. |

Un límit que cal tenir present: aquesta protecció cobreix el que els assistents fan a través de 9xADN. Si un assistent escriu directament als fitxers del disc, fora de 9xADN, 9xADN no ho atura.

Per què han de ser les regles estrictament de només lectura per als assistents? En incidents reals amb agents, quan un agent pot escriure les seves pròpies regles permanents, una sola instrucció es pot convertir en una regla permanent que se salta les peticions d’aprovació futures. Mantenir les regles humanes editables només per tu, al panell local, evita aquest mode de fallada per disseny.

## De rebutjos repetits a una regla, amb la teva aprovació

Les regles sovint comencen com a correccions. Si rebutges dues vegades el mateix tipus de proposta, probablement aquest rebuig és una regla que encara no has escrit. La v0.04.0 afegeix una consolidació local determinista, sense cap model: 9xADN revisa la memòria i els descartes d’un organisme i proposa canvis. Detecta entrades caducades, duplicades o substituïdes, i rebutjos repetits (dos o més descartes amb el mateix resum o la mateixa condició «reconsidera si»), que proposa promoure a regla humana `read_only`.

La proposta apareix al panell, i res no canvia fins que prems Aplica o Descarta. Cap model de llenguatge en segon pla no reescriu les teves regles. Una IA connectada pot desar o actualitzar notes no protegides, però les notes protegides queden bloquejades. La regla només queda fixada quan tu decideixes que ho ha d’estar.

## Fonts

- [Documentació de Letta AI: blocs de memòria i blocs de només lectura](https://docs.letta.com/guides/agents/memory-blocks)

[← Totes les notes de Signals](https://9xadn.com/ca/signals/) · [Descarrega 9xADN v0.06.10](https://9xadn.com/ca/descarrega/)

## Prova-ho amb l’organisme inicial

Descarrega 9xADN v0.06.10 per a Windows, macOS i Linux, o mira com funciona l’organisme Multi-LLM Context amb Claude Desktop i Grok Build.

[Descarrega 9xADN v0.06.10](https://9xadn.com/ca/descarrega/) · [Com funciona](https://9xadn.com/ca/com-funciona/)
