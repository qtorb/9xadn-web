Canonical: https://9xadn.com/es/xen-node/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.04.7 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.7/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.7/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.7/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.7/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `1b9578933c87c4ed81ef2307550576662029aaec57145162fc38e7ca18d783dd`
- `9xADN-macos-apple-silicon.zip`: `211aabd06686814d25495fa3b433738010373c69d3eee02464c1840d22843f8a`
- `9xADN-macos-intel.zip`: `380d65e28704cfc0d56a2554d006c8537830ba9f855527fa2ee22b5cddb86523`
- `9xADN-linux-amd64.deb`: `55cba9900d4190b083d04fed715cbd742f467f1a886273c72013a1af147c7479`
- `9xADN-linux-amd64.tar.gz`: `f4522dbc66406498db9ba0b888aa9cc6417150f2bad94789e5a014cbe1d86e58`
- `xen-node-darwin-arm64`: `e4a07c2f944c398f0fab0e5d8041ca526ac4fd01861c910c891f5260fbfaf037`
- `xen-node-darwin-amd64`: `d12dcb65fd9a6b9c8cbea373d43268bb782658a0e2250f3ca697c34da10aabfe`
- `xen-node-linux-amd64`: `2042fd3dbcd2637cc7eae35a069a47f3f6cf9f57d02013097be49d8c45b8348c`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.7/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
