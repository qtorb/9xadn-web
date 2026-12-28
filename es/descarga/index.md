Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.04.9 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.9/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.9/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.9/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.9/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `01f9678f018deb1276fb0f0f6da6c9d36933814f13ce27948b6c499201955b56`
- `9xADN-macos-apple-silicon.zip`: `62ebbe626d1248cefb99fcabcf2d044aa344662146d467acc3211278a08ec49c`
- `9xADN-macos-intel.zip`: `e9141a33d3b0fe81b96186b2165126f003320abcd55bffdafd2d6b3d626441f9`
- `9xADN-linux-amd64.deb`: `8adfd29a9b0d33d8264334db2a84cf5370fcb50ab0917b8aa8d7423ac8095484`
- `9xADN-linux-amd64.tar.gz`: `12163910b5be8adb896b8b6b9a558dd7cf228ef738aa71cd32fe06ac81b8c0b7`
- `xen-node-darwin-arm64`: `122115e83f06adcc84d079db23725527b707b9f1637f36965215e6f6599d2b6f`
- `xen-node-darwin-amd64`: `dada8e24da7ff452bd5779719c74f2638a4a95fe769173f6bb6759f6b6724960`
- `xen-node-linux-amd64`: `9d7b0e73b40aaf97726f92f29ff6c0531efdd5dc4d4a9ec3013cc020d6f2013f`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.9/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
