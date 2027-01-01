Canonical: https://9xadn.com/es/signals/9xadn-vs-letta-ai/
Updated: 2026-12-26

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · Nota 5 · 26/12/2026

Por [Albert Garcia Pujadas](https://www.qtorb.com/)

Verificado contra el código: v0.06.10 · 27 dic 2026

# 9xADN vs. Letta AI: qué comparten y en qué se diferencian

Crea, replica y gobierna tus organismos digitales.

[Letta AI](https://docs.letta.com/guides/agents/memory) es uno de los proyectos más conocidos de agentes con estado, agentes que conservan memoria entre conversaciones. 9xADN ha aprendido de su enfoque de la memoria, así que es justo preguntarse qué relación hay entre ambos. La respuesta corta: comparten varias ideas sobre la memoria, pero están pensados para personas y trabajos distintos.

## Qué comparten

- **Memoria con estado compartida entre agentes.** En Letta, un bloque de memoria se puede adjuntar a varios agentes a la vez, de modo que una actualización es visible en todas partes. En 9xADN, Claude Desktop, Grok Build y otros asistentes MCP locales leen la misma memoria compartida de un organismo digital y proponen cambios en ella.
- **Memoria de solo lectura.** Letta permite marcar un [bloque de memoria como solo lectura](https://docs.letta.com/guides/agents/memory-blocks/), de modo que el agente puede leerlo pero no puede actualizarlo. 9xADN aplica el mismo principio a las reglas humanas: los asistentes las reciben marcadas `read_only: true`, y solo tú puedes cambiarlas. Consulta la [Nota 4 · Reglas humanas de solo lectura para asistentes de IA](https://9xadn.com/es/signals/reglas-humanas-solo-lectura-ia/).
- **Núcleo y archivo.** Letta mantiene los [bloques de memoria](https://docs.letta.com/guides/agents/memory-blocks/) siempre visibles en el contexto, mientras que la [memoria de archivo](https://docs.letta.com/guides/agents/archival-memory/) se consulta bajo demanda. 9xADN v0.06.10 organiza la memoria en niveles `core` y `archive`: los asistentes leen por defecto la memoria core, más el número de entradas archivadas, y solo llegan a las entradas del archivo con una búsqueda o si lo piden.
- **Consolidación de la memoria.** Letta ha explorado la consolidación de la memoria con [sleep-time compute](https://www.letta.com/blog/sleep-time-compute), en la que los agentes aprovechan el tiempo de inactividad para repensar y reescribir su memoria. 9xADN v0.06.10 también consolida, pero de forma determinista y sin ningún modelo: propone limpiar entradas caducadas, duplicadas o sustituidas y promover rechazos repetidos a reglas humanas, y nada cambia hasta que lo apruebas.

## En qué se diferencian

**Letta AI** es una plataforma para construir, ejecutar y gestionar agentes con estado, pensada para desarrolladores y equipos que diseñan agentes a medida: sus prompts, herramientas, memoria y configuraciones multiagente. Para ser justos, Letta ya se ejecuta en local: su CLI puede ejecutar agentes dentro del mismo proceso, con todo el estado del agente en el dispositivo y sin ninguna cuenta de Letta obligatoria, además de su App Server autoalojado y de Letta Cloud. Su memoria a largo plazo es [MemFS](https://docs.letta.com/concepts/memfs/), un sistema de archivos de memoria basado en Git, formado por archivos Markdown con historial de versiones completo.

**9xADN** (v0.06.10) es una aplicación de escritorio local en un solo binario para Windows, macOS y Linux, sin Docker, sin base de datos y sin cuenta en la nube. Es para personas que ya usan Claude Desktop, Grok Build y otros asistentes MCP locales y quieren organismos digitales personales `.9x` portables, con memoria bitemporal (las entradas pueden tener fechas de vigencia y consultarse tal como eran en una fecha), consolidación determinista que apruebas tú, un Coverage Ledger local de las decisiones de gobernanza del harness y plantillas `.9x` gratuitas exportables.

|  | 9xADN | Letta AI |
| --- | --- | --- |
| **Ejecución local** | Sí (un solo binario local + servidor MCP) | Sí (CLI / servidor local) |
| **Objeto gestionado** | Organismo digital personal `.9x` | Agente Letta con estado |
| **Uso principal** | Compartir memoria y reglas humanas entre asistentes de escritorio existentes (Claude Desktop, Grok Build, etc.) | Construir, ejecutar y gestionar agentes con estado |
| **Gobernanza** | Reglas humanas de solo lectura, acceso mínimo por asistente y aprobaciones MCP en un panel local | Depende del modo del agente y de la configuración del desarrollador |

## ¿Buscas una alternativa local a Letta AI?

Si lo que quieres son agentes con estado que se ejecuten en tu ordenador, Letta ya lo ofrece: su CLI local mantiene el estado del agente en el dispositivo, no necesita ninguna cuenta de Letta y guarda la memoria en un MemFS basado en Git. En ese sentido, no hace falta una alternativa a Letta para ejecutar agentes en local.

9xADN responde a una necesidad distinta. No construye ni ejecuta agentes propios. Es una app local y un servidor MCP que permite que los asistentes de escritorio que ya usas, como Claude Desktop y Grok Build, compartan una misma memoria y un mismo conjunto de reglas humanas de solo lectura, y los cambios propuestos a través de 9xADN esperan tu aprobación en un panel local.

Ambos son complementarios cuando construyes agentes con estado con Letta y también quieres que los asistentes de tu ordenador respeten la misma memoria y las mismas reglas. Elige Letta cuando tu trabajo es construir, ejecutar y gestionar agentes con estado. Elige 9xADN cuando tu trabajo es gobernar localmente asistentes de escritorio existentes, con reglas humanas que solo tú puedes editar.

## Veredicto: complementarios, no excluyentes

Elige Letta AI cuando construyes backends de agentes a medida y quieres una plataforma para diseñar y ejecutar agentes con estado. Elige 9xADN cuando quieres gobernar localmente tus propios asistentes de IA de escritorio, con una memoria y unas reglas que se quedan en tus dispositivos y bajo tu aprobación. Un equipo incluso podría usar ambos: Letta para construir agentes, y 9xADN para mantener coherentes las reglas y la memoria compartidas de una persona entre los asistentes de su ordenador.

## Fuentes

- [Documentación de Letta AI: bloques de memoria](https://docs.letta.com/guides/agents/memory-blocks/)
- [Documentación de Letta AI: introducción a los agentes con estado](https://docs.letta.com/guides/agents/memory)
- [Documentación de Letta AI: memoria de archivo](https://docs.letta.com/guides/agents/archival-memory/)
- [Blog de Letta: Sleep-time Compute](https://www.letta.com/blog/sleep-time-compute)
- [Documentación de Letta: autoalojamiento y ejecución local](https://docs.letta.com/self-hosting/)
- [Documentación de Letta: MemFS](https://docs.letta.com/concepts/memfs/)

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · [Descarga 9xADN v0.06.10](https://9xadn.com/es/descarga/)

## Pruébalo con el organismo inicial

Descarga 9xADN v0.06.10 para Windows, macOS y Linux, o mira cómo funciona el organismo Multi-LLM Context con Claude Desktop y Grok Build.

[Descarga 9xADN v0.06.10](https://9xadn.com/es/descarga/) · [Cómo funciona](https://9xadn.com/es/como-funciona/)
