Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.6 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.6/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.6/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.6/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.6/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `5bc7e9610429601d0b4e5bf12f51f5b65f5e3a4973885ca080fbdec30ec87490`
- `9xADN-macos-apple-silicon.zip`: `5cf29ae89557f97348362f945a1fa49e7c3ab426bc470ec3ff8d0313f24f59f8`
- `9xADN-macos-intel.zip`: `3691df30df7341aae28dd2e7178184298a2af3707413f0d1f57ae913b8ebb4c8`
- `9xADN-linux-amd64.deb`: `28b752cc77861db406a6def0e5b3d340a585720c44900255b9157dbe53190e41`
- `9xADN-linux-amd64.tar.gz`: `94fb4d5878300dad2084349a7728cc73be6e66e8bf992a42847db2b995d3ba19`
- `xen-node-darwin-arm64`: `a5a404d46e87fb808527ff24c7fb26ef4a10b37f544e4cff1819858fbdfee11c`
- `xen-node-darwin-amd64`: `48aee6e4a73f9f43cb7f0e5203eb423bed2a32c2bbaeda6c4bcecf4990e308b5`
- `xen-node-linux-amd64`: `1f3c95886fa333586a2038c8020da7bc755ecc8d60db8b29131fd0699becc8be`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.6/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 10 eventos cerrados de uso anónimos a Umami Cloud (primer inicio, actividad diaria, organismo creado, conexión del asistente iniciada, conectada o fallida, primera aprobación, exploración ejecutada, replicación hecha y un código de error cerrado), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic arriba del todo en Ajustes, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan por una carpeta que ya sincronizas. Cada ordenador emparejado cifra de extremo a extremo lo que comparte para tus otros ordenadores emparejados y lo firma (Ed25519). Solo se aceptan datos firmados por los ordenadores emparejados. El servicio de sincronización solo ve archivos cifrados. Solo datos, nunca ejecutables. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
