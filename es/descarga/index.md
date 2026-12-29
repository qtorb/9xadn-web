Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.2 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `0dfc8a13852cf6a342e809e5760ada7ff36979d6cf3fd827931aaaa8d48d16d6`
- `9xADN-macos-apple-silicon.zip`: `24f003e3b768e8300c618be224609b429fab0af6b0d10bc04a2c2f29cf043748`
- `9xADN-macos-intel.zip`: `6e3a0784904cbc6707a94616c8c7fa35c55b69b0e3bc4c91579af89d51958622`
- `9xADN-linux-amd64.deb`: `1769730a82c69cf36d66ec02d836610a50341d288718330677badb6e364e76a8`
- `9xADN-linux-amd64.tar.gz`: `913cc5758cd96b34c48ecd583ed8d9d045d316ea15ce84ae19ae64b572fd8bf9`
- `xen-node-darwin-arm64`: `6b9c839f854ff80f6436bc0a4e71751ec76d2df58f21f596513e5681648abf66`
- `xen-node-darwin-amd64`: `40efacedc27fdfae718320ef09f8786aa20d6c2764275a7ee7a58b9ed092bf8c`
- `xen-node-linux-amd64`: `0f2fbee2a6e618b6c22039a2b4077d2e2371a3050192d52ca0a21fc3a654182d`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 10 eventos cerrados de uso anónimos a Umami Cloud (primer inicio, actividad diaria, organismo creado, conexión del asistente iniciada, conectada o fallida, primera aprobación, exploración ejecutada, replicación hecha y un código de error cerrado), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic arriba del todo en Ajustes, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan por una carpeta que ya sincronizas. Cada uno de tus ordenadores autorizados firma lo que comparte (Ed25519), y solo se aceptan datos firmados por los ordenadores que has emparejado. No está cifrado: cualquier persona que pueda leer la carpeta sincronizada puede leer las reglas y las notas, así que usa una carpeta que solo controles tú. Solo datos, nunca ejecutables. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
