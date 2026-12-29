Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.3 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `24768e9c0cc76d1dca8f74ae8c435a1567049fbeb6cfaa2c776736e45291959f`
- `9xADN-macos-apple-silicon.zip`: `2016fddae95d77532a0722fb10a4fcb84e1206e2b8eacc43631e1a81bbffa495`
- `9xADN-macos-intel.zip`: `0b805771dfe4181d8bf09e871562afa019240916a5da9eb96c9c7364b0f740c1`
- `9xADN-linux-amd64.deb`: `652ce9f48c0d8927fd6f478be21df0fbfbd5086b3497514c193bf99cd5673d81`
- `9xADN-linux-amd64.tar.gz`: `30f41d69e88bac802d037ad20c2acba3fd369618fa837b48054e26bf2a67f38a`
- `xen-node-darwin-arm64`: `7418657f0c4076b3744bac475d0f199a1ce79e21f667d7ac9cf6243705ae420f`
- `xen-node-darwin-amd64`: `79aa6801bd0809e22c38e22234700cfe95916cec6a29add3963ed407b1a56b69`
- `xen-node-linux-amd64`: `1739dccc942fe4174c02d173a94955b8d4abf23e46d1b5484ff352a17702ccba`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 10 eventos cerrados de uso anónimos a Umami Cloud (primer inicio, actividad diaria, organismo creado, conexión del asistente iniciada, conectada o fallida, primera aprobación, exploración ejecutada, replicación hecha y un código de error cerrado), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic arriba del todo en Ajustes, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan por una carpeta que ya sincronizas. Cada uno de tus ordenadores autorizados firma lo que comparte (Ed25519), y solo se aceptan datos firmados por los ordenadores que has emparejado. No está cifrado: cualquier persona que pueda leer la carpeta sincronizada puede leer las reglas y las notas, así que usa una carpeta que solo controles tú. Solo datos, nunca ejecutables. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
