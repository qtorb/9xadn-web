Canonical: https://9xadn.com/es/estado/
Updated: 2026-12-29

# Qué es real hoy y qué viene

Crea, replica y gobierna tus organismos digitales.

Preferimos decirlo claro. Hoy puedes descargar **9xADN v0.06.6** para Windows, macOS y Linux: el creador y gestor de tus organismos digitales personales (`.9x`), con 7 plantillas, incluida la de empezar desde cero, reglas humanas de solo lectura y el panel donde apruebas, rechazas o pausas lo que tus asistentes de IA proponen a través de 9xADN. Es una versión de pruebas. La validación en ordenadores reales y con usuarios viene después, y algunas piezas están en pausa consciente hasta tener esos datos.

[Descarga 9xADN v0.06.6](https://9xadn.com/es/descarga/) [Cómo funciona](https://9xadn.com/es/como-funciona/)

Actualizado el 29/12/2026

> Versión vigente: v0.06.6 · Código y CI verificados: 27 dic 2026

## De un vistazo

1. **Qué puedes probar hoy (v0.06.6)**: Panel local, 7 plantillas, incluida la de empezar desde cero, [exportación/importación .9x](https://9xadn.com/es/signals/plantillas-9x-exportables-y-limites/), reglas humanas de solo lectura, servidor MCP local y sincronización cifrada de extremo a extremo y firmada.
2. **Validación pendiente en ordenadores reales**: Pruebas de extremo a extremo en PC Windows y macOS reales con Claude Desktop y Grok Build, capturas reales del panel y firma/notarización del código.
3. **Fuera de alcance**: Cuentas en la nube, propagación no autorizada y ejecución en segundo plano sin tu aprobación.


## Qué ha cambiado últimamente

1. **29 dic 2026 · v0.06.6 — Etiquetas y plantillas más claras en el panel, permisos privados en Windows y paquete para Claude Desktop** — Ajustes > Réplica muestra una etiqueta visible en el campo de la carpeta de sincronización. Una propuesta solo aparece en el Inicio de su organismo. «Ver detalle» tiene el tamaño de los demás enlaces secundarios. Defensa integral y Defensa digital tienen cada una su propio subtítulo y su propia ilustración, y el panel técnico dice 10 eventos cerrados. En Windows, los archivos privados tienen permisos solo para el usuario actual, también en una carpeta personalizada o compartida. `xen-node mcp` puede arrancar sin `--casa`, y la versión incluye un paquete para Claude Desktop. **Por qué:** Cada pantalla debe decir claramente para qué sirve, y los archivos privados deben seguir siendo privados en todos los sistemas.
2. **29 dic 2026 · v0.06.5 — App de macOS firmada como paquete completo, y tres correcciones** — La app de macOS (Apple Silicon e Intel) ahora está firmada como paquete completo, y una app descargada ya no dice que está dañada; como no está notarizada, macOS sigue pidiendo que confirmes la primera apertura. La plantilla «Memoria compartida» crea el organismo con el nombre en el idioma elegido, Ajustes > Réplica muestra cada ordenador emparejado una sola vez, y un cambio pendiente de la réplica muestra el texto de la regla o de la nota. **Por qué:** La primera apertura en un Mac no debería decir que la app está dañada, y el panel debe mostrar nombres y cambios que se puedan leer.
3. **29 dic 2026 · v0.06.4 — Réplica cifrada de extremo a extremo** — La réplica entre tus ordenadores emparejados ahora está cifrada de extremo a extremo: cada copia se cifra con X25519 y XChaCha20-Poly1305 y después se firma con Ed25519. Ambos ordenadores deben actualizarse a la v0.06.4 e intercambiar una vez los nuevos códigos de emparejamiento. macOS y Linux tienen nuevos iconos. **Por qué:** El servicio de sincronización solo ve archivos cifrados, y solo tus ordenadores emparejados pueden leer el contenido.
4. **29 dic 2026 · v0.06.3 — La marca 9xADN dentro de la app** — El menú de la izquierda empieza con el logotipo **9xADN** (**9x** en turquesa, **ADN** en tinta). Los botones principales usan el turquesa de marca. El icono de la app es el **9x** turquesa sobre blanco, en la pestaña del navegador, en el .exe de Windows y en la bandeja de Windows. Las tarjetas de plantillas del primer arranque y de **+ Nuevo organismo** usan las mismas imágenes y colores de organismo que 9xadn.com. **Por qué:** La app y la web deben parecer el mismo producto, 9xADN, desde la primera pantalla.
5. **29 dic 2026 · v0.06.2 — Empieza desde una plantilla, también desde la web** — La primera vez, **Inicio** pregunta **¿Qué quieres que haga tu organismo?** y muestra tarjetas grandes de plantillas; un clic crea el organismo. Un enlace de 9xadn.com abre el panel con una plantilla preseleccionada y muestra una pantalla de confirmación: no se crea nada hasta que lo confirmas. Las notas de ejemplo de la demo antigua ya no se añaden, y una actualización nunca borra las notas existentes. Las reglas de las plantillas se muestran en lenguaje llano. **Por qué:** Puedes empezar por el resultado que quieres, y confirmas antes de que se cree ningún organismo.
6. **29 dic 2026 · v0.06.1 — Un panel guiado y práctico** — Un botón destacado, **+ Nuevo organismo**, en el menú de la izquierda abre un selector guiado con 7 plantillas, y cada plantilla explica para qué sirve. Ahora cada pantalla explica qué estás viendo, qué puedes hacer y para qué sirve. **Memoria** incluye ejemplos y explica qué hacen **Proteger** y **Versiones anteriores**. **Exploración** te guía en 3 pasos (este ordenador, la Wi-Fi y una web) y muestra qué puertos están abiertos y qué programa los ha abierto. **Tus IA** explica qué lee cada IA, su estado y cada límite de lectura, y **Ajustes** explica cada tarjeta. **Por qué:** Debes entender todas las pantallas y saber cuál es el siguiente paso, sin tener que adivinarlo.
7. **29 dic 2026 · v0.06.0 — Organismo de Defensa Integral y panel local en el puerto 18790** — Nueva plantilla `.9x` independiente de **Defensa Integral**, en inglés, catalán y español, con tres recolectores de solo lectura para Windows, macOS y Linux: apps de IA y servidores MCP activos, puertos locales de IA (solo locales o expuestos a la red local) y conexiones salientes a APIs de IA. Las comprobaciones de configuración solo miran los metadatos de los archivos y nunca leen secretos. Inicio y Exploración muestran los resultados en tarjetas claras, y **Autoriza esta app** marca una app como aprobada con un solo clic. La dirección por defecto del panel local pasa de `127.0.0.1:8790` a `127.0.0.1:18790`. **Por qué:** Debes ver qué apps de IA, puertos locales de IA y conexiones de IA hay en tu propio ordenador, mientras 9xADN solo observa y no cambia nada.
8. **28 dic 2026 · v0.05.2 — Pestaña del navegador con la marca y recorrido guiado de 4 pasos en Inicio** — La pestaña del navegador muestra ahora el favicon de 9xADN, y el título sigue la vista actual, por ejemplo **9xADN · Inicio**. Inicio muestra un recorrido numerado de 4 pasos, **1 Organismo → 2 IA conectada → 3 Primera exploración → 4 Réplica**, con una barra de progreso, el recuento real de pasos completados y el siguiente paso destacado. El recorrido se puede ocultar y volver a mostrar desde Ajustes. El contenido principal queda centrado para que las pantallas anchas mantengan una jerarquía más clara. **Por qué:** Debes reconocer 9xADN en la pestaña del navegador, e Inicio debe mostrar en qué punto del recorrido estás y qué hacer a continuación.
9. **28 dic 2026 · v0.05.1 — Interfaz reconstruida desde cero, con un onboarding numerado de 3 pasos** — El panel de escritorio se ha reconstruido desde una hoja en blanco, con un diseño sereno de estilo MITO y una jerarquía visual clara. El onboarding de la primera apertura muestra los pasos numerados **1 Organismo · 2 Conectar una IA · 3 Primera prueba** y una barra de progreso, un paso por pantalla. El selector de idioma **EN · CA · ES** está en la cabecera, arriba a la derecha, en todas las pantallas. Las revisiones del Wi-Fi y las auditorías web se muestran en tarjetas legibles, sin JSON en bruto, sin la marca `[EVIDENCE]` y sin ningún hash técnico; los datos técnicos quedan plegados en **Ver datos técnicos**. Las reglas de plantilla de Memoria siguen el idioma elegido, **Tus IA** tiene una vista propia y Ajustes se organiza en 5 tarjetas claras. **Por qué:** Quien abre 9xADN por primera vez debe ver dónde está y qué hacer a continuación, y cada resultado debe explicarse en lenguaje llano.
10. **28 dic 2026 · v0.05.0 — Onboarding guiado en 3 pasos e Inicio diario ultra-limpio** — La primera vez que abres 9xADN, una guía sin distracciones muestra un paso por pantalla: tu organismo, un prompt de prueba MCP copiable para Claude Desktop o Grok Build que muestra **✓ Conectado y leído** cuando el asistente lee la memoria, y la primera exploración. La barra del onboarding tiene un selector **EN · CA · ES**, y la guía se puede volver a abrir desde Ajustes. El Inicio diario usa una barra lateral mínima de 4 ítems (**Inicio**, **Memoria**, **Exploración** y **Ajustes**), una sola acción principal, **Explorar ahora**, una tarjeta de aprobación solo cuando hay algo esperando tu decisión, y la memoria reciente en una lista plana. En un organismo nuevo, **Explorar ahora** abre Exploración en lugar de devolver un error. **Por qué:** Quien abre 9xADN por primera vez debe entender qué es y qué hacer a continuación, y el Inicio diario debe mostrar solo lo que importa ahora.
11. **28 dic 2026 · v0.04.9 — Workspaces, barra lateral izquierda agrupada y 10 eventos de uso anónimos de lista cerrada** — Los Workspaces agrupan los organismos digitales por negocio, proyecto o cliente, de modo que los contextos no se mezclan. Los organismos existentes pasan a **Personal**. Un workspace vacío se queda vacío en lugar de mostrar un organismo de otro workspace, y crear un organismo con un workspace desconocido se rechaza. La barra lateral izquierda compacta pone los selectores de workspace y de organismo arriba y agrupa el resto bajo **Organismo** y **Sistema**, y cabe en 1280×720 sin desplazamiento. Las métricas de uso anónimas usan una lista cerrada de 10 eventos y ningún identificador de instalación. Tus equipos se pueden marcar como `channel: internal`, y el último evento se guarda en local en `last-telemetry.json`. **Por qué:** Los contextos de cada negocio, proyecto o cliente deben quedar separados, el panel debe poder leerse de un vistazo, y debes poder ver qué eventos anónimos se han enviado.
12. **28 dic 2026 · v0.04.8 — Inicio centrado en el organismo, versión visible, Exploración y Réplica en la barra lateral, y relevo al actualizar** — Inicio se abre ahora con el organismo activo, con su estado y una acción clara, **Explorar ahora** (o **Revisar las aprobaciones pendientes**). El pie de la barra lateral muestra siempre **9xADN v0.04.8**, y Exploración y Réplica son elementos de primer nivel de la barra lateral. El recuento de notas sale de la memoria real del organismo, y un asistente con una ruta MCP que apunta a una copia antigua se muestra como Necesita reconectar con un solo botón Reconectar. Cuando abres un 9xADN más nuevo mientras corre uno antiguo, un relevo local autenticado con token (`POST /api/relleu`, solo loopback) permite que el nuevo tome el relevo. Al arrancar, una configuración MCP que todavía apunta a un binario antiguo de 9xADN solo se actualiza si ese comando es un binario `xen-node`; un envoltorio propio se deja intacto. **Por qué:** Debes ver de un vistazo qué hace tu organismo y qué versión corre, sin estados contradictorios ni pasos manuales cuando actualizas.
13. **28 dic 2026 · v0.04.7 — Exploración programada, comprobaciones de solo lectura de la Wi-Fi y de la web, y réplica entre dispositivos autorizados** — Un organismo puede hacer rondas de exploración periódicas, apagadas por defecto y que «Detener todo» también detiene, y registrar lo que encuentra como evidencia. El sensor de solo lectura `wifi_posture` comprueba la red a la que está conectado este ordenador, el DNS, la VPN y los puertos que escucha este mismo ordenador, sin escanear otros dispositivos. `web_launch_audit` comprueba una web que autorices con la lista de 20 puntos antes de publicarla. La nueva plantilla Digital Defense Explorer está disponible en inglés, catalán y castellano. La réplica mediante una carpeta que eliges solo acepta instantáneas firmadas por dispositivos que has autorizado, cada una firmada con su propia clave Ed25519 local, y los conflictos se resuelven en el panel con Keep local o Accept replica. **Por qué:** Un organismo debe poder salir a comprobar tu ecosistema digital autorizado, y moverse entre tus propios dispositivos, sin aplicar cambios que no hayas aprobado.
14. **27 dic 2026 · v0.04.6 — Windows se abre sin consola, con icono en la bandeja y una sola copia en marcha** — El .exe de Windows es un programa con interfaz: al abrirlo ya no aparece una ventana negra de consola. Un icono en la bandeja ofrece Abrir 9xADN y Salir de 9xADN. Solo corre una copia a la vez. La puesta en marcha usa Empieza, Conecta y Primera comprobación. La compilación de Windows se analiza con Microsoft Defender y tiene una atestación de procedencia de GitHub de la ejecución 52175110867. **Por qué:** La primera apertura debe parecer una app de escritorio, y una segunda apertura debe volver al mismo panel.
15. **27 dic 2026 · v0.04.5 — Puesta en marcha guiada en tres pasos: Elige, Conecta, Comprueba** — Una instalación nueva ahora empieza con una puesta en marcha a pantalla completa en lugar del panel completo: eliges con qué empezar (SEO, GEO, Google Ads o Personal), conectas Claude Desktop o Grok Build y lo compruebas con una pregunta que copias. El paso de comprobación se pone verde solo cuando la IA ha leído de verdad tus reglas. Si una IA todavía apunta a una copia anterior de 9xADN, Inicio ofrece volver a conectarla, y la barra lateral usa nombres más claros. **Por qué:** Al abrirla por primera vez, el panel no decía qué había que hacer ni por dónde empezar.
16. **27 dic 2026 · v0.04.4 — Comprobaciones de ejecución nativas y acciones que solo se ejecutan después de aprobarlas** — Los organismos pueden declarar comprobaciones `http_audit` de solo lectura y acciones aprobadas. Importar una plantilla deja esas capacidades inactivas hasta que las activas en el panel. Una comprobación declarada se puede ejecutar con `9x_comprova_executa`; escribir una nota protegida o exportar un archivo espera tu aprobación, con un diff o una vista previa en la tarjeta de decisión. **Por qué:** Una plantilla debe poder decir qué hay que comprobar y qué hay que preparar, sin dar a un asistente permiso para actuar hasta que tú lo decidas.
17. **27 dic 2026 · v0.04.3 — Panel nuevo, notas protegidas por defecto y sincronización de todos los organismos** — Interfaz nueva del panel (Inicio, Memoria, Asistentes, Actividad y Configuración; el panel anterior se queda en `/tecnic`). Las notas que creas o editas quedan protegidas por defecto, Grok Build se reconoce por su nombre, «Oculta los importes» oculta más formas de escribir un importe, y las notas de todos los organismos llegan al otro ordenador emparejado. **Por qué:** El panel debe decirte dónde estás y qué hacer después, lo que escribes tú no lo debe cambiar un asistente, y trabajar con dos ordenadores no debe perder notas.
18. **26 dic 2026 · v0.04.2 — Acceso mínimo por asistente (`acces_assistents`)** — Se han añadido filtros de lectura por asistente (nivel `core`, lista de proyectos permitidos, redacción de importes y correos) a `9x_memoria_llegeix`, con recuentos en el Coverage Ledger. **Por qué:** No todos los asistentes de IA necesitan ver todos los correos de clientes ni todos los precios acordados.
19. **26 dic 2026 · v0.04.1 — Cinco eventos de uso anónimos activados por defecto** — Se han añadido 5 contadores de Umami Cloud de enumeración cerrada (desactivables con 1 clic o `DO_NOT_TRACK=1`) y se han actualizado las FAQ y el aviso de privacidad para que digan «por defecto». **Por qué:** Publicar sin saber si las instalaciones conectan realmente un asistente deja el trabajo de producto a ciegas, y la honestidad exige explicar el comportamiento activado por defecto antes de la descarga.
20. **26 dic 2026 · v0.04.0 — Comprobaciones en vivo de Guardian y Sentinel** — Se ha activado el bloqueo real de contradicciones (Project / Client Guardian) y el bloqueo de secretos en archivos (Personal Sentinel), con gobernanza declarativa y registro en el Coverage Ledger. **Por qué:** Las plantillas iniciales son más útiles cuando sus reglas aplican comprobaciones reales dentro de 9xADN, en lugar de ser notas pasivas.


## Publicado hoy

### v0.06.6

- **9xADN v0.06.6 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), más un paquete para Claude Desktop (.mcpb), con las sumas SHA-256 publicadas. Los paquetes de la app de macOS se firman completos (ad hoc) en runners macOS de GitHub. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions y tiene una atestación de procedencia de compilación de GitHub (ejecución 52620840659). Probada en runners de GitHub con macOS 15 (Apple Silicon e Intel) y Windows.
- **v0.06.6 · Panel más claro y permisos privados en Windows** El campo de la carpeta de sincronización con etiqueta, propuestas solo en su organismo, plantillas de defensa diferenciadas, 10 eventos en el panel técnico, archivos privados solo para el usuario actual en Windows y un paquete para Claude Desktop.

### v0.06.5

- **9xADN v0.06.5 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. Los paquetes de la app de macOS se firman completos (ad hoc) en runners macOS de GitHub. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52563138491). Probada en runners de GitHub con macOS 15 (Apple Silicon e Intel) y Windows.
- **v0.06.5 · App de macOS firmada como paquete completo, y tres correcciones** Una app de Mac descargada ya no dice que está dañada, el organismo de memoria compartida con el nombre en tu idioma, una fila por ordenador emparejado y el texto de un cambio pendiente.

