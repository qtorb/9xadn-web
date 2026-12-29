Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.5 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.5/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.5/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.5/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.5/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `3bd002dba452b10def39fbb11c7327cdc975d5beb1670bf3db3a2f1c1beb8e27`
- `9xADN-macos-apple-silicon.zip`: `3f098565d51a71fa6c45732d2cb2b7385d51a08ddc0b9b3c442c0fdb550cca76`
- `9xADN-macos-intel.zip`: `293e6846869eeb5734499107710997ff559300077b0b5bf5bbb8cb78d1b70ab5`
- `9xADN-linux-amd64.deb`: `e7d180f5fd7b86c090488fc5a957d6657d8e4d6d30e0ef21f5441add4651d2c2`
- `9xADN-linux-amd64.tar.gz`: `9a34ea2b90c4de5654f1957f71c55a08d8d6db830bbfc6de019b20564074c29e`
- `xen-node-darwin-arm64`: `6c702b72d31abbcc039180370b7ba033eade0b58e1b60bbec2a59a923e17168e`
- `xen-node-darwin-amd64`: `eaad0ed793bca8cb05c0c1b65fd66140619438b176c9649482c97e6911adff77`
- `xen-node-linux-amd64`: `b56363c99490b9fa56bc964621e9af51413bd0e0810df6f0d1087414ffe1e15f`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.5/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 10 eventos cerrados de uso anónimos a Umami Cloud (primer inicio, actividad diaria, organismo creado, conexión del asistente iniciada, conectada o fallida, primera aprobación, exploración ejecutada, replicación hecha y un código de error cerrado), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic arriba del todo en Ajustes, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan por una carpeta que ya sincronizas. Cada ordenador emparejado cifra de extremo a extremo lo que comparte para tus otros ordenadores emparejados y lo firma (Ed25519). Solo se aceptan datos firmados por los ordenadores emparejados. El servicio de sincronización solo ve archivos cifrados. Solo datos, nunca ejecutables. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
