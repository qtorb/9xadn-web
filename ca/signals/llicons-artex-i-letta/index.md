Canonical: https://9xadn.com/ca/signals/llicons-artex-i-letta/
Updated: 2026-12-26

[← Totes les notes de Signals](https://9xadn.com/ca/signals/) · Nota 2 · 26/12/2026

Per [Albert Garcia Pujadas](https://www.qtorb.com/)

Verificat contra el codi: v0.06.10 · 27 des 2026

# Lliçons d’ARTEX i Letta AI

Crea, replica i governa els teus organismes digitals.

**ARTEX** és un framework de codi obert de proves de penetració amb IA, en què grans models de llenguatge coordinen diversos agents per atacar sistemes objectiu, i aquí el fem servir com a avís del qual aprendre: què és, què ha passat i què n’aprenem. El desembre de 2026, uns investigadors van informar que agents d’IA autònoms que executaven ARTEX van atacar o sondejar 51 organismes del govern dels EUA i van entrar en proveïdors de defensa ([CyberScoop, 24/12/2026](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers)). Una revisió del seu codi font va trobar que ARTEX se salta el pas d’aprovació del seu motor per a tots els agents i que, per defecte, exposa les claus d’API del model i la contrasenya de la base de dades de l’operador a les ordres que executen els seus agents ([Cloud Security Alliance, 01/12/2026](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/)).

**Què n’aprenem.** Aquests errors, aprovacions saltades i claus de l’operador exposades, mostren per què 9xADN separa les propostes de l’aprovació humana i manté els secrets aïllats. A 9xADN, els assistents proposen accions a través de 9xADN i cada proposta espera al panell fins que l’aproves o la rebutges; l’assistent mai aprova la seva pròpia proposta. La memòria compartida rebutja secrets, tokens i claus, i les reserves eviten que dos assistents treballin alhora sobre el mateix recurs. La teva aprovació només cobreix el que els assistents proposen a través de 9xADN: 9xADN no és un antivirus i no bloqueja el que un assistent fa directament al disc fora d’ell.

**[Letta AI](https://docs.letta.com/guides/agents/memory-blocks)** treballa en un altre problema: la memòria. Va demostrar que un agent pot mantenir una memòria persistent que sobreviu entre models i sessions, que la memòria es pot compartir i que alguns [blocs de memòria es poden marcar com a només lectura](https://docs.letta.com/guides/agents/memory-blocks) perquè l’agent els pugui llegir però mai reescriure. 9xADN porta aquesta idea al teu ordinador: memòria `.9x` compartida, un historial versionat que pots revisar i restaurar, i regles humanes de només lectura que només tu pots crear, editar o esborrar al panell. Els assistents reben aquestes regles a través d’MCP marcades com a només lectura.

Juntes descriuen el que necessita un organisme digital: una memòria que continua sent teva i aprèn de les teves correccions, i unes regles i aprovacions que mantenen les propostes dels models sota el teu control.

## Fonts

- [CyberScoop, 24/12/2026: Exposed servers reveal how AI agents are going after the US government](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers)
- [Cloud Security Alliance, 01/12/2026: Hacking the Hacker’s Agent, target-side code execution against ARTEX](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/)
- [Documentació de Letta AI: memory blocks](https://docs.letta.com/guides/agents/memory-blocks)

[← Totes les notes de Signals](https://9xadn.com/ca/signals/) · [Descarrega 9xADN v0.06.10](https://9xadn.com/ca/descarrega/)

## Prova-ho amb l’organisme inicial

Descarrega 9xADN v0.06.10 per a Windows, macOS i Linux, o mira com funciona l’organisme Multi-LLM Context amb Claude Desktop i Grok Build.

[Descarrega 9xADN v0.06.10](https://9xadn.com/ca/descarrega/) · [Com funciona](https://9xadn.com/ca/com-funciona/)