### v0.06.4

- **9xADN v0.06.4 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52548207402).
- **v0.06.4 · Réplica cifrada de extremo a extremo** Réplica cifrada y firmada entre ordenadores emparejados, y nuevos iconos para macOS y Linux.

### v0.06.3

- **9xADN v0.06.3 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52537866488).
- **v0.06.3 · La marca 9xADN dentro de la app** Logotipo 9xADN en el menú lateral, turquesa de marca en los botones principales, icono de la app con el 9x turquesa y tarjetas de plantillas con las mismas imágenes y colores de organismo que la web.

### v0.06.2

- **9xADN v0.06.2 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52503424761).
- **v0.06.2 · Empieza desde una plantilla, también desde la web** Tarjetas de plantillas en el primer arranque, enlaces de activación desde la web con pantalla de confirmación, sin notas de ejemplo nuevas y sin borrar las notas existentes, y reglas de plantilla en lenguaje llano.

### v0.06.1

- **9xADN v0.06.1 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52487427653).
- **v0.06.1 · Un panel guiado y práctico** Botón destacado + Nuevo organismo con selector guiado de plantillas, explicaciones en todas las pantallas, ejemplos en Memoria, Exploración guiada en 3 pasos con los puertos y los programas que los han abierto, y explicaciones más claras en Tus IA y Ajustes.

