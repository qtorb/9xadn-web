Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.4 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.4/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.4/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.4/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.4/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `5a7f031d97f9273df702ccff56528e507dab1ff81431511ad26913c4c30aefbe`
- `9xADN-macos-apple-silicon.zip`: `5874eb00df62fa3a913840bac025fb7d466af970a2ee445e2e373189c4b1a6b0`
- `9xADN-macos-intel.zip`: `e198da9c4f32420d0e5df86a5d94f7455d41c413783ea4d2322c487dd2f959d5`
- `9xADN-linux-amd64.deb`: `cc195d1b5539db64d17cf0fe5d49047171e9115749104121c24e35ab1e1f1c50`
- `9xADN-linux-amd64.tar.gz`: `dd6bf1b4c7f40227a7753388f4f01d329e6449253d002253133f06105c5aa3e6`
- `xen-node-darwin-arm64`: `fefee1d8f0a9a06771e177a7eab5573cd57529987e75cb5bfc3d1f47a61b8a47`
- `xen-node-darwin-amd64`: `d868b0377c9ab94e1d1b59f3d7c50224e448630c9056f1c2775a1bd808d5ddc1`
- `xen-node-linux-amd64`: `db388c4b746273c92370a937c44604e3db74af46a5a31b3d17493fdb39a1d440`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.4/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 10 eventos cerrados de uso anónimos a Umami Cloud (primer inicio, actividad diaria, organismo creado, conexión del asistente iniciada, conectada o fallida, primera aprobación, exploración ejecutada, replicación hecha y un código de error cerrado), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic arriba del todo en Ajustes, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan por una carpeta que ya sincronizas. Cada ordenador emparejado cifra de extremo a extremo lo que comparte para tus otros ordenadores emparejados y lo firma (Ed25519). Solo se aceptan datos firmados por los ordenadores emparejados. El servicio de sincronización solo ve archivos cifrados. Solo datos, nunca ejecutables. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
