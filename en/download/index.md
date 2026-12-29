Canonical: https://9xadn.com/en/download/
Updated: 2026-12-27

# Download 9xADN

Desktop app for Windows, macOS and Linux. Works with Claude Desktop and Grok Build. Not a ChatGPT web plugin.

Free test release v0.06.2 · No 9xADN account · Rules stay on this computer.

- Windows: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/xen-node-windows-amd64.exe
- macOS Apple Silicon: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/9xADN-macos-apple-silicon.zip
- macOS Intel: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/9xADN-macos-intel.zip
- Linux: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/9xADN-linux-amd64.deb

## What happens next

1. Open 9xADN. The panel opens in your browser on this computer.
2. Choose SEO, Google Ads, brand visibility or a blank workspace, then connect Claude Desktop or Grok Build.
3. Send your first request in the assistant. Come back to 9xADN to approve a note or CSV.

Seeing a blue “Windows protected your PC” box?

Normal for independent unsigned releases: click More info → Run anyway.

## For IT & Security teams

SHA-256 checks that the file is the published original. It does not replace a code signature.

- `xen-node-windows-amd64.exe`: `0dfc8a13852cf6a342e809e5760ada7ff36979d6cf3fd827931aaaa8d48d16d6`
- `9xADN-macos-apple-silicon.zip`: `24f003e3b768e8300c618be224609b429fab0af6b0d10bc04a2c2f29cf043748`
- `9xADN-macos-intel.zip`: `6e3a0784904cbc6707a94616c8c7fa35c55b69b0e3bc4c91579af89d51958622`
- `9xADN-linux-amd64.deb`: `1769730a82c69cf36d66ec02d836610a50341d288718330677badb6e364e76a8`
- `9xADN-linux-amd64.tar.gz`: `913cc5758cd96b34c48ecd583ed8d9d045d316ea15ce84ae19ae64b572fd8bf9`
- `xen-node-darwin-arm64`: `6b9c839f854ff80f6436bc0a4e71751ec76d2df58f21f596513e5681648abf66`
- `xen-node-darwin-amd64`: `40efacedc27fdfae718320ef09f8786aa20d6c2764275a7ee7a58b9ed092bf8c`
- `xen-node-linux-amd64`: `0f2fbee2a6e618b6c22039a2b4077d2e2371a3050192d52ca0a21fc3a654182d`
- Checksums: https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.06.2/SHA256SUMS.txt


gh attestation verify xen-node-windows-amd64.exe --repo qtorb/9xadn

### Does my data leave my computer?

Your organisms, their memory and their rules stay on your computer, and 9xADN has no mandatory cloud. Since v0.04.1, the desktop app sends 10 closed anonymous usage events to Umami Cloud by default (first run, daily activity, organism created, assistant connection started, connected or failed, first approval, exploration run, replication done, and a closed error code), never organism names, file paths, rules or memory content. You can turn them off with one click at the top of Settings, or with DO_NOT_TRACK=1. If you sync between your devices, the data travels through a folder you already sync. Each of your authorized computers signs what it shares (Ed25519), and only signed data from computers you paired is accepted. It is not encrypted: anyone who can read the synced folder can read the rules and notes, so use a folder only you control. Data only, never executables. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.
