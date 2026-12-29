Canonical: https://9xadn.com/en/download/
Updated: 2026-12-27

# Download 9xADN

Desktop app for Windows, macOS and Linux. Works with Claude Desktop and Grok Build. Not a ChatGPT web plugin.

Free test release v0.06.3 · No 9xADN account · Rules stay on this computer.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/9xADN-linux-amd64.deb

## What happens next

1. Open 9xADN. The panel opens in your browser on this computer.
2. Choose SEO, Google Ads, brand visibility or a blank workspace, then connect Claude Desktop or Grok Build.
3. Send your first request in the assistant. Come back to 9xADN to approve a note or CSV.

Seeing a blue “Windows protected your PC” box?

Normal for independent unsigned releases: click More info → Run anyway.

## For IT & Security teams

SHA-256 checks that the file is the published original. It does not replace a code signature.

- `xen-node-windows-amd64.exe`: `24768e9c0cc76d1dca8f74ae8c435a1567049fbeb6cfaa2c776736e45291959f`
- `9xADN-macos-apple-silicon.zip`: `2016fddae95d77532a0722fb10a4fcb84e1206e2b8eacc43631e1a81bbffa495`
- `9xADN-macos-intel.zip`: `0b805771dfe4181d8bf09e871562afa019240916a5da9eb96c9c7364b0f740c1`
- `9xADN-linux-amd64.deb`: `652ce9f48c0d8927fd6f478be21df0fbfbd5086b3497514c193bf99cd5673d81`
- `9xADN-linux-amd64.tar.gz`: `30f41d69e88bac802d037ad20c2acba3fd369618fa837b48054e26bf2a67f38a`
- `xen-node-darwin-arm64`: `7418657f0c4076b3744bac475d0f199a1ce79e21f667d7ac9cf6243705ae420f`
- `xen-node-darwin-amd64`: `79aa6801bd0809e22c38e22234700cfe95916cec6a29add3963ed407b1a56b69`
- `xen-node-linux-amd64`: `1739dccc942fe4174c02d173a94955b8d4abf23e46d1b5484ff352a17702ccba`
- Checksums: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.3/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### Does my data leave my computer?

Your organisms, their memory and their rules stay on your computer, and 9xADN has no mandatory cloud. Since v0.04.1, the desktop app sends 10 closed anonymous usage events to Umami Cloud by default (first run, daily activity, organism created, assistant connection started, connected or failed, first approval, exploration run, replication done, and a closed error code), never organism names, file paths, rules or memory content. You can turn them off with one click at the top of Settings, or with DO_NOT_TRACK=1. If you sync between your devices, the data travels through a folder you already sync. Each of your authorized computers signs what it shares (Ed25519), and only signed data from computers you paired is accepted. It is not encrypted: anyone who can read the synced folder can read the rules and notes, so use a folder only you control. Data only, never executables. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.
