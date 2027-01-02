Canonical: https://9xadn.com/es/signals/reglas-humanas-solo-lectura-ia/
Updated: 2026-12-26

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · Nota 4 · 26/12/2026

Por [Albert Garcia Pujadas](https://www.qtorb.com/)

Verificado contra el código: v0.06.12 · 27 dic 2026

# Reglas humanas de solo lectura para asistentes de IA

Crea, replica y gobierna tus organismos digitales.

Si trabajas con más de un asistente de IA, por ejemplo Claude Desktop y Grok Build, a menudo acaban compartiendo las mismas notas y reglas. El problema empieza cuando cada asistente también puede editar esas reglas. Un asistente reformula una regla para que encaje con la tarea que tiene delante, otro la «mejora» más tarde y un tercero lee el resultado como si lo hubieras escrito tú. Nada se rompe de forma visible. Las reglas simplemente derivan, sesión tras sesión, lejos de lo que decidiste.

La solución es separar lo que los asistentes pueden cambiar de lo que solo puedes cambiar tú. Los [bloques de memoria de Letta AI](https://docs.letta.com/guides/agents/memory-blocks) lo hacen con una marca `read_only`: los bloques se pueden leer y escribir por defecto, pero cuando un bloque es de solo lectura, el agente no puede actualizarlo. Letta lo propone para políticas compartidas que todos los agentes deben leer pero ninguno debe reescribir. Esa idea inspiró las reglas humanas de solo lectura de 9xADN.

## Cómo funcionan las reglas humanas de solo lectura en 9xADN v0.06.12

- **Guardadas con el organismo.** Cada organismo digital guarda sus reglas humanas en `organismes.json`, un archivo local en tu ordenador.
- **Visibles para los asistentes, marcadas como solo lectura.** Cuando un asistente llama a `9x_memoria_llegeix`, recibe las reglas humanas del organismo activo (o del organismo que pide), cada una marcada `read_only: true`.
- **Ninguna herramienta MCP puede escribirlas.** Ninguna herramienta del Model Context Protocol puede crear, cambiar ni borrar una regla humana. Los asistentes pueden leer las reglas y se les pide que las respeten, pero no pueden editarlas.
- **Solo las editas tú.** Solo tú puedes crear, editar o borrar reglas humanas, en el panel local.
- **Historial de versiones.** Cada edición o borrado que haces queda guardado en `regles-historial.json`, con el texto de antes y de después, para que puedas revisar cómo ha cambiado una regla. Este historial tiene un límite, no es ilimitado: `regles-historial.json` conserva como máximo los 200 cambios más recientes de todos tus organismos y no supera los 128 KiB, y cuando se alcanza cualquiera de los dos límites se eliminan los cambios más antiguos. El panel muestra los 20 cambios más recientes de cada organismo.

## Quién puede hacer qué con las reglas humanas

| Actor | Qué puede hacer |
| --- | --- |
| **Persona (panel local)** | Leer, crear, editar y borrar reglas humanas; pausar o hibernar organismos; aprobar o rechazar los cambios que los asistentes proponen a través de MCP. |
| **Asistente de IA conectado (por MCP local)** | Leer las reglas humanas, marcadas `read_only: true`, y la vista de la memoria que tiene autorizada, sujeta al acceso mínimo por asistente; proponer cambios con `9x_accio_proposa`, que esperan tu decisión; nunca crear, editar ni borrar reglas humanas directamente, porque ninguna herramienta MCP puede escribirlas. |

Un límite que conviene tener presente: esta protección cubre lo que los asistentes hacen a través de 9xADN. Si un asistente escribe directamente en los archivos del disco, fuera de 9xADN, 9xADN no lo detiene.

¿Por qué deben ser las reglas estrictamente de solo lectura para los asistentes? En incidentes reales con agentes, cuando un agente puede escribir sus propias reglas permanentes, una sola instrucción puede convertirse en una regla permanente que se salta las solicitudes de aprobación futuras. Mantener las reglas humanas editables solo por ti, en el panel local, evita ese modo de fallo por diseño.

## De rechazos repetidos a una regla, con tu aprobación

Las reglas a menudo empiezan como correcciones. Si rechazas dos veces el mismo tipo de propuesta, probablemente ese rechazo es una regla que todavía no has escrito. La v0.04.0 añade una consolidación local determinista, sin ningún modelo: 9xADN revisa la memoria y los descartes de un organismo y propone cambios. Detecta entradas caducadas, duplicadas o sustituidas, y rechazos repetidos (dos o más descartes con el mismo resumen o la misma condición «reconsidera si»), que propone promover a regla humana `read_only`.

La propuesta aparece en el panel, y nada cambia hasta que pulsas Aplica o Descarta. Ningún modelo de lenguaje en segundo plano reescribe tus reglas. Una IA conectada puede guardar o actualizar notas no protegidas, pero las notas protegidas quedan bloqueadas. La regla solo queda fijada cuando tú decides que debe estarlo.

## Fuentes

- [Documentación de Letta AI: bloques de memoria y bloques de solo lectura](https://docs.letta.com/guides/agents/memory-blocks)

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · [Descarga 9xADN v0.06.12](https://9xadn.com/es/descarga/)

## Pruébalo con el organismo inicial

Descarga 9xADN v0.06.12 para Windows, macOS y Linux, o mira cómo funciona el organismo Multi-LLM Context con Claude Desktop y Grok Build.

[Descarga 9xADN v0.06.12](https://9xadn.com/es/descarga/) · [Cómo funciona](https://9xadn.com/es/como-funciona/)