### v0.06.0

- **9xADN v0.06.0 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52474690459).
- **v0.06.0 · Organismo de Defensa Integral y panel local en el puerto 18790** Nueva plantilla .9x de Defensa Integral en inglés, catalán y español, recolectores de solo lectura de apps de IA y servidores MCP activos, puertos locales de IA y conexiones salientes a APIs de IA, Autoriza esta app con un clic y panel local por defecto en 127.0.0.1:18790.

### v0.05.2

- **9xADN v0.05.2 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52370017184).
- **v0.05.2 · Pestaña del navegador con la marca y recorrido guiado de 4 pasos en Inicio** Favicon de 9xADN y títulos dinámicos de cada vista en la pestaña del navegador, recorrido numerado de 4 pasos en Inicio con barra de progreso y el siguiente paso destacado, y disposición centrada para pantallas anchas.

### v0.05.1

- **9xADN v0.05.1 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52360340734).
- **v0.05.1 · Interfaz reconstruida desde cero, con un onboarding numerado de 3 pasos** Pasos de onboarding numerados con barra de progreso, selector de idioma en la cabecera arriba a la derecha, tarjetas legibles de Wi-Fi y de auditoría web sin JSON en bruto, reglas de plantilla traducidas en Memoria, vista propia de Tus IA y Ajustes organizado en 5 tarjetas.

