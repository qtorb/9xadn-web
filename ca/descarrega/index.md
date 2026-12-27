Canonical: https://9xadn.com/ca/descarrega/
Updated: 2026-12-27

# Descarrega 9xADN

App d'escriptori per a Windows, macOS i Linux. Funciona amb Claude Desktop i Grok Build. No és un connector web de ChatGPT.

Versió de proves gratuïta v0.04.5 · Sense compte de 9xADN · Les regles es queden en aquest ordinador.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/9xADN-linux-amd64.deb

## Què passa després

1. Obre 9xADN. El panell s'obre al navegador d'aquest ordinador.
2. Tria SEO, Google Ads, visibilitat de marca o un espai en blanc, i connecta Claude Desktop o Grok Build.
3. Envia la primera petició a l'assistent. Torna a 9xADN per aprovar una nota o un CSV.

Veus un quadre blau «Windows ha protegit el PC»?

És normal en versions independents sense signar: fes clic a Més informació → Executa igualment.

## Per a equips d'IT i seguretat

SHA-256 comprova que el fitxer és l'original publicat. No substitueix una signatura de codi.

gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn-web

### Les meves dades surten del meu ordinador?

Els teus organismes, la seva memòria i les seves regles es queden al teu ordinador, i 9xADN no té cap núvol obligatori. Des de la v0.04.1, l’app d’escriptori envia per defecte 5 esdeveniments d’ús anònims a Umami Cloud (inici de l’app, organisme creat, assistent connectat, sincronització aparellada, plantilla exportada), mai noms d’organismes, rutes de fitxers, regles ni contingut de la memòria. Els pots desactivar amb un clic al peu del panell, o amb DO_NOT_TRACK=1. Si sincronitzes entre els teus dispositius, les dades viatgen xifrades d’extrem a extrem per una carpeta que ja sincronitzis. El que envies a un assistent remot, com Claude o ChatGPT, continua anant a aquell proveïdor com sempre.
