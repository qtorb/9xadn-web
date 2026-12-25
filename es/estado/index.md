Canonical: https://9xadn.com/es/estado/
Updated: 2026-12-25

# Qué es real hoy y qué viene

Preferimos decirlo claro. Hoy puedes descargar **xen-node v0.02.7** para Windows, macOS y Linux: la memoria local compartida `.9x` y el panel Hub donde apruebas, rechazas o pausas lo que tus asistentes de IA proponen vía MCP. Es una versión de pruebas. La validación en ordenadores reales y con usuarios viene después, y algunas piezas están en pausa consciente hasta tener esos datos.
[Descargar xen-node v0.02.7 ](https://9xadn.com/es/xen-node/)[Cómo funciona](https://9xadn.com/es/como-funciona/)

Actualizado el 25/12/2026

## Publicado hoy 16

- **xen-node v0.02.7 para Windows, macOS y Linux** — Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas.

- **Panel Hub visual** — El panel muestra los asistentes conectados alrededor de tu nodo local; cuando hay una acción pendiente, la tarjeta de decisión aparece por encima del Hub.

- **7 herramientas MCP** — Estado, memoria compartida (leer y guardar), reservas de intención (reclamar y liberar) y acciones (proponer y consultar su estado).

- **Memoria compartida .9x** — Lo que guarda un asistente, otro lo puede leer vía MCP. Cada entrada registra qué agente la escribió.

- **Reservas de intención (leases)** — Un asistente reserva un recurso antes de trabajar en él para que dos no trabajen en él a la vez.

- **Puerta de aprobación** — Las acciones propuestas esperan tu sí en el panel; el asistente nunca las aprueba.

- **Pausa y cierre ordenado** — «Pausar la coordinación» suspende la coordinación que pasa por 9xADN, y «Tanca 9xADN» detiene el programa con confirmación.

- **Memoria editable + «Solo lectura»** — Desde el panel puedes leer, crear, editar y borrar las notas de la memoria compartida .9x, y marcar criterios como «Solo lectura»: los asistentes pueden leerlos vía MCP, pero no sobrescribirlos.

- **Conexión MCP en 1 clic** — Conecta Claude Desktop o Grok Build desde el panel, sin editar JSON. Antes guarda una copia de seguridad con fecha (.9xadn.bak) de la configuración y conserva los demás servidores.

- **Panel en CA · ES · EN** — El panel de xen-node se puede usar en catalán, español e inglés con el selector de idioma de la barra superior.

- **Novedades de la v0.02.7 · Onboarding guiado en 4 pasos** — El primer uso guía por la memoria compartida: conectar el primer asistente, reiniciarlo, crear la primera nota compartida y comprobar que se puede leer.

- **Novedades de la v0.02.7 · Estados de conexión honestos y «Desconectar»** — El panel distingue «No configurado», «Configurado · pendiente de comprobación» y «Conexión verificada», según la actividad MCP real. «Desconectar» quita solo la entrada de 9xADN de la configuración del asistente, con copia de seguridad.

- **Novedades de la v0.02.7 · Cuaderno de memoria con notas protegidas** — La memoria se presenta como un cuaderno de notas del día a día, con «Título de la nota». Puedes marcar una nota con «Impide que los asistentes modifiquen esta nota», y queda con la insignia «Protegida contra cambios de las IA».

- **Novedades de la v0.02.7 · Contraste WCAG 2.2 AA** — Botones principales y enlaces con contraste suficiente para AA, y controles de al menos 44 px.

- **Novedades de la v0.02.7 · Registro de actividad MCP reforzado** — El registro local que permite distinguir una conexión verificada solo guarda clientes conocidos (Claude, Grok Build o desconocido) y herramientas conocidas, sin nombres de agente arbitrarios.

- **Demo interactiva en /beta/brots/** — El panel de brotes, en el navegador, sin instalar nada.

## Siguiente 3

- **Validación en ordenadores reales** — Probar la v0.02.7 en Windows y macOS reales, con dos clientes MCP (Claude Desktop y Grok Build) en un caso real de memoria compartida y aprobación.

- **Validación con 5 personas** — Sesiones cortas con personas que usan dos o más IAs al día, para ver dónde se atascan: instalación, MCP o valor.

- **Guía visual de los avisos** — Capturas reales de los avisos de SmartScreen (Windows) y Gatekeeper (macOS) para añadir una miniguía a la descarga.

## En pausa consciente 2

- **Relay remoto (server-beta)** — La aprobación remota desde el móvil fuera de casa queda congelada hasta validar el uso local.

- **Firma de código de pago** — Aplazada hasta que se demuestre un uso recurrente real. Mientras tanto, Windows o macOS pueden avisar la primera vez.

## Lo que 9xADN no hace

- No es un antivirus ni un bloqueo del sistema operativo: el control es cooperativo y solo cubre lo que pasa por su servidor MCP.

- «Pausar la coordinación» no cierra tus asistentes: pausa la coordinación que pasa por 9xADN.

- No impide que lo que envías a un asistente remoto, como Claude o ChatGPT, llegue a ese proveedor como siempre.

- Todavía no tiene firma de código: es una versión de pruebas.

## Qué ya es real y qué queremos validar

### Ya publicado

- Memoria compartida entre asistentes — En archivos .9x en tu ordenador, sin nube obligatoria ni telemetría.

- Tú decides en el panel — Aprueba, Rechaza o Pausa, en un solo lugar.

- Sincronización cifrada entre tus dispositivos — Los brotes .9x viajan cifrados de extremo a extremo (X25519) y firmados (Ed25519) por una carpeta que ya sincronices.

### Lo que queremos validar

- Que se instale sin fricción — En Windows y macOS reales, con los avisos del sistema.

- Que la memoria compartida sea útil — Entre dos IAs, en trabajo real del día a día.

- Que el panel Hub se entienda — Quién trabaja, quién espera permiso y qué comparten, de un vistazo.

- Que haya uso recurrente — Antes de añadir funciones nuevas o pagar la firma de código.
[Cómo funciona xen-node v0.02.7 ](https://9xadn.com/es/como-funciona/)

---
Beta con cuenta: te aviso cuando abra https://9xadn.com/es/estado/#llista · hola@9xadn.com
