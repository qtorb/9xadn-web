Canonical: https://9xadn.com/en/download/
Updated: 2026-12-27

# Download 9xADN

Desktop app for Windows, macOS and Linux. Works with Claude Desktop and Grok Build. Not a ChatGPT web plugin.

Free test release v0.04.5 · No 9xADN account · Rules stay on this computer.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.5/9xADN-linux-amd64.deb

## What happens next

1. Open 9xADN. The panel opens in your browser on this computer.
2. Choose SEO, Google Ads, brand visibility or a blank workspace, then connect Claude Desktop or Grok Build.
3. Send your first request in the assistant. Come back to 9xADN to approve a note or CSV.

Seeing a blue “Windows protected your PC” box?

Normal for independent unsigned releases: click More info → Run anyway.

## For IT & Security teams

SHA-256 checks that the file is the published original. It does not replace a code signature.

gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn-web

### Does my data leave my computer?

Your organisms, their memory and their rules stay on your computer, and 9xADN has no mandatory cloud. Since v0.04.1, the desktop app sends 5 anonymous usage events to Umami Cloud by default (app start, organism created, assistant connected, sync paired, template exported), never organism names, file paths, rules or memory content. You can turn them off with one click in the panel footer, or with DO_NOT_TRACK=1. If you sync between your devices, the data travels end-to-end encrypted through a folder you already sync. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.
