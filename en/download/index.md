Canonical: https://9xadn.com/en/download/
Updated: 2026-12-27

# Download 9xADN

Desktop app for Windows, macOS and Linux. Works with Claude Desktop and Grok Build. Not a ChatGPT web plugin.

Free test release v0.06.9 · No 9xADN account · Rules stay on this computer.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.9/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.9/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.9/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.9/9xADN-linux-amd64.deb

## What happens next

1. Open 9xADN. The panel opens in your browser on this computer.
2. Choose SEO, Google Ads, brand visibility or a blank workspace, then connect Claude Desktop or Grok Build.
3. Send your first request in the assistant. Come back to 9xADN to approve a note or CSV.

Seeing a blue “Windows protected your PC” box?

Normal for independent unsigned releases: click More info → Run anyway.

## For IT & Security teams

SHA-256 checks that the file is the published original. It does not replace a code signature.

- `xen-node-windows-amd64.exe`: `e41d9267d5ee1587d95a27c73528fd037c1b65e95459f86ea51f7d84e8c788b3`
- `9xADN-macos-apple-silicon.zip`: `abecedf4a5ad3552b664562a75a3b18a8712ab5442fc5d3f1eaa78076635da34`
- `9xADN-macos-intel.zip`: `6bb2b31f2deb9960eab64dab74e8109fa65620b9589327067b97297fc2ba7db9`
- `9xADN-linux-amd64.deb`: `3ca1497ee0370783b8e86e00bc30474855da512e57d8491c0e2f1236a3fa14a8`
- `9xADN-linux-amd64.tar.gz`: `049619ca73dd988bd62ea495fbac65a1c1ce6fa63172d90b3dd1fcd453c96275`
- `xen-node-darwin-arm64`: `9b3b1ae7f66411176e44059c4cb940a6732ea27ca39943b6598d34112a3d0915`
- `xen-node-darwin-amd64`: `fe71b6928eb9f98e776ecc4918deb229bc55bd39e72a48659dc38d193c58e980`
- `xen-node-linux-amd64`: `5312dc4db162662fe33ff156f64661f012a741fccc67c5c538d364a77763d513`
- Checksums: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.9/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### Does my data leave my computer?

Your organisms, their memory and their rules stay on your computer, and 9xADN has no mandatory cloud. Since v0.04.1, the desktop app sends 10 closed anonymous usage events to Umami Cloud by default (first run, daily activity, organism created, assistant connection started, connected or failed, first approval, exploration run, replication done, and a closed error code), never organism names, file paths, rules or memory content. You can turn them off with one click at the top of Settings, or with DO_NOT_TRACK=1. If you sync between your devices, the data travels through a folder you already sync. Each paired computer encrypts what it shares end-to-end for your other paired computers and signs it (Ed25519). Only signed data from paired computers is accepted. The sync service only sees encrypted files. Data only, never executables. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.
