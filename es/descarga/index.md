Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.05.1 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.1/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.1/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.1/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.1/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `78fbff313933fcb1843532b44126e382463aa4db437a7a66abadffa3b093f8c0`
- `9xADN-macos-apple-silicon.zip`: `e7f10f5d96b38cfc9a441aec47b045c0d09a3fa58efaa86f03774d6dc28f5f34`
- `9xADN-macos-intel.zip`: `e08abce15ba07768bbfcf8c2dddb851a9106ad88d871e6b9788333506c4d957b`
- `9xADN-linux-amd64.deb`: `a6e626be87876468b9cac65d85c902ed13f339239fccf64a253b11914b32c71e`
- `9xADN-linux-amd64.tar.gz`: `017ec03ae39974a9e8ff700c7c3db1655f53e9a831d2c649fb1038fd388920b7`
- `xen-node-darwin-arm64`: `438e8601ec4b7d8f5b45493cb1769cca186ccaca9c747a7c9156ec85ce03793d`
- `xen-node-darwin-amd64`: `c9edd78cef6a7413dacbe84216ea95fda0d6be5042c8af17b25f5517a1c072c3`
- `xen-node-linux-amd64`: `363b7dc17af3567a6bcba4873f57e944cfd2bcbf3654efaf7ab5f1b751c7b1a0`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.1/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
