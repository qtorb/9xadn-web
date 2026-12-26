Canonical: https://9xadn.com/es/
Updated: 2026-12-26

# Crea, replica y gobierna tus organismos digitales.

Una memoria local y unas reglas humanas para los asistentes de IA de tu ordenador.

Un organismo digital (`.9x`) es un conjunto local de archivos con un nombre, una misión, una memoria y reglas de solo lectura que solo tú puedes editar. Claude Desktop, Grok Build y otros asistentes MCP locales trabajan sobre el mismo organismo, y nada de lo que proponen a través de 9xADN se aplica hasta que tú lo apruebas.

Solo datos, en tus propios dispositivos. La sincronización opcional entre ordenadores que emparejas tú mismo va cifrada de extremo a extremo: nunca ejecutables.

[Descarga 9xADN](https://9xadn.com/es/xen-node/#descarrega) [Ver la demo interactiva](https://9xadn.com/es/#demo-hub)

Versión de pruebas gratuita v0.04.2, sin firma · Windows, macOS, Linux · necesita Claude Desktop, Grok Build u otro asistente MCP local.


La plataforma

## Crear, replicar y gobernar: los tres pilares de 9xADN

### Crear

Crea organismos digitales personales (`.9x`) desde cero o desde una plantilla inicial gratuita. Cada organismo tiene su nombre, su misión, su memoria y sus reglas humanas, y desde el panel puedes cambiar de organismo, pausarlo, hibernarlo, exportarlo o eliminarlo.

### Replicar

Tus organismos son portables: se replican como datos `.9x` cifrados entre tus propios dispositivos autorizados, nunca como ejecutables. En la v0.04.2, la sincronización entre tus dispositivos cubre el organismo inicial, Multi-LLM Context.

### Gobernar

Tú sigues al mando. Las reglas humanas de solo lectura, inspiradas en [Letta AI](https://docs.letta.com/guides/agents/memory-blocks), solo las puedes editar tú en el panel, y cada acción que los asistentes proponen a través de 9xADN espera tu aprobación en el panel. Consulta la [Nota 4 · Reglas humanas de solo lectura para asistentes de IA](https://9xadn.com/es/signals/reglas-humanas-solo-lectura-ia/).


Ejemplos · plantillas .9x iniciales gratuitas y exportables

## Tres plantillas iniciales: ejemplos de lo que puedes construir dentro de 9xADN

Cada plantilla es un genoma de partida: un nombre, una misión y reglas humanas de solo lectura. Crea un organismo a partir de una con un clic, adáptalo y expórtalo como archivo `.9x-template.json` para compartirlo.

### Empieza aquí · Plantilla inicial #1 · Multi-LLM Context

Disponible hoy en la v0.04.2 · “Cambia de IA, no de criterio.”

Criterios compartidos, reglas humanas de solo lectura y aprobaciones MCP entre Claude Desktop, Grok Build y otros asistentes MCP locales. Es el organismo inicial que conserva tu memoria compartida existente, y la plantilla `.9x` gratuita está incluida y se puede exportar.

**Ejemplo:** guarda una nota del proyecto con Claude Desktop y luego pide a Grok Build que la lea, sin pegarla en un chat nuevo.

### Plantilla #2 · Project / Client Guardian

Plantilla inicial incluida en la v0.04.2

Un organismo dedicado a un solo proyecto o cliente, con reglas humanas para revisar precios, alcance y decisiones antes de entregar nada. Desde la v0.04.0, impide que un asistente sobrescriba con un valor distinto un precio, coste, alcance, plazo o decisión registrados, y le pide que proponga el cambio con evidencias para que lo apruebes.

**Ejemplo:** el precio acordado es de 1.200 €. Si un asistente intenta sobrescribirlo con 900 € a través de 9xADN, Guardian bloquea la sobrescritura y mantiene los 1.200 € registrados.

### Plantilla #3 · Personal Sentinel

Plantilla inicial incluida en la v0.04.2

Un organismo de higiene local con reglas humanas para vigilar carpetas clave, mantener los secretos fuera de notas y archivos compartidos y pedirte aprobación antes de cambiar archivos. Desde la v0.04.0, bloquea las propuestas y las copias de carpetas de archivos de texto que contienen un secreto real, y no se propone ni se ejecuta ninguna copia de carpetas mientras todos los organismos Sentinel están pausados o hibernados.

**Ejemplo:** cuando 9xADN detecta un secreto en un archivo de texto dentro de una carpeta vigilada, Sentinel impide copiarlo a través de 9xADN.

Las tres plantillas vienen incluidas en la v0.04.2. Las comprobaciones solo se aplican a la actividad que pasa por 9xADN. Más información sobre la exportación de plantillas y sus límites: [Nota 3 · Plantillas .9x gratuitas exportables y límites honestos](https://9xadn.com/es/signals/plantillas-9x-exportables-y-limites/).

Por qué organismos digitales

## Por qué organismos digitales, y no otro orquestador estático

Un orquestador encadena pasos dentro de una app o de una nube. Si cambias de app, de modelo o de proveedor, el flujo se queda atrás. Un organismo digital `.9x` es otra cosa: es una entidad personal portable que vive en tus dispositivos; sus datos viajan cifrados cuando se mueven entre ellos. Conserva tu memoria, tu misión y tus reglas humanas, y evoluciona con tus correcciones.

Los modelos de IA que usas pasan a ser intercambiables. Tu organismo sigue siendo tuyo, y solo actúa a través de 9xADN con tu aprobación. La [Nota 1 · Por qué organismos digitales, y no orquestadores estáticos](https://9xadn.com/es/signals/organismos-digitales-no-orquestadores/) lo explica en Signals.

### Memoria persistente y reglas humanas de solo lectura, con inspiración de [Letta AI](https://docs.letta.com/guides/agents/memory-blocks)

[Letta AI](https://docs.letta.com/guides/agents/memory-blocks) demostró que los agentes pueden mantener una memoria persistente compartida entre modelos y sesiones, con bloques de memoria que el agente puede leer pero no editar. 9xADN lleva esa idea a tu ordenador: memoria `.9x` compartida, historial versionado y reglas humanas de solo lectura que solo tú puedes editar en el panel. Para compararlos lado a lado, lee la [Nota 5 · 9xADN vs. Letta AI](https://9xadn.com/es/signals/9xadn-vs-letta-ai/).

### Los asistentes proponen, tú decides

En 9xADN, los asistentes proponen, las reservas (leases) evitan que dos choquen, los secretos se quedan fuera de la memoria y cada propuesta que llega a 9xADN espera tu decisión en el panel.

[Lee Signals: el cuaderno de marca y arquitectura de 9xADN](https://9xadn.com/es/signals/)

Demo interactiva · Ejemplo: Plantilla inicial #1 · Multi-LLM Context

## Mira la Plantilla #1 en acción: una memoria, dos asistentes

Esta demo muestra solo un ejemplo de lo que puedes construir dentro de 9xADN: la Plantilla inicial #1, el organismo Multi-LLM Context («Cambia de IA, no de criterio.»), con datos de ejemplo (proyecto Tramuntana). No se conecta a ningún asistente ni guarda nada: reproduce, paso a paso, lo que hace este organismo en tu ordenador.

Simulación con datos de ejemplo del proyecto Tramuntana. Escena 1: Claude Desktop guarda un criterio en la memoria compartida .9x. Escena 2: Grok Build lee esa nota sin copiar y pegar. Escena 3: Grok Build propone sustituir «formación en IA» por «programa de adopción de la IA» y tú eliges Aprueba, Rechaza o Pausa.

Escena 1 · Guarda un criterio con Claude

Memoria compartida · proyecto Tramuntana

«Tono de la propuesta Tramuntana: claro, directo y sin exageraciones.»

Guardada por Claude Desktop · editable

Claude Desktop guarda en la memoria compartida un criterio de redacción del proyecto Tramuntana. La nota queda en tu ordenador, y puedes leerla y editarla.

Siguiente: cambia a Grok Build →

Escena 2 · Cambia a Grok Build

Memoria compartida · proyecto Tramuntana

«Tono de la propuesta Tramuntana: claro, directo y sin exageraciones.»

Guardada por Claude Desktop · editable

Abres Grok Build y le pides que continúe la propuesta Tramuntana. Grok Build lee el mismo criterio de la memoria compartida, sin que tengas que copiar y pegar nada.

Siguiente: decide →

Escena 3 · Decide

Grok Build te propone un cambio concreto. No se aplica nada hasta que tú decides.

GB**Grok Build** · propone una acción

«Sustituir “formación en IA” por “programa de adopción de la IA” en la propuesta Tramuntana»

✓ ApruebaRechazaPausa

✓ Has aprobado esta propuesta

En esta simulación no se aplica ningún cambio. En la app real, 9xADN registra tu sí para esta propuesta concreta; no da permiso para nada más.

Volver a empezar[Descarga 9xADN](https://9xadn.com/es/xen-node/#descarrega)

✕ Has rechazado esta propuesta

El cambio no se aplica a través de 9xADN. La nota de Tramuntana sigue en la memoria compartida.

Volver a empezar[Descarga 9xADN](https://9xadn.com/es/xen-node/#descarrega)

❚❚ Coordinación pausada

Mientras la coordinación está pausada, 9xADN rechaza las escrituras, las reservas y las propuestas que le llegan a través de 9xADN, y esta propuesta sigue pendiente. La pausa no cierra Grok Build.

Volver a empezar[Descarga 9xADN](https://9xadn.com/es/xen-node/#descarrega)

Simulación con datos de ejemplo del proyecto Tramuntana. Escena 1: Claude Desktop guarda un criterio en la memoria compartida .9x. Escena 2: Grok Build lee esa nota sin copiar y pegar. Escena 3: Grok Build propone sustituir «formación en IA» por «programa de adopción de la IA» y tú eliges Aprueba, Rechaza o Pausa.

En pocas palabras

## ¿Qué es 9xADN? El creador y gestor de tus organismos digitales personales (.9x)

9xADN es un pequeño programa local para Windows, macOS y Linux que se abre con un doble clic y muestra el panel en el navegador. En la v0.04.2 creas organismos digitales desde cero o desde una plantilla inicial, cambias de uno a otro y los pausas, hibernas, exportas o eliminas. Cada organismo tiene su nombre, su misión, sus reglas humanas de solo lectura y su memoria en archivos `.9x` locales.

Los asistentes se conectan al organismo activo a través de MCP, el protocolo abierto que permite que aplicaciones de IA de escritorio como Claude Desktop y Grok Build se conecten a herramientas locales. En el panel apruebas o rechazas lo que te proponen a través de 9xADN.

9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud, sin ningún dato personal. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1 o XEN_TELEMETRIA=0. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.

Paso a paso

## Cómo funciona la Plantilla #1 (Multi-LLM Context) dentro de 9xADN

Así es como la Plantilla inicial #1, el organismo Multi-LLM Context, conecta tus asistentes dentro de 9xADN. Tres pasos: conecta, comparte y decide. Tú sigues decidiendo qué se aplica a través de 9xADN.

1. **Conecta**

   Conecta Claude Desktop, Grok Build u otro asistente de escritorio compatible a 9xADN. La configuración guiada lo hace con un clic y guarda una copia de seguridad de la configuración del asistente.
2. **Comparte**

   Los asistentes leen y guardan notas en la memoria compartida, y pueden reservar un recurso antes de trabajar en él para que dos no choquen.
3. **Decide**

   Cuando un asistente propone una acción a través de 9xADN, la ves en el panel y la apruebas o la rechazas. Con «Pausar la coordinación» suspendes toda la coordinación que pasa por 9xADN.

Transparencia

## ¿Qué no es 9xADN?

- **No es un antivirus ni un bloqueo del sistema operativo.** Tu aprobación solo cubre lo que los asistentes proponen a través de 9xADN. Si un asistente tiene acceso directo al disco fuera de 9xADN, el sistema no lo detiene.
- **«Pausar la coordinación» no cierra tus asistentes.** Mientras está activo, 9xADN rechaza las escrituras, las reservas y las propuestas que le llegan de los asistentes.
- **No es una herramienta de copias de seguridad de carpetas.** Las carpetas son solo el lugar donde viven tus datos; el valor son tus organismos: su memoria, sus reglas y tu aprobación.
- **No es una nube.** No hay ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud; puedes desactivarlos con un clic. Lo que envías a una IA remota llega a ese proveedor como siempre.
- **La gobernanza personalizada todavía no viaja con la sincronización.** En la v0.04.2, la sincronización cifrada de extremo a extremo entre tus dispositivos cubre todos los organismos, incluidas las marcas de solo lectura, el proyecto, las reglas humanas, los campos temporales y los borrados. La gobernanza declarativa personalizada todavía no viaja con esa sincronización: en el otro dispositivo se aplica la gobernanza por defecto de la plantilla de origen.

Nuevo · versión de pruebas

## Descarga 9xADN v0.04.2

El programa local de 9xADN para Windows, macOS y Linux. Versión de pruebas, sin firma de código: Windows o macOS pueden mostrarte un aviso la primera vez.

[Descargar para Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/xen-node-windows-amd64.exe)[Elige la descarga para tu Mac](https://9xadn.com/es/xen-node/#descarrega)[Descargar para Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/9xADN-linux-amd64.deb)

Mac con procesador Intel: [versión Intel](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/9xADN-macos-intel.zip). Otras distribuciones de Linux (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/9xADN-linux-amd64.tar.gz). [Cómo instalarlo paso a paso](https://9xadn.com/es/xen-node/#descarrega) y comprobar la suma SHA-256.

Preguntas frecuentes

## Preguntas sobre 9xADN

### ¿Qué es 9xADN?

9xADN es el creador y gestor de tus organismos digitales personales (.9x): una app local para Windows, macOS y Linux. En la v0.04.2 puedes crear, cambiar, pausar, hibernar, exportar y gobernar organismos, con reglas humanas de solo lectura y un panel donde apruebas o rechazas lo que los asistentes te proponen a través de 9xADN. Es una versión de pruebas gratuita.

### ¿Qué es un organismo digital en 9xADN?

Un organismo digital personal .9x es una entidad local con un nombre, una misión, reglas humanas de solo lectura y su propia memoria. Lo creas desde cero o desde una plantilla inicial, y desde el panel puedes cambiarlo, pausarlo, hibernarlo, exportarlo o eliminarlo. Vive en tu ordenador y solo actúa con tu aprobación. No es un organismo digital en el sentido de la vida artificial (programas que se autorreplican, como Avida o Tierra): un organismo `.9x` son datos y reglas, nunca código que se copia a sí mismo.

### ¿Cuáles son las plantillas iniciales?

La v0.04.2 incluye tres plantillas iniciales: Multi-LLM Context («Cambia de IA, no de criterio.»), Project / Client Guardian y Personal Sentinel. Puedes crear un organismo a partir de cualquiera de ellas con un clic.

### ¿Qué incluye una plantilla .9x exportada?

La exportación genera un archivo .9x-template.json con el nombre, la misión, la plantilla de origen, las reglas humanas, las reglas de gobernanza opcionales y los metadatos de formato del organismo. Nunca incluye notas privadas, memoria, historial ni secretos. Puedes importar una plantilla .9x con un clic: 9xADN comprueba el formato y el tamaño (64 KiB como máximo) y rechaza los secretos.

### ¿Qué son las reglas humanas de solo lectura?

Son reglas que solo tú puedes crear, editar o borrar en el panel. Los asistentes las reciben a través de MCP marcadas como solo lectura y no pueden cambiarlas.

### ¿Qué pasa si un organismo está pausado o hibernado?

Si el organismo activo está pausado o hibernado, 9xADN rechaza las escrituras en la memoria, las reservas y las propuestas de acción que le llegan a través de MCP.

### ¿La sincronización entre dispositivos cubre todos los organismos?

Sí. En la v0.04.2, la sincronización cifrada de extremo a extremo entre tus dispositivos cubre todos los organismos, incluidas las marcas de solo lectura, el proyecto, las reglas humanas, los campos temporales y los borrados, y respeta los organismos pausados o hibernados. Un límite: la gobernanza declarativa personalizada todavía no viaja con esa sincronización, así que en el otro dispositivo se aplica la gobernanza por defecto de la plantilla de origen.

### ¿Qué es MCP?

MCP es el protocolo abierto que permite que aplicaciones de IA de escritorio como Claude Desktop y Grok Build se conecten a herramientas locales. 9xADN lo usa para que los asistentes compatibles puedan leer y guardar la memoria compartida y proponerte acciones para que las apruebes.

### ¿9xADN es un servidor de memoria MCP?

Sí, y más. 9xADN ejecuta un servidor MCP (Model Context Protocol) local en tu ordenador, con 7 herramientas para el estado, la memoria compartida, las reservas y las aprobaciones. Claude Desktop, Grok Build y otros asistentes con MCP local leen y guardan la misma memoria .9x. Además de esa memoria, 9xADN añade reglas humanas de solo lectura que los asistentes no pueden editar y un panel donde apruebas o rechazas lo que proponen.

### ¿Funciona con ChatGPT o Gemini?

9xADN funciona directamente con Claude Desktop, Grok Build y cualquier asistente de escritorio compatible con servidores MCP locales. ChatGPT web y Gemini web hoy no tienen conexión MCP local directa. Allí, usa el botón de un clic «Copiar resumen en Markdown» del panel y pega el resumen en el chat.

### ¿Es gratis? ¿Es código abierto?

Es una versión de pruebas gratuita (v0.04.2). El código fuente es público en github.com/qtorb/9xadn; por ahora todos los derechos están reservados y todavía no se ha elegido licencia.

### ¿En qué se diferencia 9xADN de un orquestador de agentes?

Un orquestador de agentes encadena pasos, prompts y herramientas dentro de una app o de una nube, y ese flujo se queda atrás cuando cambias de app, de modelo o de proveedor. 9xADN es el creador y gestor local de tus organismos digitales personales (.9x): cada organismo conserva su nombre, su misión, su memoria y sus reglas humanas de solo lectura en tus propios dispositivos, los modelos de IA que trabajan con él son intercambiables y cada acción que los asistentes proponen a través de 9xADN espera tu aprobación.

### ¿9xADN es lo mismo que Multi-LLM Context?

No. Multi-LLM Context («Cambia de IA, no de criterio.») es la Plantilla inicial #1, un ejemplo de lo que puedes crear dentro de 9xADN: un organismo que comparte criterios, reglas humanas de solo lectura y aprobaciones MCP entre Claude Desktop, Grok Build y otros asistentes MCP locales. 9xADN es el lugar local donde creas, replicas y gobiernas organismos digitales, e incluye tres plantillas iniciales.

### ¿En qué se diferencia de la memoria integrada de cada IA?

Cada IA guarda su memoria dentro de su propio servicio. Un organismo digital de 9xADN guarda tu memoria, la misión y las reglas humanas en archivos .9x locales en tu ordenador, para que varios asistentes puedan leer y actualizar el mismo contexto y tu criterio siga siendo tuyo cuando cambies de IA.

### ¿El asistente la lee automáticamente?

Depende del asistente. Algunos la leen cuando es relevante; también puedes pedirle directamente que consulte tu memoria de 9xADN.

### ¿Está cifrada en el disco?

Se guarda localmente en tu ordenador y no se envía a ningún servidor de 9xADN. Cuando sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo. Los archivos locales dependen del cifrado de disco de tu sistema operativo (FileVault, BitLocker o LUKS).

### ¿Cómo lo desinstalo?

Cierra 9xADN, desconecta los asistentes desde el panel (o restaura la copia de seguridad de configuración .9xadn.bak) y elimina la app o el programa y la carpeta de datos locales.

### ¿Qué hace el botón «Pausar la coordinación»?

Pausa la coordinación: mientras está activo, 9xADN rechaza las escrituras en la memoria compartida, las reservas de recursos y las propuestas de acción que le llegan de los asistentes.

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
