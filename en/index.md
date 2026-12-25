Canonical: https://9xadn.com/en/
Updated: 2026-12-25

# Switch AI without starting from scratch.

You save your project decisions, criteria and context on your computer so Claude Desktop, Grok Build and other MCP-compatible assistants can consult them, and you review the actions they propose through 9xADN.

**What is 9xADN?** 9xADN is a local program, **xen-node**, for Windows, macOS and Linux. It gives your AI assistants (Claude Desktop, Grok Build and other MCP clients) a shared memory on your computer and a panel where you approve or reject the actions they propose through it. Test version v0.02.7.
[Download xen-node](https://9xadn.com/xen-node/) · [See how it works](https://9xadn.com/en/#demo-hub)

Automatic setup for Claude Desktop and Grok Build · No account required · No telemetry

New · xen-node v0.02.7 · test version[Download for Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/xen-node-windows-amd64.exe)[Download for Mac](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-apple-silicon.zip)[Download for Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.deb)

Mac with an Intel processor: [Intel version](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-intel.zip). Other Linux distributions (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.tar.gz). [How to install it step by step](https://9xadn.com/xen-node/) and check the SHA-256 sum.

In short

## What is 9xADN?

9xADN is the local shared memory and control panel for your AI assistants. It runs on your computer with **xen-node**, a small program that opens with a double click and shows the panel in your browser. Assistants connect to it through a local MCP server. The memory is stored in `.9x` sprouts, end-to-end encrypted when they travel between your own devices.

9xADN has no mandatory cloud and no telemetry. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.

Three pillars

## Your own memory, continuity across AIs, and your final say

### Memory that is yours and independent

Your decisions, criteria and context are stored in `.9x` files on your computer, not locked inside a single AI provider’s cloud.

### Multi-LLM continuity

What you work on with one AI can be picked up by another via MCP, without copy and paste. Each memory entry records which agent wrote it, from which device and when.

### Direct human oversight

Actions that assistants propose through 9xADN wait for your yes in a single panel. The “Pause coordination” button blocks the writes, reservations and proposals that go through 9xADN.

Cooperative governance

## How does cooperative MCP governance work?

It works like air traffic control, not like a prison: 9xADN doesn’t kill processes or block the operating system. Assistants that connect to its local MCP server propose actions to it, and you are the one who decides.

- **Connect**

Link your MCP clients (Claude Desktop, Grok Build…) to 9xADN’s local MCP server.
- **Share**

Assistants read and save the shared memory, and reserve a resource before working on it so two of them don’t collide.
- **Decide**

When an assistant proposes an action, you see it in the panel and approve or reject it. With “Pause coordination” you suspend all coordination that goes through 9xADN.

Transparency

## What is 9xADN NOT?

- **Not an antivirus or an operating-system block.** Control is cooperative: it only governs what goes through its MCP server. If an assistant has direct disk access outside 9xADN, the system doesn’t stop it.
- **“Pause coordination” doesn’t close your assistants.** It pauses coordination: while it is active, 9xADN refuses the writes, reservations and proposals that reach it through MCP.
- **Not a folder backup tool.** Folders are just where your data lives; the value is the shared memory and the control of your assistants.
- **Not a cloud.** There is no mandatory cloud and no telemetry, but whatever you send to a remote AI reaches that provider as usual.

The architecture

## Underneath, an organism of .9x sprouts

9xADN’s memory lives in `.9x` sprouts: small pieces with their own identity that can be verified and replicated across your own devices, through a folder you already sync, end-to-end encrypted. That’s why your memory is local and yours, and doesn’t depend on a single AI provider’s cloud.

The digital-organism vision and the open lab continue in the interactive sprout panel demo and in Signals.
[Interactive sprout panel demo ](https://9xadn.com/beta/brots/) · [The lab, in Signals ](https://9xadn.com/en/signals/)

New · test version

## Download xen-node v0.02.7

9xADN’s local program for Windows, macOS and Linux. Test version, not code-signed: Windows or macOS may show you a warning the first time.[Download for Windows](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/xen-node-windows-amd64.exe)[Download for Mac](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-apple-silicon.zip)[Download for Linux](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.deb)

Mac with an Intel processor: [Intel version](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-macos-intel.zip). Other Linux distributions (Fedora, Arch…): [.tar.gz](https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.02.7/9xADN-linux-amd64.tar.gz). [How to install it step by step](https://9xadn.com/xen-node/) and check the SHA-256 sum.

## Latest signal

The latest thing we learned from research or our own lab about artificial life, and what changes at 9xADN.

- 

2026-12-21

### Swapping the model: ARTEX, Letta and the organism

Weekly comparison · weak · ARTEX: security analyses · Letta: official docs, 2026 · [Akin Gump, 1/12/2026](https://www.akingump.com/en/insights/alerts/the-agentic-era-of-cyber-risk-what-artex-means-for-your-organization) · [Sophos](https://www.sophos.com/en-us/cybersecurity-explained/what-is-artex) · [Letta FAQ](https://docs.letta.com/reference/faq)

**What we saw**
ARTEX, an open-source AI agent framework reused in attacks in 2026, ships no model of its own: according to published analyses, when one model refuses to do something, it uses another. Letta builds agents that keep their memory when the model is swapped. It had created an open file format to move them (.af), but removed it from its products in 2026. Your organism, today, decides with no AI model at all. We ran the test of switching its model off or swapping it on 23 December, in the lab. Until we publish the result, we don’t claim that a swap leaves every permission where it was.

**What we learn**
Swapping the model is no merit in itself. What counts is what is kept and what cannot move: permissions, sources and budget. We proposed to the CTO adding this to the model test: if a model refuses, the organism stays silent and logs it, and never looks for another to do the same thing.

**What changes at 9xADN**

- **Puts to the test** `D04` Portable identity, optional and replaceable AI. The decision had already been made.

**Corrected on 2026-12-23.** 22 Dec: we said Letta has an open file format to move agents; it removed it from its products in 2026. 23 Dec: we said the model test was on 24 Dec; we ran it on 23 Dec, in the lab, and the result isn’t published yet.

[All signals ](https://9xadn.com/en/signals/)

FAQ

## Questions about 9xADN

### What is 9xADN?

9xADN is the local shared memory and control panel for your AI assistants. It runs on your computer with xen-node, available for Windows, macOS and Linux as test version v0.02.7.

### How does cooperative MCP governance work?

Assistants connect to 9xADN’s local MCP server. They can read and save the shared memory, reserve a resource so two of them don’t work on it at once, and propose actions. Proposed actions wait for you to approve or reject them in the panel; the assistant never approves them.

### Does 9xADN stop an AI from touching my files?

Not entirely. 9xADN governs what goes through its MCP server, cooperatively. It is not an antivirus or an operating-system block: if an assistant has direct disk access outside 9xADN, the system doesn’t stop it.

### What does the “Pause coordination” button do?

It pauses coordination: while it is active, 9xADN refuses writes to the shared memory, resource reservations and action proposals that reach it through MCP.

### Does my data leave my computer?

9xADN has no mandatory cloud and no telemetry, and the .9x memory lives on your computer. If you sync between your devices, the .9x sprouts travel end-to-end encrypted through a folder you already sync. Whatever you send to a remote assistant, such as Claude or ChatGPT, still goes to that provider as usual.

### Where does the digital-organism idea fit?

It is the underlying architecture: the memory lives in .9x sprouts that can be verified and replicated across your devices. The open lab and the interactive demo are at /beta/brots/.

9x

## Beta with an account: I’ll tell you when it opens

There will be 50 places, and it will only read public GitHub repositories. It opens once it’s ready and tested. Leave your email and I’ll tell you when you can try it.

---
Beta with an account: https://9xadn.com/en/#llista · hola@9xadn.com