### v0.05.0

- **9xADN v0.05.0 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52350890103).
- **v0.05.0 · Onboarding guiado en 3 pasos e Inicio diario ultra-limpio** Onboarding sin distracciones con un paso por pantalla, prompt de prueba MCP copiable, detección de la lectura en directo y selector EN · CA · ES. Barra lateral mínima de 4 ítems, una tarjeta de aprobación solo cuando hay algo pendiente, memoria reciente en lista plana y Explorar ahora que abre Exploración en un organismo nuevo.

### v0.04.9

- **9xADN v0.04.9 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52303205056).
- **v0.04.9 · Workspaces, barra lateral izquierda agrupada y 10 eventos de uso anónimos de lista cerrada** Los Workspaces separan los organismos de cada negocio, proyecto o cliente, y los organismos existentes pasan a Personal. Barra lateral izquierda compacta con selectores de workspace y de organismo y grupos Organismo y Sistema, que cabe en 1280×720 sin desplazamiento. Lista cerrada de 10 eventos de uso anónimos, sin identificador de instalación, channel internal para tus equipos y una copia local last-telemetry.json.

### v0.04.8

- **9xADN v0.04.8 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows es un programa con interfaz gráfica compilado por GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52288015113).
- **v0.04.8 · Inicio centrado en el organismo, versión visible, Exploración y Réplica de primer nivel, y relevo al actualizar** Inicio centrado en el organismo activo con Explorar ahora. 9xADN v0.04.8 siempre visible en el pie de la barra lateral. Exploración y Réplica como elementos de primer nivel. Recuentos de notas y estados de los asistentes coherentes. Relevo local autenticado con token de una copia antigua en ejecución, y autorreparación segura de la ruta MCP que solo reescribe binarios xen-node.

