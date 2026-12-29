Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.1 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.1/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.1/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.1/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.1/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `db1ad44813c913962bbb1057e1b6801b722684c9b83d28ab7eb5ddfc3a6cc889`
- `9xADN-macos-apple-silicon.zip`: `fda3e2053559d7708785fcee7527e85a479a1817d7a4588911221c362c08d9c9`
- `9xADN-macos-intel.zip`: `10aa33fd87c2aa9812753a46203277052090efef3bf3467c10424dc28d5b94f3`
- `9xADN-linux-amd64.deb`: `fdabffd38d1a34998b0c3f8b026a8160e7fc3e5f483c8303b546ac17465ab275`
- `9xADN-linux-amd64.tar.gz`: `fcba0c71b092767ab887c66016246a90cd77d42c0b0800b46404adfb40dca0a0`
- `xen-node-darwin-arm64`: `925ce8c2a5c0e5f319c1f6462c057e00f0aff132852643fc56da2ebc8ee23637`
- `xen-node-darwin-amd64`: `e14b3961529582e4342154c0401e4b3c7ccded990328587731984450b91a5795`
- `xen-node-linux-amd64`: `6b6d8dc1325ed88df57d19e84b7ceb972edef8ee722fb21eaf8a76a0242f0dd4`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.1/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
