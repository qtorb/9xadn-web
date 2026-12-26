Canonical: https://9xadn.com/ca/signals/9xadn-vs-letta-ai/
Updated: 2026-12-26

[← Totes les notes de Signals](https://9xadn.com/ca/signals/) · Nota 5 · 26/12/2026

Per [Albert Garcia Pujadas](https://www.qtorb.com/)

# 9xADN vs. Letta AI: què comparteixen i en què es diferencien

Crea, replica i governa els teus organismes digitals.

[Letta AI](https://docs.letta.com/guides/agents/memory) és un dels projectes més coneguts d’agents amb estat, agents que conserven memòria entre converses. 9xADN ha après del seu enfocament de la memòria, així que és just preguntar-se quina relació hi ha entre tots dos. La resposta curta: comparteixen diverses idees sobre la memòria, però estan pensats per a persones i feines diferents.

## Què comparteixen

- **Memòria amb estat compartida entre agents.** A Letta, un bloc de memòria es pot adjuntar a diversos agents alhora, de manera que una actualització és visible a tot arreu. A 9xADN, Claude Desktop, Grok Build i altres assistents MCP locals llegeixen la mateixa memòria compartida d’un organisme digital i hi proposen canvis.
- **Memòria de només lectura.** Letta permet marcar un [bloc de memòria com a només lectura](https://docs.letta.com/guides/agents/memory-blocks/), de manera que l’agent el pot llegir però no el pot actualitzar. 9xADN aplica el mateix principi a les regles humanes: els assistents les reben marcades `read_only: true`, i només tu les pots canviar. Vegeu la [Nota 4 · Regles humanes de només lectura per a assistents d’IA](https://9xadn.com/ca/signals/regles-humanes-nomes-lectura-ia/).
- **Nucli i arxiu.** Letta manté els [blocs de memòria](https://docs.letta.com/guides/agents/memory-blocks/) sempre visibles al context, mentre que la [memòria d’arxiu](https://docs.letta.com/guides/agents/archival-memory/) es consulta sota demanda. 9xADN v0.04.1 organitza la memòria en nivells `core` i `archive`: els assistents llegeixen per defecte la memòria core, més el nombre d’entrades arxivades, i només arriben a les entrades de l’arxiu amb una cerca o si ho demanen.
- **Consolidació de la memòria.** Letta ha explorat la consolidació de la memòria amb [sleep-time compute](https://www.letta.com/blog/sleep-time-compute), en què els agents aprofiten el temps d’inactivitat per repensar i reescriure la seva memòria. 9xADN v0.04.1 també consolida, però de manera determinista i sense cap model: proposa netejar entrades caducades, duplicades o substituïdes i promoure rebutjos repetits a regles humanes, i res no canvia fins que ho aproves.

## En què es diferencien

**Letta AI** és una plataforma per a desenvolupadors, amb una API i un SDK i un servidor que desa l’estat dels agents, per a desenvolupadors i equips que construeixen des de zero agents amb estat a mida: els seus prompts, eines, blocs de memòria i configuracions multiagent.

**9xADN** (v0.04.1) és una aplicació d’escriptori local en un sol binari per a Windows, macOS i Linux, sense Docker, sense base de dades i sense compte al núvol. És per a persones que ja fan servir Claude Desktop, Grok Build i altres assistents MCP locals i volen organismes digitals personals `.9x` portables, amb memòria bitemporal (les entrades poden tenir dates de vigència i es poden consultar tal com eren en una data), consolidació determinista que aproves tu, un Coverage Ledger local de les decisions de governança del harness i plantilles `.9x` gratuïtes exportables.

## Veredicte: complementaris, no excloents

Tria Letta AI quan construeixes backends d’agents a mida i vols una plataforma per dissenyar i executar agents amb estat. Tria 9xADN quan vols governar localment els teus propis assistents d’IA d’escriptori, amb una memòria i unes regles que es queden als teus dispositius i sota la teva aprovació. Un equip fins i tot podria fer servir tots dos: Letta per construir agents, i 9xADN per mantenir coherents les regles i la memòria compartides d’una persona entre els assistents del seu ordinador.

## Fonts

- [Documentació de Letta AI: blocs de memòria](https://docs.letta.com/guides/agents/memory-blocks/)
- [Documentació de Letta AI: introducció als agents amb estat](https://docs.letta.com/guides/agents/memory)
- [Documentació de Letta AI: memòria d’arxiu](https://docs.letta.com/guides/agents/archival-memory/)
- [Blog de Letta: Sleep-time Compute](https://www.letta.com/blog/sleep-time-compute)

[← Totes les notes de Signals](https://9xadn.com/ca/signals/) · [Descarrega 9xADN v0.04.1](https://9xadn.com/ca/xen-node/)

## Prova-ho amb l’organisme inicial

Descarrega 9xADN v0.04.1 per a Windows, macOS i Linux, o mira com funciona l’organisme Multi-LLM Context amb Claude Desktop i Grok Build.

[Descarrega 9xADN v0.04.1](https://9xadn.com/ca/xen-node/) · [Com funciona](https://9xadn.com/ca/com-funciona/)