### v0.04.7

- **9xADN v0.04.7 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows lo compila GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52253500483).
- **v0.04.7 · Exploración programada, wifi_posture, web_launch_audit y réplica entre dispositivos autorizados** Rondas de exploración periódicas con detección estable de cambios, apagadas por defecto. Dos sensores nuevos de solo lectura: wifi_posture (solo este ordenador) y web_launch_audit de 20 puntos. Plantilla Digital Defense Explorer (EN/CA/ES). Réplica de organismos .9x entre dispositivos autorizados mediante una carpeta que eliges, con firmas Ed25519 y resolución humana de conflictos.

### v0.04.6

- **9xADN v0.04.6 para Windows, macOS y Linux** Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows lo compila GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub (ejecución 52175110867).
- **v0.04.6 · Windows con interfaz, icono en la bandeja, una sola instancia y puesta en marcha más clara** Al abrir el .exe de Windows ya no aparece una ventana negra de consola. Un icono en la bandeja ofrece Abrir 9xADN y Salir de 9xADN, y solo corre una copia a la vez. La puesta en marcha es Empieza, Conecta y Primera comprobación. Las plantillas de nivel 2 siguen requiriendo la v0.04.4.

### v0.04.5

- **9xADN v0.04.5 para Windows, macOS y Linux**Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows lo compila y lo comprueba GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub.
- **v0.04.5 · Puesta en marcha guiada en tres pasos, Volver a conectar y barra lateral más clara**En una primera apertura, o cuando los datos anteriores nunca se habían usado, el panel abre una puesta en marcha a pantalla completa: 1 Elige (Guardián SEO técnico, GEO: entidad y autoridad, Google Ads: rendimiento o Personal, con las plantillas reales de nivel 2 y tu dominio), 2 Conecta (Claude Desktop o Grok Build) y 3 Comprueba (una pregunta para copiar; el paso se pone verde solo cuando la IA ha leído de verdad tus reglas). Si una IA todavía apunta a una copia anterior de 9xADN, Inicio ofrece volver a conectarla. La barra lateral usa nombres más claros (Reglas y notas, Tus IA, Ayuda) y cabe en una pantalla de portátil de 1280×720. En Configuración está Repetir la puesta en marcha.

### v0.04.4

