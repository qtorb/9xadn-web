Canonical: https://9xadn.com/es/xen-node/
Updated: 2026-12-26

# Descarga el creador y gestor de tus organismos digitales.

Crea, replica y gobierna tus organismos digitales.

Descarga 9xADN v0.04.4 en tu ordenador. Se abre con un doble clic y muestra el panel en el navegador, donde creas, cambias, pausas, hibernas y exportas organismos digitales `.9x` y apruebas o rechazas lo que tus asistentes te proponen a través de 9xADN.

Creador y gestor de tus organismos digitales personales (.9x), en tus propios dispositivos. Solo en tus dispositivos autorizados: replica datos .9x cifrados, nunca ejecutables. Sin cuenta obligatoria.

> Versión vigente: v0.04.4 · Código y CI verificados: 27 dic 2026 · Prueba en hardware real Windows/macOS: prevista 27 dic 2026

[Descarga 9xADN v0.04.4](https://9xadn.com/es/xen-node/#descarrega)

Descarga

## Descargas

- Windows (amd64): [xen-node-windows-amd64.exe](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-windows-amd64.exe)
- macOS Apple Silicon · 9xADN.app (.zip): [9xADN-macos-apple-silicon.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-apple-silicon.zip)
- macOS Intel · 9xADN.app (.zip): [9xADN-macos-intel.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-intel.zip)
- Linux · Ubuntu, Debian, Mint (.deb): [9xADN-linux-amd64.deb](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.deb)
- Linux · otras distribuciones (.tar.gz): [9xADN-linux-amd64.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.tar.gz)

Antes de descargar

Versión de pruebas v0.04.4, sin firma: SmartScreen de Windows o Gatekeeper de macOS pueden mostrarte un aviso, y la validación en Windows y macOS reales aún está en curso. Qué verás y cómo abrirlo →

**Qué pasa después**

1. El panel local se abre en el navegador, en `127.0.0.1`.
2. Conecta Claude Desktop o Grok Build desde el panel (primero guarda una copia de seguridad de la configuración del asistente).
3. Reinicia el asistente y comprueba que puede leer 1 nota de ejemplo.

Cuando termine la descarga, abre este archivo (`xen-node-windows-amd64.exe`). 9xADN abrirá el panel local en el navegador (`127.0.0.1`) — funciona en tu ordenador.

## Descarga 9xADN

### Este programa es para el ordenador.

Abre este enlace desde tu PC o Mac y descárgalo allí:

`9xadn.com/es/xen-node`

 Para tu ordenador

### Windows
 [Descargar para Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-windows-amd64.exe) `xen-node-windows-amd64.exe` · v0.04.4 · un solo archivo, sin instalador

¿Usas Fedora, Arch, openSUSE u otra distribución? [Descargar 9xADN-linux-amd64.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.tar.gz)

### Otros sistemas
¿Tienes un Mac? Si es de 2020 o posterior, normalmente es Apple Silicon. Si no lo sabes, mira el menú de la manzana → Acerca de este Mac: si pone «Chip», es Apple Silicon; si pone «Procesador», es Intel.


- Organismos digitales con memoria propia. Lo que guardas con una IA, otra lo puede leer, sin copiar y pegar. Cada entrada registra qué asistente la ha escrito.
- Apruebas lo que te proponen a través de 9xADN. Las acciones que Claude Desktop, Grok Build u otros asistentes te proponen a través de 9xADN esperan tu aprobación en el panel. Los asistentes se conectan mediante MCP, el protocolo abierto que permite que las aplicaciones de IA de escritorio se conecten a herramientas locales.
- Local, sin nube obligatoria. La memoria `.9x` vive en tu ordenador. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud; puedes desactivarlos con un clic. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.

¿Prefieres ver cómo funciona antes de instalar nada? [Prueba la demo interactiva →](https://9xadn.com/es/#demo-hub)

De un vistazo

## Cómo trabajan juntos tus asistentes con 9xADN

Ejemplo: Claude Desktop guarda un criterio en la memoria compartida y Grok Build quiere aplicarlo. 9xADN, en tu ordenador, te muestra la propuesta y espera tu decisión.

Diagrama de ejemplo: Claude Desktop guarda un criterio en la memoria compartida .9x de 9xADN, en tu ordenador. Grok Build lee esa memoria y pide permiso para aplicar el criterio. La propuesta aparece en el panel, donde tú decides: Aprueba, Rechaza o Pausa. Otros asistentes compatibles pueden conectarse al mismo 9xADN de tu ordenador.

Después de descargar

## Tres pasos, sin terminal

- Descarga 9xADN

Descárgalo para tu ordenador con el botón de arriba.

- Ábrelo con un doble clic

Haz doble clic en `xen-node-windows-amd64.exe`. 9xADN se abrirá automáticamente en tu navegador.

Haz doble clic en el `.zip` para descomprimir 9xADN.app. Después haz clic derecho sobre 9xADN.app → «Abrir» → «Abrir», y 9xADN se abrirá en tu navegador, sin ninguna ventana de terminal.

Con el `.deb` (Ubuntu, Debian, Mint), haz doble clic para instalarlo y abre 9xADN desde el menú de aplicaciones. Con el `.tar.gz` (Fedora, Arch…), descomprímelo y haz doble clic en `install-desktop.sh` o en `xen-node`: ya tienen el permiso de ejecución.

Abre el archivo descargado con un doble clic. 9xADN se abrirá automáticamente en tu navegador.

- Sigue el asistente

La configuración guiada te lleva por 4 pasos: conectar el primer asistente, reiniciarlo, crear la primera nota compartida y comprobar que se puede leer. El panel está disponible en catalán, español e inglés (elige el idioma con el selector CA · ES · EN de la barra superior). Cuando termines, pulsa «Cerrar 9xADN» al pie del panel y confirma; 9xADN se detiene del todo, sin terminal.

Permisos

## ¿Qué controlas con 9xADN?

Qué pueden hacer los asistentes conectados a través de 9xADN, y qué queda fuera de su control.

9xADN no es un antivirus ni bloquea el sistema operativo. La aprobación es cooperativa: solo cubre las acciones y las escrituras de archivos que los asistentes proponen a través de 9xADN, que esperan en el panel hasta que las apruebas o las rechazas. Si un asistente escribe directamente en el disco, fuera de 9xADN, 9xADN no lo detiene.

 | Acción del asistente | Qué pasa
 | Consultar notas compartidas | Los asistentes conectados pueden consultarlas.
 | Guardar una nota editable | Los asistentes pueden crearla o actualizarla vía 9xADN.
 | Modificar una nota protegida | 9xADN rechaza la modificación del asistente.
 | Presentar una propuesta de acción | Espera tu aprobación.
 | Acceder directamente a archivos del disco | Queda fuera del control de 9xADN.

Si tu ordenador te avisa

## Si Windows o macOS te avisan al abrirlo

La v0.04.4 es una versión de pruebas y todavía no tiene firma digital de código. Por eso Windows y macOS te piden confirmación antes de abrir un programa de un editor que no pueden verificar. Si decides continuar, puedes hacerlo así, sin escribir ningún comando. En Linux no aparece ningún aviso:

### Windows

Haz doble clic en el `.exe`. Si aparece una pantalla azul que dice «Windows protegió su PC»:

- Haz clic en «Más información».
- Haz clic en «Ejecutar de todas formas».

### macOS

Haz doble clic en el `.zip` para descomprimir 9xADN.app. Si dice que «No se puede abrir…» porque Apple no puede verificar al desarrollador:

- Haz clic derecho (o Control + clic) sobre 9xADN.app.
- Elige «Abrir».
- Vuelve a hacer clic en «Abrir».

En macOS Sequoia, si Apple te lo impide, ve a Ajustes del Sistema → Privacidad y seguridad y pulsa «Abrir igualmente». No se abre ninguna ventana de terminal.

### Linux

- Ubuntu, Debian, Mint (`.deb`): haz doble clic en el archivo para instalarlo y abre 9xADN desde el menú de aplicaciones.
- Fedora, Arch, openSUSE… (`.tar.gz`): descomprímelo y haz doble clic en `install-desktop.sh` (lo añade al menú de aplicaciones solo para ti, sin contraseña de administrador) o en `xen-node`. Ya tienen el permiso de ejecución.

### Comprueba que el archivo es el original (SHA-256)

Una suma SHA-256 comprueba la integridad del archivo: que es exactamente el que se ha publicado y no se ha alterado. No verifica la identidad de quien lo publica.

- Windows (amd64): [xen-node-windows-amd64.exe](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-windows-amd64.exe) · SHA-256 `1b021bf575c2f4f00a66996fb1c9336c761c4d67550a4ff4e0d080eac6bc90ff`
- macOS Apple Silicon · 9xADN.app (.zip): [9xADN-macos-apple-silicon.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-apple-silicon.zip) · SHA-256 `17bbc4bc6a8ffb7f69a697c9502ed27f1ff4f1b5ccd40ca27a4e83e03497b3a0`
- macOS Intel · 9xADN.app (.zip): [9xADN-macos-intel.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-intel.zip) · SHA-256 `8fb17441887340d8981652d21c64e34fe60876b371a5765015bca0057084b066`
- Linux · Ubuntu, Debian, Mint (.deb): [9xADN-linux-amd64.deb](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.deb) · SHA-256 `5b4e3ca1afee81cce54884ff7c55019f0d4eb47e788284a6c59bd413a73a8df1`
- Linux · otras distribuciones (.tar.gz): [9xADN-linux-amd64.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.tar.gz) · SHA-256 `d0abf379c5bec33d69bc97018ebd040d04e53ec3cf5a6e085525f763b31a49a0`
- macOS Apple Silicon · binario para la terminal (arm64): [xen-node-darwin-arm64](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-darwin-arm64) · SHA-256 `00547f79b5abddc8266895a9a926abd329ecbac5f1577fa1b0def863fe327238`
- macOS Intel · binario para la terminal (amd64): [xen-node-darwin-amd64](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-darwin-amd64) · SHA-256 `971f886527168045f74c497a2207b939e93b3d20f30e05707f1b738942c41c86`
- Linux · binario para la terminal (amd64): [xen-node-linux-amd64](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-linux-amd64) · SHA-256 `e6482400076ac15c0402631964229d4d34ac08686951b49b0c160a90bec8a13a`
- Sumas de verificación: [SHA256SUMS.txt](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/SHA256SUMS.txt)

Para comprobar la descarga: en Windows, `Get-FileHash .\xen-node-windows-amd64.exe -Algorithm SHA256`; en macOS, `shasum -a 256 9xADN-macos-*.zip`; en Linux, `sha256sum -c SHA256SUMS.txt`. Debe coincidir con la suma de arriba.

### Para usuarios avanzados (terminal y varios dispositivos)

### Desde la terminal

Sin argumentos, `xen-node` arranca el modo aplicación: prepara la carpeta privada del usuario, abre el panel local en `127.0.0.1` y abre el navegador. Todos los comandos de la CLI siguen pidiendo `--casa` y `--bustia`.

```
# Windows (PowerShell), desde la carpeta Descargas
cd $HOME\Downloads
Rename-Item .\xen-node-windows-amd64.exe xen-node.exe
.\xen-node.exe            # modo aplicación: abre el panel en el navegador
.\xen-node.exe --help
```

```
# macOS / Linux, desde la carpeta Descargas
cd ~/Downloads
mv xen-node-darwin-arm64 xen-node   # o xen-node-darwin-amd64 / xen-node-linux-amd64
chmod +x xen-node
./xen-node               # modo aplicación: abre el panel en el navegador
./xen-node --help
```

En macOS, si Gatekeeper todavía lo bloquea, también puedes quitar la marca de cuarentena con `xattr -d com.apple.quarantine xen-node`.

### Entre varios dispositivos

Para conectar dos dispositivos tuyos, crea un nodo en cada uno con `inicialitza`, emparéjalos con `aparella` y pon el buzón dentro de una carpeta que ya sincronices (Dropbox, iCloud o Syncthing). Los archivos `.9x` viajan cifrados de extremo a extremo, y desde la versión 0.2.2 también viajan la memoria compartida y los resúmenes de las reservas de los asistentes de IA, nunca los tokens ni los valores.

```
./xen-node inicialitza --casa ./node --node "dispositivo:portatil" --propietari "mi-nombre" --classe dispositiu
./xen-node aparella --casa ./node --bustia ./buzon-compartido --node <nodo-del-otro> --x25519 <clave> --ed25519 <clave> --classe dispositiu
./xen-node panell --casa ./node --bustia ./buzon-compartido --addr 127.0.0.1:8790
```

[Versión en GitHub](https://github.com/qtorb/9xadn-web/releases/tag/xen-node-v0.04.4)

Preguntas frecuentes

## Qué hace 9xADN, y qué no hace

¿Buscas preguntas de producto, como qué es un organismo digital o qué es MCP? Consulta las [preguntas frecuentes completas del producto en la portada de 9xADN](https://9xadn.com/es/#faq).

### ¿Por qué Windows o macOS me avisan cuando lo abro?

Porque la v0.04.4 es una versión de pruebas sin firma de código. Puedes continuar con «Más información» y «Ejecutar de todas formas» en Windows, o con clic derecho → «Abrir» → «Abrir» en macOS.

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.

### ¿Cómo lo desinstalo?

Cierra 9xADN, desconecta los asistentes desde el panel (o restaura la copia de seguridad de configuración .9xadn.bak) y elimina la app o el programa y la carpeta de datos locales.
