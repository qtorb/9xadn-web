Canonical: https://9xadn.com/es/signals/
Updated: 2026-12-26

# Signals

Crea, replica y gobierna tus organismos digitales.

El cuaderno de marca y arquitectura de 9xADN: por qué construimos organismos digitales, qué tomamos de ARTEX y de Letta AI y dónde están los límites honestos.

Nota 1 · 26/12/2026

## Por qué organismos digitales, y no orquestadores estáticos

La mayoría de configuraciones de IA actuales son flujos: una cadena de prompts, herramientas y pasos montada dentro de una app o de una nube. Funcionan hasta que cambias de app, de modelo o de proveedor. Entonces el contexto, las reglas y las decisiones que has construido se quedan atrás, encerrados dentro del producto de otro.

Un organismo digital `.9x` parte del otro extremo. Es una entidad personal portable y cifrada que vive en tus propios dispositivos. Tiene un nombre, una misión, reglas humanas y una memoria, y cambia a medida que lo corriges. Los modelos de IA que lo leen y trabajan con él son intercambiables: puedes cambiar de IA sin perder tu criterio.

Por eso 9xADN es un creador y gestor de organismos digitales, y no un orquestador más. En la v0.03.0 ya puedes crear organismos desde cero o desde una plantilla inicial, cambiar de uno a otro, pausarlos, hibernarlos, exportarlos y eliminarlos, y gobernar desde un solo panel lo que los asistentes proponen a través de 9xADN.

Un organismo no es libre de hacer lo que quiera. Vive solo en tus dispositivos autorizados, replica datos `.9x` cifrados y nunca ejecutables, y todo lo que se propone a través de 9xADN espera tu aprobación.

Nota 2 · 26/12/2026

## Sobre los hombros de ARTEX y Letta AI

9xADN se basa en dos líneas públicas de trabajo sobre agentes de IA y memoria.

**Letta AI** demostró que un agente puede mantener una memoria persistente que sobrevive entre modelos y sesiones, que la memoria se puede compartir y que algunos bloques de memoria se pueden marcar como solo lectura para que el agente pueda leerlos pero nunca reescribirlos. 9xADN lleva esa idea a tu ordenador: memoria `.9x` compartida, un historial versionado que puedes revisar y restaurar, y reglas humanas de solo lectura que solo tú puedes crear, editar o borrar en el panel. Los asistentes reciben esas reglas a través de MCP marcadas como solo lectura.

**ARTEX** trabaja desde otro ángulo: el modelo propone, el arnés hace cumplir. Separa lo que un modelo sabe de lo que pretende hacer, usa reservas (leases) para que el trabajo no choque, mantiene los secretos aislados y pide evidencias verificables. 9xADN sigue la misma línea en local: los asistentes proponen acciones a través de 9xADN, las reservas evitan que dos asistentes trabajen a la vez sobre el mismo recurso, la memoria compartida rechaza secretos, tokens y claves, y cada propuesta espera en el panel hasta que la apruebas o la rechazas.

Juntas describen lo que necesita un organismo digital: una memoria que sigue siendo tuya y aprende de tus correcciones, y un arnés que mantiene las propuestas de los modelos bajo tus reglas.

Nota 3 · 26/12/2026

## Plantillas .9x gratuitas exportables y límites honestos

Un organismo digital se entiende mejor cuando puedes empezar a partir de uno. La v0.03.0 incluye tres plantillas iniciales:

- **Multi-LLM Context** · «Cambia de IA, no de criterio.» Criterios compartidos, reglas humanas de solo lectura y aprobaciones MCP entre Claude Desktop, Grok Build y otros asistentes MCP locales. Disponible hoy.
- **Project / Client Guardian** · un organismo dedicado a un solo proyecto o cliente, con reglas humanas para revisar precios, alcance y decisiones antes de entregar nada.
- **Personal Sentinel** · un organismo de higiene local con reglas humanas para vigilar carpetas clave, mantener los secretos fuera de notas y archivos compartidos y pedir permiso antes de cambiar archivos.

Cualquier organismo se puede exportar como archivo `.9x-template.json` gratuito, y una plantilla se puede importar con un clic. La exportación solo contiene el nombre, la misión y las reglas humanas: nunca notas privadas, nunca secretos. 9xADN comprueba el formato y el tamaño (64 KiB como máximo) de una plantilla importada y rechaza los secretos.

Replicar, en 9xADN, significa que datos `.9x` cifrados se mueven entre tus propios dispositivos autorizados. Nunca significa ejecutables, y nunca significa extenderse a dispositivos que no son tuyos. Hoy, la sincronización entre tus dispositivos cubre el organismo inicial, Multi-LLM Context; la sincronización de los organismos adicionales llegará después.

Y los límites siguen siendo los mismos: 9xADN no es un antivirus y no bloquea lo que un asistente hace directamente en el disco fuera de 9xADN. Tu aprobación cubre lo que los asistentes proponen a través de 9xADN. La v0.03.0 es una versión de pruebas sin firma de código, y la validación en ordenadores Windows y macOS reales todavía está pendiente.

## Pruébalo con el organismo inicial

Descarga 9xADN v0.03.0 para Windows, macOS y Linux, o mira cómo funciona el organismo Multi-LLM Context con Claude Desktop y Grok Build.

[Descarga 9xADN v0.03.0](https://9xadn.com/es/xen-node/) · [Cómo funciona](https://9xadn.com/es/como-funciona/)
