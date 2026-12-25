Canonical: https://9xadn.com/es/
Updated: 2026-12-25

# Cambia de IA sin empezar de cero.

Guardas en tu ordenador las decisiones, los criterios y el contexto de tus proyectos para que Claude Desktop, Grok Build y otros asistentes compatibles con MCP puedan consultarlos. Las acciones que te proponen a través de 9xADN, las revisas tú.

**¿Qué es 9xADN?** 9xADN es un programa local, **xen-node**, para Windows, macOS y Linux. Da a tus asistentes de IA (Claude Desktop, Grok Build y otros clientes MCP) una memoria compartida en tu ordenador y un panel donde apruebas o rechazas las acciones que te proponen a través de él. Versión de pruebas v0.02.7.
[Descarga xen-node](https://9xadn.com/es/xen-node/) · [Ver cómo funciona](https://9xadn.com/es/#demo-hub)

Configuración automática para Claude Desktop y Grok Build · Sin cuenta obligatoria · Sin telemetría

Nuevo · xen-node v0.02.7 · versión de pruebas[Descargar para Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/xen-node-windows-amd64.exe)[Descargar para Mac](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-apple-silicon.zip)[Descargar para Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.deb)

Mac con procesador Intel: [versión Intel](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-intel.zip). Otras distribuciones de Linux (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.tar.gz). [Cómo instalarlo paso a paso](https://9xadn.com/es/xen-node/) y comprobar la suma SHA-256.

En pocas palabras

## ¿Qué es 9xADN?

9xADN es la memoria local compartida y el panel de control para tus asistentes de IA. Funciona en tu ordenador con **xen-node**, un programa pequeño que se abre con doble clic y muestra el panel en el navegador. Los asistentes se conectan mediante un servidor MCP local. La memoria se guarda en brotes `.9x`, cifrados de extremo a extremo cuando viajan entre tus propios dispositivos.

9xADN no tiene ninguna nube obligatoria ni telemetría. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.

Tres pilares

## Memoria tuya, continuidad entre IAs y tu última palabra

### Memoria tuya e independiente

Tus decisiones, criterios y contexto se guardan en archivos `.9x` en tu ordenador, no encerrados en la nube de un solo proveedor de IA.

### Continuidad multi-LLM

Lo que trabajas con una IA lo puede retomar otra vía MCP, sin copiar y pegar. Cada entrada de la memoria registra qué agente la escribió, desde qué dispositivo y cuándo.

### Supervisión humana directa

Las acciones que los asistentes proponen a través de 9xADN esperan tu sí en un solo panel. El botón «Pausar la coordinación» bloquea las escrituras, las reservas y las propuestas que pasan por 9xADN.

Gobierno cooperativo

## ¿Cómo funciona el gobierno cooperativo MCP?

Es como un control de tráfico aéreo, no como una prisión: 9xADN no mata procesos ni bloquea el sistema operativo. Los asistentes que se conectan a su servidor MCP local le proponen las acciones, y eres tú quien decide.

- **Conecta**

Vincula tus clientes MCP (Claude Desktop, Grok Build…) al servidor MCP local de 9xADN.
- **Comparte**

Los asistentes leen y guardan la memoria compartida, y reservan un recurso antes de trabajar en él para que dos no se pisen.
- **Decide**

Cuando un asistente propone una acción, la ves en el panel y la apruebas o la rechazas. Con «Pausar la coordinación» suspendes toda la coordinación que pasa por 9xADN.

Transparencia

## ¿Qué no es 9xADN?

- **No es un antivirus ni un bloqueo del sistema operativo.** El control es cooperativo: solo gobierna lo que pasa por su servidor MCP. Si un asistente tiene acceso directo al disco fuera de 9xADN, el sistema no lo detiene.
- **«Pausar la coordinación» no cierra tus asistentes.** Pausa la coordinación: mientras está activo, 9xADN rechaza las escrituras, las reservas y las propuestas que le llegan por el MCP.
- **No es una herramienta de copias de seguridad de carpetas.** Las carpetas son solo el lugar donde viven tus datos; el valor es la memoria compartida y el control de tus asistentes.
- **No es una nube.** No hay ninguna nube obligatoria ni telemetría, pero lo que envías a una IA remota llega a ese proveedor como siempre.

La arquitectura

## Por debajo, un organismo de brotes .9x

La memoria de 9xADN vive en brotes `.9x`: piezas pequeñas con identidad propia que se pueden verificar y replicar entre tus propios dispositivos, a través de una carpeta que ya sincronices y cifradas de extremo a extremo. Por eso tu memoria es local y tuya, y no depende de la nube de un solo proveedor de IA.

La visión de los organismos digitales y el laboratorio abierto siguen en la demo interactiva del panel de brotes y en Signals.
[Demo interactiva del panel de brotes ](https://9xadn.com/beta/brots/) · [El laboratorio, en Signals ](https://9xadn.com/es/signals/)

Nuevo · versión de pruebas

## Descarga xen-node v0.02.7

El programa local de 9xADN para Windows, macOS y Linux. Versión de pruebas, sin firma de código: Windows o macOS pueden mostrarte un aviso la primera vez.[Descargar para Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/xen-node-windows-amd64.exe)[Descargar para Mac](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-apple-silicon.zip)[Descargar para Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.deb)

Mac con procesador Intel: [versión Intel](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-intel.zip). Otras distribuciones de Linux (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.tar.gz). [Cómo instalarlo paso a paso](https://9xadn.com/es/xen-node/) y comprobar la suma SHA-256.

## La última señal

Lo último que hemos aprendido de la investigación o de nuestro laboratorio sobre vida artificial, y qué cambia en 9xADN.

- 21/12/2026 — 
### Cambiar de modelo: ARTEX, Letta y el organismo

Comparativa de la semana · débil · ARTEX: análisis de seguridad · Letta: documentación oficial, 2026 · [Akin Gump, 1/12/2026](https://www.akingump.com/en/insights/alerts/the-agentic-era-of-cyber-risk-what-artex-means-for-your-organization) · [Sophos](https://www.sophos.com/en-us/cybersecurity-explained/what-is-artex) · [Letta FAQ](https://docs.letta.com/reference/faq)

**Qué hemos visto**
ARTEX, un marco de agentes de IA de código abierto reutilizado en ataques en 2026, no trae modelo propio: según los análisis publicados, cuando un modelo se niega a hacer algo, usa otro. Letta hace agentes que conservan la memoria cuando se cambia de modelo. Había creado un formato de archivo abierto para moverlos (.af), pero en 2026 lo retiró de sus productos. Tu organismo, hoy, decide sin ningún modelo de IA. La prueba de apagarle o cambiarle el modelo la hicimos el 23/12, en laboratorio. Hasta que no publiquemos el resultado, no decimos que el cambio no le mueva ningún permiso.

**Qué aprendemos**
Cambiar de modelo no es ningún mérito por sí solo. Lo que cuenta es qué se conserva y qué no se puede mover: permisos, fuentes y presupuesto. Propusimos al CTO añadirlo a la prueba del modelo: si un modelo se niega, el organismo calla y lo registra, y nunca busca otro para hacer lo mismo.

**Qué cambia en 9xADN**

- **Lo pone a prueba** `D04` Identidad portable, IA voluntaria y sustituible. La decisión ya estaba tomada antes.

**Corregido el 23/12/2026.** 22/12: decíamos que Letta tiene un formato de archivo abierto para mover agentes; lo retiró de sus productos en 2026. 23/12: decíamos que la prueba del modelo era el 24/12; la hicimos el 23/12, en laboratorio, y el resultado aún no está publicado.

[Todas las señales ](https://9xadn.com/es/signals/)

Preguntas frecuentes

## Preguntas sobre 9xADN

### ¿Qué es 9xADN?

9xADN es la memoria local compartida y el panel de control para tus asistentes de IA. Funciona en tu ordenador con xen-node, disponible para Windows, macOS y Linux en versión de pruebas v0.02.7.

### ¿Cómo funciona el gobierno cooperativo MCP?

Los asistentes se conectan al servidor MCP local de 9xADN. Pueden leer y guardar la memoria compartida, reservar un recurso para que dos no trabajen en él a la vez y proponer acciones. Las acciones propuestas esperan a que las apruebes o las rechaces en el panel; el asistente nunca las aprueba.

### ¿9xADN impide que una IA toque mis archivos?

No del todo. 9xADN gobierna lo que pasa por su servidor MCP, de forma cooperativa. No es un antivirus ni un bloqueo del sistema operativo: si un asistente tiene acceso directo al disco fuera de 9xADN, el sistema no lo detiene.

### ¿Qué hace el botón «Pausar la coordinación»?

Pausa la coordinación: mientras está activo, 9xADN rechaza las escrituras en la memoria compartida, las reservas de recursos y las propuestas de acción que le llegan por el MCP.

### ¿Mis datos salen de mi ordenador?

9xADN no tiene ninguna nube obligatoria ni telemetría, y la memoria .9x vive en tu ordenador. Si sincronizas entre tus dispositivos, los brotes .9x viajan cifrados de extremo a extremo por una carpeta que ya sincronices. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.

### ¿Dónde queda la idea de organismo digital?

Es la arquitectura de fondo: la memoria vive en brotes .9x que se pueden verificar y replicar entre tus dispositivos. El laboratorio abierto y la demo interactiva están en /beta/brots/.

9x

## Beta con cuenta: te aviso cuando abra

Habrá 50 plazas y solo leerá repositorios públicos de GitHub. Abrirá cuando esté lista y probada. Deja tu correo y te avisaré cuando puedas probarla.

---
Beta con cuenta: https://9xadn.com/es/#llista · hola@9xadn.com
