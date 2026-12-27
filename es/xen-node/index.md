Canonical: https://9xadn.com/es/xen-node/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.04.6 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.6/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.6/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.6/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.6/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `1a06da70f0317fd7f2cf8fb59e24c3cec838320fd7b97ad1db31bda27f2004ff`
- `9xADN-macos-apple-silicon.zip`: `2b312aecece2c8530e59e9651aa825feb71e9d14aed65000a55ffe02384c0dd4`
- `9xADN-macos-intel.zip`: `06642c61cc50b583106298c796961d59d21c5b287ac2a27485c33d7941402449`
- `9xADN-linux-amd64.deb`: `bcdafceb0a959e390c2aea44369393cb6f7a1ca4884b660dc93056ff49e20828`
- `9xADN-linux-amd64.tar.gz`: `b395057d254e8d1ee5d6276e90fb6759c33a3594c464a61ce1cbbcb98711abfa`
- `xen-node-darwin-arm64`: `ff13b88e8112d109753c073eca5dbce86cd59aca7142b0e3f41b317abc3daecd`
- `xen-node-darwin-amd64`: `708373248138cf03512c49b950f0f4912dc73b8e87a2d4bca4aca9513c39065d`
- `xen-node-linux-amd64`: `42aa263c1a254d8ee6668ab1d37a0f7c8e445e01c5693be0321af94f153cef4f`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.6/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
