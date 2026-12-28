Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.05.0 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.0/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.0/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.0/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.0/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `1bac7672840b89a38521667e58be978054f275d122c5f6d8d830ea7b0f16bf64`
- `9xADN-macos-apple-silicon.zip`: `aaac7e8a4ed3e84dd6d3a2f2589a984741109bdf3da62c3975855c5f0998a9a6`
- `9xADN-macos-intel.zip`: `1c34b51f17bacc74c5c0cba123a780cb69b1b03d468a3f294c6a267fe09e631f`
- `9xADN-linux-amd64.deb`: `1597fe128eb2f9298d9d3dd2b3b439f8c17fbe71dd01fe0eed66d9d4b9e80d06`
- `9xADN-linux-amd64.tar.gz`: `039356e23f1ded77a39f564067b15516a3324b36036c916119346be35ef30d31`
- `xen-node-darwin-arm64`: `9138fa8f8a8712fec09dd114c4881397a44a18ec3cb2bb36d3e2746b0645ae4e`
- `xen-node-darwin-amd64`: `dba34bc1c5fc517e8f26b59afc3eb288c3f772161aade06c82778bbc4ab2eb3b`
- `xen-node-linux-amd64`: `b8312abeb7bd1024ca324d4d3b73bb33e9cff7361e05727bd2cbe53174b4d5c6`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.0/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