- **9xADN v0.04.4 para Windows, macOS y Linux**Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows lo compila y lo comprueba GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub.
- **v0.04.4 · Comprobaciones de ejecución nativas, acciones aprobadas y plantillas de nivel 2**Un organismo puede declarar comprobaciones http_audit de solo lectura y acciones aprobadas (aplica_nota y exporta_artefacte). Importar una plantilla nunca activa esas capacidades: quedan inactivas hasta que pulsas Activar en el panel. Un asistente conectado puede ejecutar una comprobación declarada con 9x_comprova_executa. Los cambios que escriben una nota protegida o exportan un CSV o un JSON solo se ejecutan cuando los apruebas, y la tarjeta de decisión muestra el diff o la vista previa. Las plantillas de nivel 2 de SEO, GEO y Google Ads requieren la v0.04.4.

### v0.04.3

- **9xADN v0.04.3 para Windows, macOS y Linux**Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas. El .exe de Windows lo compila y lo comprueba GitHub Actions, se analiza con Microsoft Defender y tiene una atestación de procedencia de compilación de GitHub.
- **v0.04.3 · Panel nuevo, las notas que escribes quedan protegidas y sincronización de todos los organismos**El panel tiene una interfaz nueva: Inicio, Memoria, Asistentes, Actividad y Configuración, en inglés, catalán y español; el panel anterior se queda en /tecnic, dentro de Configuración > Opciones técnicas. Las notas que creas o editas quedan protegidas («solo lectura») por defecto. Grok Build se reconoce por su nombre, y un asistente solo cuenta como conectado si ha leído la memoria después de conectarlo. «Oculta los importes» ahora también oculta importes escritos como «12.400 euros», «15 k€», «12 400 €» y con espacios Unicode. Las notas de todos los organismos, no solo del primero, llegan ahora al otro ordenador emparejado. Una nota protegida editada en el otro ordenador sigue sin sobrescribirse aquí.

### v0.04.2

- **9xADN v0.04.2 para Windows, macOS y Linux**Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas.
- **v0.04.2 · Acceso mínimo por asistente (lecturas acotadas y redacción)**Con acces_assistents en la gobernanza de un organismo, puedes limitar, para cada asistente (Claude Desktop, Grok Build, otros o todos), qué devuelve 9x_memoria_llegeix: solo la memoria core y solo los proyectos que permitas. Los importes y las direcciones de correo se pueden ocultar en la respuesta. Los archivos del disco nunca se modifican, y cada lectura filtrada queda registrada en el Coverage Ledger solo con recuentos. Sin acces_assistents, las lecturas se comportan exactamente como antes.

### v0.04.1

- **9xADN v0.04.1 para Windows, macOS y Linux**Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas.
- **v0.04.1 · Métricas de uso anónimas activadas por defecto (baja con 1 clic)**A partir de la v0.04.1, la app de escritorio puede enviar métricas de uso anónimas activadas por defecto (baja con 1 clic) a Umami Cloud (app.9xadn.com): 5 eventos básicos (app_start, app_organism_created, app_assistant_connected, app_sync_paired y app_template_exported) solo con la versión de la app, el sistema operativo, la arquitectura y etiquetas de una lista cerrada, y sin ningún dato personal (nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria). Están activas por defecto y se pueden desactivar con el interruptor de 1 clic arriba del todo en Ajustes (EN / CA / ES) o definiendo DO_NOT_TRACK=1 o XEN_TELEMETRIA=0.

### v0.04.0

- **9xADN v0.04.0 para Windows, macOS y Linux**Paquetes para Windows, macOS (Apple Silicon e Intel) y Linux (.deb y .tar.gz), con las sumas SHA-256 publicadas.
- **v0.04.0 · Memoria core y archive, consolidación, Coverage Ledger y plantillas vivas**La memoria se divide en notas core, que se devuelven por defecto, y notas archive, que se devuelven al buscar. La consolidación local determinista propone pasar al archivo las entradas caducadas, duplicadas o sustituidas y elevar a regla humana los rechazos repetidos; no cambia nada hasta que lo aplicas o lo descartas en el panel. El Coverage Ledger registra cada decisión del harness con la regla que la permitió o bloqueó, y el historial de reglas humanas tiene versiones. Los organismos pueden tener gobernanza declarativa (herramientas permitidas, evidencia requerida). Project / Client Guardian bloquea las contradicciones con precios, costes, alcance, plazos o decisiones registrados, y Personal Sentinel bloquea los archivos de texto que contienen un secreto real y detiene las copias de carpetas mientras está pausado o hibernado. Límite: la gobernanza y los ajustes de acceso mínimo por asistente se quedan en el ordenador donde los configuras.

### v0.03.x

