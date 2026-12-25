Canonical: https://9xadn.com/es/como-funciona/
Updated: 2026-12-25

# Cómo funciona 9xADN por dentro

Hoy, 9xADN es **xen-node v0.02.7**: la memoria local compartida y el panel de control para tus asistentes de IA. Los asistentes (Claude Desktop, Grok Build y otros clientes MCP) se conectan a su servidor MCP local, comparten una memoria en brotes `.9x` en tu ordenador y te proponen acciones. En el panel Hub ves quién hace qué, y eres tú quien aprueba, rechaza o pausa.
[Descargar xen-node v0.02.7 ](https://9xadn.com/es/xen-node/)[Ver la demo interactiva](https://9xadn.com/es/#demo-hub)

Arquitectura hexagonal (puertos y adaptadores). El núcleo no sabe de dónde vienen los datos ni dónde se guardan: recibe peticiones por los puertos y aplica las reglas.

De un vistazo

## Cómo trabajan juntos tus asistentes con 9xADN

Ejemplo: Claude Desktop guarda un criterio en la memoria compartida y Grok Build quiere aplicarlo. 9xADN, en tu ordenador, te muestra la propuesta y espera tu decisión.

9xADN · Tu ordenador
9x1 acción espera tu sí

C**Claude Desktop**Ha guardado un criterio en la memoria compartida
Cu**Grok Build**Espera tu sí para aplicarlo
+**+ Otros clientes MCP**Se conectan al mismo nodo local

Comparte memoria
Lee la memoria
Pide permiso

9x — En tu ordenador.9x local

- Memoria compartida

- Espera tu sí

1Pendiente de tu decisión

Cu**Grok Build** · propone una acción

«Aplicar el criterio que Claude ha guardado en la memoria compartida»
Rechaza✓ ApruebaPausa

Diagrama de ejemplo: Claude Desktop guarda un criterio en la memoria compartida .9x de 9xADN, en tu ordenador. Grok Build lee esa memoria y pide permiso para aplicar el criterio. La propuesta aparece en el panel, donde tú decides: Aprueba, Rechaza o Pausa. Otros clientes MCP pueden conectarse al mismo nodo local.

Paso a paso

## Tres pasos: conecta, comparte y decide

Es como un control de tráfico aéreo, no como una prisión: 9xADN no mata procesos ni bloquea el sistema operativo. Los asistentes que se conectan a su servidor MCP local proponen allí las acciones, y eres tú quien decide.
7herramientas MCP

Estado, memoria compartida (leer y guardar), reservas de intención (reclamar y liberar) y acciones (proponer y consultar el estado).1panel para decidir

El Hub visual muestra los asistentes conectados a tu nodo local y las propuestas que esperan tu sí: Aprueba, Rechaza o Pausa.0nubes obligatorias

La memoria `.9x` vive en tu ordenador. 9xADN no tiene telemetría.

1. **Conecta**

Vincula tus clientes MCP (Claude Desktop, Grok Build…) al servidor MCP local de 9xADN. El servidor ofrece 7 herramientas MCP: estado, leer y guardar la memoria, reclamar y liberar reservas, y proponer acciones y consultar su estado.

2. **Comparte**

Los asistentes leen y guardan la memoria compartida `.9x`, y reservan un recurso con un lease de intención antes de trabajar en él para que dos no se pisen. Cada entrada registra qué agente la escribió, desde qué dispositivo y cuándo.

3. **Decide**

Cuando un asistente propone una acción, la ves en el panel y la apruebas o la rechazas. El asistente nunca la aprueba. Con «Pausar la coordinación» suspendes toda la coordinación que pasa por 9xADN.

El panel

## El panel Hub: ver, aprobar y pausar

### El Hub visual

Las tarjetas de los asistentes que usan la puerta MCP rodean el nodo «9xADN · Tu ordenador». Las líneas turquesa indican memoria o actividad; el ámbar discontinuo, que una acción espera tu sí; el gris, que la coordinación está pausada.

### Aprueba o Rechaza

Bajo el Hub está la franja de aprobaciones. Cada propuesta espera allí tu decisión, de un solo uso. Si no hay nada pendiente, lo dice: «Todo al día · Ninguna acción pendiente».

### Pausa la coordinación

El botón de pausa está siempre arriba. Mientras está activo, 9xADN rechaza las escrituras en la memoria compartida, las reservas y las propuestas que le llegan por MCP. No cierra tus asistentes.

### Cerrar 9xADN

Al terminar, «Tanca 9xADN» pide confirmación y detiene el programa de forma ordenada, sin terminal.

### Cuatro pestañas secundarias

Memoria compartida (.9x), reservas y actividad, carpetas y sincronización, y conectar asistentes (MCP): todo el detalle, sin recargar la vista principal.

El panel de xen-node v0.02.7 está disponible en catalán, español e inglés; los nombres de sus botones se citan en catalán, el idioma inicial.

La arquitectura

## Por debajo, un organismo de brotes .9x

La memoria de 9xADN vive en brotes `.9x`: piezas pequeñas con identidad propia que se pueden verificar y replicar entre tus propios dispositivos. Por eso tu memoria es local y tuya, y no depende de la nube de un solo proveedor de IA.

### Núcleo hexagonal en Go

El núcleo y los casos de uso están en Go, con la biblioteca estándar, y hablan con el resto solo a través de puertos: el servidor MCP, el panel, los archivos y el buzón de sincronización.

### Cifrado de extremo a extremo

Si sincronizas entre tus dispositivos, los brotes `.9x` se cifran para cada nodo destinatario con X25519 y se firman con Ed25519, y viajan por una carpeta que ya sincronices.

### Registro encadenado con SHA-256

Cada entrada del registro enlaza con la anterior mediante su hash SHA-256, de modo que se puede comprobar que no se ha alterado ni truncado.

### Secretos fuera

La memoria compartida rechaza secretos, tokens y claves, y los tokens de las reservas no viajan en la sincronización.

La visión de los organismos digitales y el laboratorio abierto continúan en la demo interactiva del panel de brotes y en Signals.
[Demo interactiva del panel de brotes ](https://9xadn.com/beta/brots/)[El laboratorio, en Signals ](https://9xadn.com/es/signals/)

Transparencia

## Qué no hace 9xADN

- **No es un antivirus ni un bloqueo del sistema operativo.** El control es cooperativo: solo gobierna lo que pasa por su servidor MCP. Si un asistente tiene acceso directo al disco fuera de 9xADN, el sistema no lo detiene.

- **«Pausar la coordinación» no cierra tus asistentes.** Pausa la coordinación: mientras está activo, 9xADN rechaza las escrituras, las reservas y las propuestas que le llegan por MCP.

- **No es una nube.** No hay ninguna nube obligatoria ni telemetría, pero lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.

- **No está firmado.** La v0.02.7 es una versión de pruebas sin firma de código: Windows o macOS pueden mostrarte un aviso la primera vez que lo abras.

---
Beta con cuenta: te aviso cuando abra https://9xadn.com/es/como-funciona/#llista · hola@9xadn.com
