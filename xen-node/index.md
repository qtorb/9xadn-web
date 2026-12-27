Canonical: https://9xadn.com/xen-node/
Updated: 2026-12-26

# Download the creator and manager of your digital organisms.

Create, replicate, and govern your own digital organisms.

Download 9xADN v0.04.4 for your computer. It opens with a double click and shows its panel in your browser, where you create, switch, pause, hibernate and export `.9x` digital organisms and approve or reject what your assistants propose through 9xADN.

Creator and manager of your personal digital organisms (.9x), on your own devices. Only on your own authorized devices: it replicates encrypted .9x data, never executables. No account required.

> Current release: v0.04.4 · Code & CI verified: 27 Dec 2026 · Real Windows/macOS hardware check: scheduled 27 Dec 2026

[Download 9xADN v0.04.4](https://9xadn.com/xen-node/#descarrega)

Download

## Downloads

- Windows (amd64): [xen-node-windows-amd64.exe](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-windows-amd64.exe)
- macOS Apple Silicon · 9xADN.app (.zip): [9xADN-macos-apple-silicon.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-apple-silicon.zip)
- macOS Intel · 9xADN.app (.zip): [9xADN-macos-intel.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-intel.zip)
- Linux · Ubuntu, Debian, Mint (.deb): [9xADN-linux-amd64.deb](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.deb)
- Linux · other distributions (.tar.gz): [9xADN-linux-amd64.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.tar.gz)

Before you download

Unsigned test release v0.04.4: Windows SmartScreen or macOS Gatekeeper may show a warning, and real Windows/macOS validation is still in progress. What you’ll see and how to open it →

**What happens next**

1. The local panel opens in your browser at `127.0.0.1`.
2. Connect Claude Desktop or Grok Build from the panel (it backs up the assistant’s configuration first).
3. Restart the assistant and check that it can read 1 sample note.

When the download finishes, open this file (`xen-node-windows-amd64.exe`). 9xADN will open the local panel in your browser (`127.0.0.1`) — it runs on your computer.

## Download 9xADN

### This program is for your computer.

Open this link on your PC or Mac and download it there:

`9xadn.com/xen-node`

 For your computer

### Windows
 [Download for Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-windows-amd64.exe) `xen-node-windows-amd64.exe` · v0.04.4 · a single file, no installer

Using Fedora, Arch, openSUSE or another distribution? [Download 9xADN-linux-amd64.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.tar.gz)

### Other systems
Have a Mac? If it’s from 2020 or later, it’s usually Apple Silicon. If you’re not sure, check the Apple menu → About This Mac: if it says “Chip”, it’s Apple Silicon; if it says “Processor”, it’s Intel.


- Digital organisms with their own memory. What you save with one AI, another can read, with no copy and paste. Each entry records which assistant wrote it.
- You approve what they propose through 9xADN. Actions that Claude Desktop, Grok Build or other assistants propose to you through 9xADN wait for your approval in the panel. Assistants connect through MCP, the open protocol that lets desktop AI apps connect to local tools.
- Local, with no mandatory cloud. The `.9x` memory lives on your computer. Since v0.04.1, the desktop app sends 5 anonymous usage events to Umami Cloud by default; you can turn them off in one click. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.

Want to see how it works before installing anything? [Try the interactive demo →](https://9xadn.com/en/#demo-hub)

At a glance

## How your assistants work together with 9xADN

Example: Claude Desktop saves a rule to the shared memory and Grok Build wants to apply it. 9xADN, on your computer, shows you the proposal and waits for your decision.

Example diagram: Claude Desktop saves a rule to 9xADN’s shared .9x memory, on your computer. Grok Build reads that memory and asks for permission to apply the rule. The proposal appears in the panel, where you decide: Approve, Reject or Pause. Other compatible assistants can connect to the same 9xADN on your computer.

After downloading

## Three steps, no terminal

- Download 9xADN

Download it for your computer with the button above.

- Open it with a double click

Double-click `xen-node-windows-amd64.exe`. 9xADN will open automatically in your browser.

Double-click the `.zip` to unzip 9xADN.app. Then right-click 9xADN.app → “Open” → “Open”, and 9xADN will open in your browser, with no terminal window.

With the `.deb` (Ubuntu, Debian, Mint), double-click it to install and open 9xADN from the applications menu. With the `.tar.gz` (Fedora, Arch…), extract it and double-click `install-desktop.sh` or `xen-node`: they already have execute permission.

Open the downloaded file with a double click. 9xADN will open automatically in your browser.

- Follow the setup assistant

The guided setup walks you through 4 steps: connect your first assistant, restart it, create your first shared note and check that it can be read. The panel is available in Catalan, Spanish and English (pick your language with the CA · ES · EN selector in the top bar). When you’re done, click “Close 9xADN” at the bottom of the panel and confirm; 9xADN shuts down completely, without a terminal.

Permissions

## What do you control with 9xADN?

What connected assistants can do through 9xADN, and what stays outside its control.

9xADN is not an antivirus and does not block your operating system. Approval is cooperative: it covers only the actions and file writes that assistants propose through 9xADN, which wait in the panel until you approve or reject them. If an assistant writes to disk directly, outside 9xADN, 9xADN does not stop it.

 | Assistant action | What happens
 | Read shared notes | Connected assistants can consult them.
 | Save an editable note | Assistants can create or update it via 9xADN.
 | Modify a protected note | 9xADN rejects the assistant’s change.
 | Submit an action proposal | It waits for your approval.
 | Access files on disk directly | This is outside 9xADN’s control.

If your computer warns you

## If Windows or macOS warns you when you open it

v0.04.4 is a test version and does not have a digital code signature yet. That is why Windows and macOS ask you to confirm before opening a program from a publisher they can’t verify. If you decide to continue, you can do it like this, without typing any command. On Linux there is no warning:

### Windows

Double-click the `.exe`. If a blue screen says “Windows protected your PC”:

- Click “More info”.
- Click “Run anyway”.

### macOS

Double-click the `.zip` to unzip 9xADN.app. If it says it “can’t be opened” because Apple cannot verify the developer:

- Right-click (or Control-click) 9xADN.app.
- Choose “Open”.
- Click “Open” again.

On macOS Sequoia, if Apple still blocks it, go to System Settings → Privacy & Security and click “Open Anyway”. No terminal window opens.

### Linux

- Ubuntu, Debian, Mint (`.deb`): double-click the file to install it and open 9xADN from the applications menu.
- Fedora, Arch, openSUSE… (`.tar.gz`): extract it and double-click `install-desktop.sh` (it adds 9xADN to the applications menu for your user only, without an administrator password) or `xen-node`. They already have execute permission.

### Check that the file is the original (SHA-256)

A SHA-256 checksum verifies the integrity of the file: that it is exactly what was published and hasn’t been altered. It does not verify the identity of the publisher.

- Windows (amd64): [xen-node-windows-amd64.exe](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-windows-amd64.exe) · SHA-256 `1b021bf575c2f4f00a66996fb1c9336c761c4d67550a4ff4e0d080eac6bc90ff`
- macOS Apple Silicon · 9xADN.app (.zip): [9xADN-macos-apple-silicon.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-apple-silicon.zip) · SHA-256 `17bbc4bc6a8ffb7f69a697c9502ed27f1ff4f1b5ccd40ca27a4e83e03497b3a0`
- macOS Intel · 9xADN.app (.zip): [9xADN-macos-intel.zip](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-macos-intel.zip) · SHA-256 `8fb17441887340d8981652d21c64e34fe60876b371a5765015bca0057084b066`
- Linux · Ubuntu, Debian, Mint (.deb): [9xADN-linux-amd64.deb](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.deb) · SHA-256 `5b4e3ca1afee81cce54884ff7c55019f0d4eb47e788284a6c59bd413a73a8df1`
- Linux · other distributions (.tar.gz): [9xADN-linux-amd64.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/9xADN-linux-amd64.tar.gz) · SHA-256 `d0abf379c5bec33d69bc97018ebd040d04e53ec3cf5a6e085525f763b31a49a0`
- macOS Apple Silicon · terminal binary (arm64): [xen-node-darwin-arm64](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-darwin-arm64) · SHA-256 `00547f79b5abddc8266895a9a926abd329ecbac5f1577fa1b0def863fe327238`
- macOS Intel · terminal binary (amd64): [xen-node-darwin-amd64](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-darwin-amd64) · SHA-256 `971f886527168045f74c497a2207b939e93b3d20f30e05707f1b738942c41c86`
- Linux · terminal binary (amd64): [xen-node-linux-amd64](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/xen-node-linux-amd64) · SHA-256 `e6482400076ac15c0402631964229d4d34ac08686951b49b0c160a90bec8a13a`
- Checksums: [SHA256SUMS.txt](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.4/SHA256SUMS.txt)

To verify your download: on Windows, `Get-FileHash .\xen-node-windows-amd64.exe -Algorithm SHA256`; on macOS, `shasum -a 256 9xADN-macos-*.zip`; on Linux, `sha256sum -c SHA256SUMS.txt`. It must match the sum above.

### For advanced users (terminal and multiple devices)

### From the terminal

With no arguments, `xen-node` starts in app mode: it prepares the user’s private folder, opens the local panel on `127.0.0.1` and opens the browser. All CLI commands still require `--casa` and `--bustia`.

```
# Windows (PowerShell), from the Downloads folder
cd $HOME\Downloads
Rename-Item .\xen-node-windows-amd64.exe xen-node.exe
.\xen-node.exe            # app mode: opens the panel in the browser
.\xen-node.exe --help
```

```
# macOS / Linux, from the Downloads folder
cd ~/Downloads
mv xen-node-darwin-arm64 xen-node   # or xen-node-darwin-amd64 / xen-node-linux-amd64
chmod +x xen-node
./xen-node               # app mode: opens the panel in the browser
./xen-node --help
```

On macOS, if Gatekeeper still blocks it, you can also remove the quarantine flag with `xattr -d com.apple.quarantine xen-node`.

### Across several devices

To connect two of your devices, create a node on each with `inicialitza`, pair them with `aparella` and put the mailbox inside a folder you already sync (Dropbox, iCloud or Syncthing). The `.9x` files travel end-to-end encrypted, and since version 0.2.2 the shared memory and the summaries of the assistants’ reservations travel too, never the tokens or the values.

```
./xen-node inicialitza --casa ./node --node "device:laptop" --propietari "my-name" --classe dispositiu
./xen-node aparella --casa ./node --bustia ./shared-mailbox --node <other-node> --x25519 <key> --ed25519 <key> --classe dispositiu
./xen-node panell --casa ./node --bustia ./shared-mailbox --addr 127.0.0.1:8790
```

[Release on GitHub](https://github.com/qtorb/9xadn-web/releases/tag/xen-node-v0.04.4)

FAQ

## What 9xADN does, and what it doesn’t

Looking for product questions such as what a digital organism is or what MCP means? See the [full product FAQ on the 9xADN homepage](https://9xadn.com/en/#faq).

### Why do Windows or macOS warn me when I open it?

Because v0.04.4 is a test version without code signing. You can continue with “More info” and “Run anyway” on Windows, or right-click → “Open” → “Open” on macOS.

### Does my data leave my computer?

Your organisms, their memory and their rules stay on your computer, and 9xADN has no mandatory cloud. Since v0.04.1, the desktop app sends 5 anonymous usage events to Umami Cloud by default (app start, organism created, assistant connected, sync paired, template exported), never organism names, file paths, rules or memory content. You can turn them off with one click in the panel footer, or with DO_NOT_TRACK=1. If you sync between your devices, the data travels end-to-end encrypted through a folder you already sync. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.

### How do I uninstall it?

Quit 9xADN, disconnect your assistants from the panel (or restore the .9xadn.bak configuration backup), and remove the app or program file and the local data folder.
