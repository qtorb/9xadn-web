Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.0 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.0/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.0/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.0/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.0/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `99d5eb75c7b812acef2ea030b8b6afa7d62fecec7315affc6ffbdc7837c994d4`
- `9xADN-macos-apple-silicon.zip`: `6b5280f4530e871e72e8ba820ba1d90c27993f40ae7ef770ed2cbf9deb149ab4`
- `9xADN-macos-intel.zip`: `6b179419798d9839a72c933d4e10eb78b30f458b7fc014daa57d82f2d8308c15`
- `9xADN-linux-amd64.deb`: `6bc0f4a5163214decb1ef11911f8ad6eb1149f493be391f744d9628764b389c2`
- `9xADN-linux-amd64.tar.gz`: `fdf59d94e18d61fc3348768b752eddbe14c79c902fccb31eb0c21a21013674cc`
- `xen-node-darwin-arm64`: `de1fa8d283488922267a443c62b089d0269262928546da8ca9d1535c853f0f21`
- `xen-node-darwin-amd64`: `f4c53b23b6996eea34bfc8b274f4cfe9afaa3ff399ad22a49dcba6bfc67ba9e2`
- `xen-node-linux-amd64`: `bbf65dbf76f3114de89b31839163a0ec32d97b8011e8e9e6bad07b35c86703f3`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.0/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
