Canonical: https://9xadn.com/en/
Updated: 2026-12-25

# Switch AI without starting from scratch.

Change your AI, not your mind.

If you work with more than one AI assistant, 9xADN keeps the notes they share on your computer and lets you approve or reject what they propose through it.

Shared memory and approvals for your AI assistants, on your computer.

[Download 9xADN](https://9xadn.com/xen-node/) [See the interactive demo](https://9xadn.com/en/#demo-hub)

v0.02.10 test release · unsigned · Windows, macOS, Linux

Works with Claude Desktop, Grok Build and other desktop assistants that support local MCP · No account required · No telemetry

Direct downloads · 9xADN v0.02.10 · test release

[Download for Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/xen-node-windows-amd64.exe)[Download for Mac](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-macos-apple-silicon.zip)[Download for Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-linux-amd64.deb)

Mac with an Intel processor: [Intel version](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-macos-intel.zip). Other Linux distributions (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-linux-amd64.tar.gz). [How to install it step by step](https://9xadn.com/xen-node/) and check the SHA-256 sum.

Interactive demo

## Try it here: one memory, two assistants

Interactive simulation with example data (project Tramuntana). It doesn’t connect to any assistant or save anything: it replays, step by step, what 9xADN does on your computer.

1Save a rule with Claude2Switch to Grok Build3Decide

9xADN · Your computerInteractive simulation · example data · project Tramuntana

9*x*Shared memoryShared memory1 action is waiting for your approvalProposal approvedProposal rejectedCoordination paused

C

**Claude Desktop**Saved a rule for project TramuntanaThe Tramuntana rule is now in the shared memoryThe Tramuntana rule is in the shared memory

GB

**Grok Build**Hasn’t read the memory yetRead the Tramuntana rule, without copy and pasteWaiting for your approval to apply the changeThe proposal got your approvalThe proposal was rejectedPaused: the proposal is still waiting

+

**+ Other compatible assistants**They connect to the same 9xADN on your computer

Saves the ruleShares memoryShares memory
Reads memory
Asks for permission

9*x*On your computerlocal .9x · 0 noteslocal .9x · 1 shared notelocal .9x · 1 shared note

- Shared memory
- Waiting for your approval

Scene 1 · Save a rule with Claude

Shared memory · project Tramuntana

“Tone of the Tramuntana proposal: clear, direct and without exaggeration.”

Saved by Claude Desktop · editable

Claude Desktop saves a writing rule for project Tramuntana to the shared memory. The note stays on your computer, and you can read and edit it.

Next: switch to Grok Build →

Scene 2 · Switch to Grok Build

Shared memory · project Tramuntana

“Tone of the Tramuntana proposal: clear, direct and without exaggeration.”

Saved by Claude Desktop · editable

You open Grok Build and ask it to continue the Tramuntana proposal. Grok Build reads the same rule from the shared memory, with no copy and paste.

Next: decide →

Scene 3 · Decide

Grok Build proposes a concrete change. Nothing is applied until you decide.

GB**Grok Build** · proposes an action

“Replace ‘AI training’ with ‘AI adoption programme’ in the Tramuntana proposal”

✓ ApproveRejectPause

✓ You approved this proposal

In this simulation no change is applied. In the real app, 9xADN records your approval for this specific proposal; it doesn’t grant permission for anything else.

Start again[Download 9xADN](https://9xadn.com/xen-node/)

✕ You rejected this proposal

The change isn’t applied through 9xADN. The Tramuntana note stays in the shared memory.

Start again[Download 9xADN](https://9xadn.com/xen-node/)

❚❚ Coordination paused

While coordination is paused, 9xADN rejects the writes, reservations and proposals that reach it from your assistants, and this proposal stays pending. Pausing doesn’t close Grok Build.

Start again[Download 9xADN](https://9xadn.com/xen-node/)

Simulation with example data from project Tramuntana. Scene 1: Claude Desktop saves a rule to the shared .9x memory. Scene 2: Grok Build reads that note without copy and paste. Scene 3: Grok Build proposes replacing “AI training” with “AI adoption programme”, and you choose Approve, Reject or Pause.

In short

## What is 9xADN?

9xADN is for people who work with more than one AI assistant. It is a small local program for Windows, macOS and Linux that opens with a double click and shows its panel in your browser. It keeps the notes your assistants share in `.9x` files on your computer, and in the panel you approve or reject what they propose through 9xADN.

Assistants connect to 9xADN through MCP, the open protocol that lets desktop AI apps like Claude Desktop and Grok Build connect to local tools.

9xADN has no mandatory cloud and no telemetry. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.

Three pillars

## One shared memory, your approval, on your computer

### What you save with one AI, another can read

Save a note or a rule with Claude Desktop, and Grok Build can read the same context without copy and paste. Each memory entry records which assistant wrote it, from which device and when.

### What they propose through 9xADN waits for your approval

When an assistant proposes an action through 9xADN, it waits in the panel until you approve or reject it. The assistant never approves it. With “Pause coordination” you suspend the writes, reservations and proposals that go through 9xADN.

### On your computer, with no account required and no telemetry

Your notes live in `.9x` files on your computer, not locked inside a single AI provider. Whatever you send to a remote assistant still reaches that provider as usual.

Step by step

## How your assistants share 9xADN

Three steps: connect, share and decide. You stay the one who decides what gets applied through 9xADN.

1. **Connect**

   Connect Claude Desktop, Grok Build or another compatible desktop assistant to 9xADN. The guided setup does it in one click and keeps a backup of the assistant’s configuration.
2. **Share**

   Assistants read and save notes in the shared memory, and can reserve a resource before working on it so two of them don’t collide.
3. **Decide**

   When an assistant proposes an action through 9xADN, you see it in the panel and approve or reject it. With “Pause coordination” you suspend all coordination that goes through 9xADN.

Transparency

## What 9xADN doesn’t do

- **It isn’t an antivirus or an operating-system block.** Your approval only covers what assistants propose through 9xADN. If an assistant has direct disk access outside 9xADN, the system doesn’t stop it.
- **“Pause coordination” doesn’t close your assistants.** While it is active, 9xADN refuses the writes, reservations and proposals that reach it from your assistants.
- **It isn’t a folder backup tool.** Folders are just where your data lives; the value is the shared memory and your approval.
- **It isn’t a cloud.** There is no mandatory cloud and no telemetry, but whatever you send to a remote AI reaches that provider as usual.

New · test version

## Download 9xADN v0.02.10

9xADN’s local program for Windows, macOS and Linux. Test version, not code-signed: Windows or macOS may show you a warning the first time.

[Download for Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/xen-node-windows-amd64.exe)[Download for Mac](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-macos-apple-silicon.zip)[Download for Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-linux-amd64.deb)

Mac with an Intel processor: [Intel version](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-macos-intel.zip). Other Linux distributions (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.10/9xADN-linux-amd64.tar.gz). [How to install it step by step](https://9xadn.com/xen-node/) and check the SHA-256 sum.

FAQ

## Questions about 9xADN

### What is 9xADN?

9xADN is for people who work with more than one AI assistant. It keeps the notes they share on your computer, in local .9x files, and gives you a panel where you approve or reject what they propose through 9xADN. It is a free test release, v0.02.10, for Windows, macOS and Linux.

### What is MCP?

MCP is the open protocol that lets desktop AI apps like Claude Desktop and Grok Build connect to local tools. 9xADN uses it so compatible assistants can read and save the shared memory and propose actions for you to approve.

### Does it work with ChatGPT or Gemini?

9xADN works directly with Claude Desktop, Grok Build and any desktop assistant that supports local MCP servers. ChatGPT on the web and Gemini on the web have no direct local MCP connection today, so there you can copy a summary across manually.

### Is it free? Is it open source?

It is a free test release (v0.02.10). The source code is public at github.com/qtorb/9xadn; all rights are reserved for now, and a license has not been chosen yet.

### How is it different from each AI’s built-in memory?

Built-in memory stays locked inside one provider. 9xADN keeps your notes in local .9x files on your computer, so several assistants can read the same context.

### Does the assistant read the memory automatically?

It depends on the assistant. Some read it when it is relevant; you can also ask the assistant directly to check your 9xADN memory.

### Is it encrypted on disk?

It is stored locally on your computer and is not sent to any 9xADN server. When you sync between your devices, the data travels end-to-end encrypted. The local files themselves rely on your operating system’s disk encryption (FileVault, BitLocker or LUKS).

### How do I uninstall it?

Quit 9xADN, disconnect your assistants from the panel (or restore the .9xadn.bak configuration backup), and remove the app or program file and the local data folder.

### What does the “Pause coordination” button do?

It pauses coordination: while it is active, 9xADN refuses writes to the shared memory, resource reservations and action proposals that reach it from your assistants.

### Does my data leave my computer?

9xADN has no mandatory cloud and no telemetry, and the .9x memory lives on your computer. If you sync between your devices, the data travels end-to-end encrypted through a folder you already sync. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.
