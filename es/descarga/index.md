Canonical: https://9xadn.com/es/descarga/
Updated: 2026-12-27

# Descarga 9xADN

App de escritorio para Windows, macOS y Linux. Funciona con Claude Desktop y Grok Build. No es un plugin web de ChatGPT.

Versión de pruebas gratuita v0.06.8 · Sin cuenta de 9xADN · Las reglas se quedan en este ordenador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.8/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.8/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.8/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.8/9xADN-linux-amd64.deb

## Qué pasa después

1. Abre 9xADN. El panel se abre en el navegador de este ordenador.
2. Elige SEO, Google Ads, visibilidad de marca o un espacio en blanco, y conecta Claude Desktop o Grok Build.
3. Envía la primera petición al asistente. Vuelve a 9xADN para aprobar una nota o un CSV.

¿Ves un cuadro azul «Windows protegió su PC»?

Es normal en versiones independientes sin firmar: haz clic en Más información → Ejecutar de todas formas.

## Para equipos de IT y seguridad

SHA-256 comprueba que el archivo es el original publicado. No sustituye una firma de código.

- `xen-node-windows-amd64.exe`: `4f99253e4d45e30ee87c29614d323da6f1a22e63f7d41ade89ac95a49e11a4b8`
- `9xADN-macos-apple-silicon.zip`: `64074e5861c008a269601a9de1b9b64e709982359692e2022a128f7d21a870b9`
- `9xADN-macos-intel.zip`: `4a40e55c7c30cd62cbeffc425039ab9114339f7b235b7c7dca755926cdb7a9c8`
- `9xADN-linux-amd64.deb`: `5141a22db576192b12ac61f263c38ba49db745e047f48637cc7b7678b01e4534`
- `9xADN-linux-amd64.tar.gz`: `c0623c6cbc031d79c9ed063a03693bda89d9d6534e41276e44746f883ef7bd7b`
- `xen-node-darwin-arm64`: `654af9acca7b941f93f4976a1e5b0aac416143c8884cb9b68636919a74e61920`
- `xen-node-darwin-amd64`: `3225f3a848827236d93d0227469e0a374d24a23dd822c81383a620ee114339a0`
- `xen-node-linux-amd64`: `423f25ebd68b3694a71c5d5e67182a4b8d388057c5110c8613343cf4d9fd4bc8`
- SHA256SUMS.txt: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.8/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### ¿Mis datos salen de mi ordenador?

Tus organismos, su memoria y sus reglas se quedan en tu ordenador, y 9xADN no tiene ninguna nube obligatoria. Desde la v0.04.1, la app de escritorio envía por defecto 10 eventos cerrados de uso anónimos a Umami Cloud (primer inicio, actividad diaria, organismo creado, conexión del asistente iniciada, conectada o fallida, primera aprobación, exploración ejecutada, replicación hecha y un código de error cerrado), nunca nombres de organismos, rutas de archivos, reglas ni contenido de la memoria. Puedes desactivarlos con un clic arriba del todo en Ajustes, o con DO_NOT_TRACK=1. Si sincronizas entre tus dispositivos, los datos viajan por una carpeta que ya sincronizas. Cada ordenador emparejado cifra de extremo a extremo lo que comparte para tus otros ordenadores emparejados y lo firma (Ed25519). Solo se aceptan datos firmados por los ordenadores emparejados. El servicio de sincronización solo ve archivos cifrados. Solo datos, nunca ejecutables. Lo que envías a un asistente remoto, como Claude o ChatGPT, sigue yendo a ese proveedor como siempre.