- **v0.03.0 · Creador y gestor de organismos digitales**Desde el panel puedes crear, cambiar, pausar, reanudar, hibernar y borrar organismos digitales personales (.9x). Hay tres plantillas de partida: Multi-LLM Context, Project / Client Guardian y Personal Sentinel. Puedes exportar un organismo como plantilla .9x gratuita (nombre, misión, plantilla de origen, reglas humanas, reglas de gobernanza opcionales y metadatos de formato, nunca notas privadas, memoria ni historial) e importar una plantilla con un clic. Las reglas humanas solo se pueden editar en el panel; los asistentes las reciben por MCP como solo lectura. Si el organismo activo está pausado o hibernado, el MCP rechaza las escrituras de memoria, las reservas y las propuestas de acción. La memoria compartida existente se mantiene en Multi-LLM Context. La sincronización entre tus dispositivos todavía solo cubre ese organismo inicial.
- **v0.03.1 · Correcciones de los organismos**Las reglas humanas llegan intactas a los asistentes por MCP, aunque mencionen palabras como «password» o «token». El organismo inicial Multi-LLM Context arranca con sus dos reglas de serie, borrarlo también elimina su memoria tal como dice el diálogo, las respuestas MCP muestran el organismo activo y su estado, el panel refresca los organismos, y un organismo pausado bloquea la liberación de intenciones y la sincronización.
- **v0.03.2 · Enrutado por organismo, memoria bitemporal, paquetes .9x y sincronización**Todas las herramientas MCP aceptan un parámetro de organismo, y las reservas y los descartes se guardan por organismo. Los asistentes reciben por MCP tu condición «Reconsidera si…». Puedes editar el nombre, la misión y los rasgos opcionales de un organismo. La memoria es bitemporal (valid_from, valid_until, superseded_by, as_of). Un organismo se puede exportar e importar como paquete .9x completo, además de las plantillas gratuitas limpias, y la sincronización entre tus dispositivos se amplió a todos los organismos, incluidas sus reglas humanas y notas.

### Anteriores

- **v0.2.4 · Panel visual**El panel muestra los asistentes conectados alrededor de 9xADN en tu ordenador; cuando hay una acción pendiente, la tarjeta de decisión aparece por encima del diagrama de tus asistentes.
- **v0.2.0 · 7 herramientas MCP**Estado, memoria compartida (leer y guardar), reservas (reclamar y liberar) y acciones (proponer y consultar su estado).
- **v0.2.0 · Memoria compartida .9x**Lo que guarda un asistente, otro lo puede leer. Cada entrada registra qué asistente la escribió.
- **v0.2.0 · Reservas**Un asistente reserva un recurso antes de trabajar en él para que dos no trabajen en él a la vez.
- **v0.2.0 · Puerta de aprobación**Las acciones propuestas esperan tu sí en el panel; el asistente nunca las aprueba.
- **Cierre en la v0.2.3 · Pausa en la v0.2.4 · Pausa y cierre ordenado**«Pausar la coordinación» suspende la coordinación que pasa por 9xADN, y «Cerrar 9xADN» detiene el programa con confirmación.
- **v0.2.5 · Memoria editable + «Solo lectura»**Desde el panel puedes leer, crear, editar y borrar las notas de la memoria compartida .9x, y marcar criterios como «Solo lectura»: los asistentes pueden leerlos, pero no sobrescribirlos.
- **v0.2.5 · Conexión MCP en 1 clic**Conecta Claude Desktop o Grok Build desde el panel, sin editar JSON. Antes guarda una copia de seguridad con fecha (.9xadn.bak) de la configuración y conserva los demás servidores.
- **v0.2.5 · Panel en CA · ES · EN**El panel de 9xADN se puede usar en catalán, español e inglés con el selector de idioma de la barra superior.
- **v0.2.6 · Onboarding guiado en 4 pasos**El primer uso guía por la memoria compartida: conectar el primer asistente, reiniciarlo, crear la primera nota compartida y comprobar que se puede leer.
- **v0.2.6 · Estados de conexión honestos y «Desconectar»**El panel distingue «No configurado», «Configurado · pendiente de comprobación» y «Conexión verificada», según la actividad MCP real. «Desconectar» quita solo la entrada de 9xADN de la configuración del asistente, con copia de seguridad.
- **v0.2.6 · Cuaderno de memoria con notas protegidas**La memoria se presenta como un cuaderno de notas del día a día, con «Título de la nota». Puedes marcar una nota con «Impide que los asistentes modifiquen esta nota», y queda con la insignia «Protegida contra cambios de las IA».
- **v0.2.6 · Contraste WCAG 2.2 AA**Botones principales y enlaces con contraste suficiente para AA, y controles de al menos 44 px.
- **v0.2.6 · Registro de actividad MCP reforzado**El registro local que permite distinguir una conexión verificada solo guarda clientes conocidos (Claude, Grok Build o desconocido) y herramientas conocidas, sin nombres de agente arbitrarios.
- **v0.02.8 · Criterios con excepción**«Nuevo criterio» en la memoria compartida guarda un proyecto, la regla y, si hace falta, una excepción. Queda como una nota normal en un formato legible, y Claude Desktop y Grok Build leen la regla y la excepción juntas. Las notas existentes y «Solo lectura» siguen funcionando.
- **v0.02.8 · Copiar resumen en Markdown**Un clic copia los criterios y las notas elegidos en Markdown, sin fechas, rutas ni identificadores internos, para pegarlos en ChatGPT web o Gemini web o enviarlos a un colaborador.
- **v0.02.8 · Contadores de uso estrictamente locales**La tarjeta discreta «Uso local» cuenta días activos, sesiones, lecturas de la memoria en un día posterior, asistentes verificados, notas y criterios guardados y resúmenes copiados. Solo se guardan en tu ordenador, no se envían a ningún sitio y se reinician en un clic.
- **v0.02.9 · Filtro por proyecto**9x_memoria_llegeix acepta un filtro opcional «projecte» para que un asistente lea solo las notas y los criterios de un proyecto; sin filtro, devuelve todas las entradas como siempre. El panel añade una barra de filtro por proyecto encima de la memoria compartida. El filtro es voluntario, no un control de acceso.
- **v0.02.9 · «Reconsidera si…» al rechazar**Cuando rechazas una propuesta, puedes añadir una condición opcional de una línea. Los rechazos se guardan localmente y se muestran en «Descartes y reconsideración», y puedes borrarlos.
- **v0.02.9 · «¿Por qué ha vuelto a pasar?», diagnóstico local**Una comprobación determinista que solo se ejecuta en tu ordenador, sin ningún modelo externo ni red, compara las notas y los criterios guardados con la última lectura de la memoria de un asistente y da uno de cinco resultados con un paso siguiente.
- **v0.02.10 · Memoria versionada con Antes / Ahora y restauración**9xADN guarda automáticamente el historial local de cada nota o criterio cuando se edita o se borra. «Historial (N)» muestra cada versión anterior con la comparación Antes / Ahora, y «Restaura esta versión» recupera una; la restauración también queda guardada, así que se puede deshacer. Las notas borradas se pueden recuperar con un clic.
- **v0.02.10 · Instrucciones de consulta MCP automáticas**Cuando un asistente se conecta, el servidor MCP envía el campo estándar «instructions» para que lea los criterios y las excepciones guardados antes de trabajar en un proyecto. También ofrece el prompt «consulta_criteris», y el panel tiene el botón «Copiar instrucción para el asistente» para los asistentes que no leen las instrucciones solos.
- **v0.02.11 · Retoques de UX y accesibilidad**El panel está traducido por completo en inglés, catalán y español, el foco de teclado se ve en Aprobar y Rechazar, Rechazar funciona con un solo clic (la condición opcional «Reconsiderar si…» queda en «Rechazar con condición…»), las etiquetas de los criterios cumplen el contraste WCAG AA y los controles miden al menos 44 px. La cabecera de Memoria mantiene «+ Nuevo criterio» y «Copiar resumen en Markdown», con el resto de acciones en un menú «⋯», y «Uso local» y «Descartes y reconsideración» pasan a Actividad.
- **Web · Demo interactiva en la portada**Tres escenas con datos de ejemplo, en el navegador, sin instalar nada.


