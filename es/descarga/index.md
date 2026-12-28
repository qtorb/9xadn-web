Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.04.8 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.8/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.8/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.8/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.8/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `b240a25b92f3ef04b80730f8dfe35731cb823e664b736564b5a94383d92969b1`
- `9xADN-macos-apple-silicon.zip`: `ae8c354687da3cc95eddd01aabdf6166003324aae13555b38f44572e84d8d1f5`
- `9xADN-macos-intel.zip`: `333968517d83ce1702e41490b951fb31b663168926e18a389dce13358845e0fe`
- `9xADN-linux-amd64.deb`: `99d60b7f4ec8ab2e8af1b0ba22ae38eb8abe41c618d8971bde9af94861a3b340`
- `9xADN-linux-amd64.tar.gz`: `411a5f373e57491e5ceb007799b792a15eb457722c949e6812213abe3b51f5e9`
- `xen-node-darwin-arm64`: `56c2160db5b1945be1d376a663c3c90c3d3435a998a7cb25ca2380957734f8aa`
- `xen-node-darwin-amd64`: `cd171815a4843b12442d67f7793f2c65b402f89ba0bff647a0e6bfe560cf13bf`
- `xen-node-linux-amd64`: `d21b7113c433d5ec7b37a477aa40edfda9a9dca5a9af179aa380dde83d696d79`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.8/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
