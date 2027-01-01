Canonical: https://9xadn.com/es/signals/lecciones-artex-y-letta/
Updated: 2026-12-26

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · Nota 2 · 26/12/2026

Por [Albert Garcia Pujadas](https://www.qtorb.com/)

Verificado contra el código: v0.06.10 · 27 dic 2026

# Lecciones de ARTEX y Letta AI

Crea, replica y gobierna tus organismos digitales.

**ARTEX** es un framework de código abierto de pruebas de penetración con IA, en el que grandes modelos de lenguaje coordinan varios agentes para atacar sistemas objetivo, y aquí lo usamos como aviso del que aprender: qué es, qué ha pasado y qué aprendemos de ello. En diciembre de 2026, unos investigadores informaron de que agentes de IA autónomos que ejecutaban ARTEX atacaron o sondearon 51 organismos del gobierno de EE. UU. y entraron en proveedores de defensa ([CyberScoop, 24/12/2026](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers)). Una revisión de su código fuente encontró que ARTEX se salta el paso de aprobación de su motor para todos los agentes y que, por defecto, expone las claves de API del modelo y la contraseña de la base de datos del operador a los comandos que ejecutan sus agentes ([Cloud Security Alliance, 01/12/2026](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/)).

**Qué aprendemos de ello.** Esos fallos, aprobaciones saltadas y claves del operador expuestas, muestran por qué 9xADN separa las propuestas de la aprobación humana y mantiene los secretos aislados. En 9xADN, los asistentes proponen acciones a través de 9xADN y cada propuesta espera en el panel hasta que la apruebas o la rechazas; el asistente nunca aprueba su propia propuesta. La memoria compartida rechaza secretos, tokens y claves, y las reservas evitan que dos asistentes trabajen a la vez sobre el mismo recurso. Tu aprobación solo cubre lo que los asistentes proponen a través de 9xADN: 9xADN no es un antivirus y no bloquea lo que un asistente hace directamente en el disco fuera de él.

**[Letta AI](https://docs.letta.com/guides/agents/memory-blocks)** trabaja en otro problema: la memoria. Demostró que un agente puede mantener una memoria persistente que sobrevive entre modelos y sesiones, que la memoria se puede compartir y que algunos [bloques de memoria se pueden marcar como solo lectura](https://docs.letta.com/guides/agents/memory-blocks) para que el agente pueda leerlos pero nunca reescribirlos. 9xADN lleva esa idea a tu ordenador: memoria `.9x` compartida, un historial versionado que puedes revisar y restaurar, y reglas humanas de solo lectura que solo tú puedes crear, editar o borrar en el panel. Los asistentes reciben esas reglas a través de MCP marcadas como solo lectura.

Juntas describen lo que necesita un organismo digital: una memoria que sigue siendo tuya y aprende de tus correcciones, y unas reglas y aprobaciones que mantienen las propuestas de los modelos bajo tu control.

## Fuentes

- [CyberScoop, 24/12/2026: Exposed servers reveal how AI agents are going after the US government](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers)
- [Cloud Security Alliance, 01/12/2026: Hacking the Hacker’s Agent, target-side code execution against ARTEX](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/)
- [Documentación de Letta AI: memory blocks](https://docs.letta.com/guides/agents/memory-blocks)

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · [Descarga 9xADN v0.06.10](https://9xadn.com/es/descarga/)

## Pruébalo con el organismo inicial

Descarga 9xADN v0.06.10 para Windows, macOS y Linux, o mira cómo funciona el organismo Multi-LLM Context con Claude Desktop y Grok Build.

[Descarga 9xADN v0.06.10](https://9xadn.com/es/descarga/) · [Cómo funciona](https://9xadn.com/es/como-funciona/)