## Siguiente

3

- **Validación en ordenadores reales**Probar la v0.06.6 en Windows y macOS reales, con dos asistentes (Claude Desktop y Grok Build) en un caso real de memoria compartida y aprobación.
- **Validación con 5 personas**Sesiones cortas con personas que usan dos o más IAs al día, para ver dónde se atascan: instalación, MCP o valor.
- **Guía visual de los avisos**Capturas reales de los avisos de SmartScreen (Windows) y Gatekeeper (macOS) para añadir una miniguía a la descarga.

## En pausa consciente

2

- **Relay remoto (server-beta)**La aprobación remota desde el móvil fuera de casa queda congelada hasta validar el uso local.
- **Firma de código de pago**Aplazada hasta que se demuestre un uso recurrente real. Mientras tanto, Windows o macOS pueden avisar la primera vez.

## Lo que 9xADN no hace

- No es un antivirus ni un bloqueo del sistema operativo: tu aprobación solo cubre lo que tus asistentes proponen a través de 9xADN.
- «Pausar la coordinación» no cierra tus asistentes: pausa la coordinación que pasa por 9xADN.
- No impide que lo que envías a un asistente remoto, como Claude o ChatGPT, llegue a ese proveedor como siempre.
- Todavía no tiene firma de código: es una versión de pruebas.

## Qué ya es real y qué queremos validar

### Ya publicado

- Memoria compartida entre asistentesEn archivos .9x en tu ordenador, sin nube obligatoria y, desde la v0.04.1, con métricas de uso anónimas activadas por defecto (baja con 1 clic) que puedes desactivar.
- Tú decides en el panelAprueba, Rechaza o Pausa, en un solo lugar.
- Sincronización cifrada de extremo a extremo y firmada entre tus dispositivosLos datos viajan por una carpeta que ya sincronices. Cada ordenador emparejado cifra de extremo a extremo lo que comparte para tus otros ordenadores emparejados y lo firma (Ed25519). Solo se aceptan datos firmados por los ordenadores emparejados. El servicio de sincronización solo ve archivos cifrados. Solo datos, nunca ejecutables. Solo se actualizan los organismos que ya existen en el otro ordenador con el mismo identificador. La gobernanza y los ajustes de acceso mínimo por asistente se quedan en el ordenador donde los configuras.

### Lo que queremos validar

- Que se instale sin fricciónEn Windows y macOS reales, con los avisos del sistema.
- Que la memoria compartida sea útilEntre dos IAs, en trabajo real del día a día.
- Que el panel se entiendaQuién trabaja, quién espera permiso y qué comparten, de un vistazo.
- Que haya uso recurrenteAntes de añadir funciones nuevas o pagar la firma de código.

[Cómo funciona 9xADN v0.06.6](https://9xadn.com/es/como-funciona/)
