Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.05.2 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.2/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.2/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.2/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.2/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `005f1f610e53dbee10fafe936cea5ac3fdeab94949039ae93392950a52c5feab`
- `9xADN-macos-apple-silicon.zip`: `f0b2ae4a3b1e0305a754c2d93b6e3f3117597675be8869ff6084f1104b221394`
- `9xADN-macos-intel.zip`: `4fba2099acdcb08afa517d80589a5576bf1b1c270e1a18340720d3000a891239`
- `9xADN-linux-amd64.deb`: `08b9616ace8782a7ffcfda8632090b485c9a3eef5cfd446ba68d4d8f1d0311e4`
- `9xADN-linux-amd64.tar.gz`: `af0677caa8f6c8fd5a10da0342eb529d2a322e213a39d9f5f3c246e10be7d0c0`
- `xen-node-darwin-arm64`: `a2afdc99da3a3a59ad1b4deca033b09d636c85a763a7d59c0800db004eef8464`
- `xen-node-darwin-amd64`: `6901e41ade03022cc1167d273a9929e72745733abc649ddbba05951a2a532679`
- `xen-node-linux-amd64`: `45bf07497249cb4213d171b3fa214c48c05cdca8245d65d3dc7551c62970429c`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.05.2/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 5 eventos de uso anónimos a Umami Cloud (inicio de la app, organismo creado, asistente conectado, sincronización emparejada, plantilla exportada), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic en el pie del panel, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan cifrados de extremo a extremo por una carpeta que ya sincronizas. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
