Canonical: https://9xadn.com/en/how-it-works/
Updated: 2026-12-25

# How 9xADN works inside

Today, 9xADN is **xen-node v0.02.7**: the local shared memory and control panel for your AI assistants. Assistants (Claude Desktop, Grok Build and other MCP clients) connect to its local MCP server, share a memory stored in `.9x` sprouts on your computer, and propose actions to you. In the Hub panel you see who is doing what, and you are the one who approves, rejects or pauses.
[Download xen-node v0.02.7 ](https://9xadn.com/xen-node/)[See the interactive demo](https://9xadn.com/en/#demo-hub)

Hexagonal architecture (ports and adapters). The core doesn’t know where data comes from or where it’s stored: it receives requests through the ports and applies the rules.

At a glance

## How your assistants work together with 9xADN

Example: Claude Desktop saves a criterion to the shared memory and Grok Build wants to apply it. 9xADN, on your computer, shows you the proposal and waits for your decision.

9xADN · Your computer
9x1 action is waiting for your yes

C**Claude Desktop**Saved a criterion to the shared memory
Cu**Grok Build**Waiting for your yes to apply it
+**+ Other MCP clients**They connect to the same local node

Shares memory
Reads memory
Asks for permission

9x — On your computerlocal .9x

- Shared memory

- Waiting for your yes

1Waiting for your decision

Cu**Grok Build** · proposes an action

“Apply the criterion Claude saved to the shared memory”
Reject✓ ApprovePause

Example diagram: Claude Desktop saves a criterion to 9xADN’s shared .9x memory, on your computer. Grok Build reads that memory and asks for permission to apply the criterion. The proposal appears in the panel, where you decide: Approve, Reject or Pause. Other MCP clients can connect to the same local node.

Step by step

## Three steps: connect, share and decide

It works like air traffic control, not like a prison: 9xADN doesn’t kill processes or lock down the operating system. Assistants connected to its local MCP server propose actions there, and you decide.
7MCP tools

Status, shared memory (read and save), intent leases (claim and release) and actions (propose and check status).1panel to decide

The visual Hub shows the assistants connected to your local node and the proposals waiting for your yes: Approve, Reject or Pause.0mandatory clouds

The `.9x` memory lives on your computer. 9xADN has no telemetry.

1. **Connect**

Link your MCP clients (Claude Desktop, Grok Build…) to 9xADN’s local MCP server. The server offers 7 MCP tools: status, read and save memory, claim and release reservations, and propose actions and check their status.

2. **Share**

Assistants read and save the shared `.9x` memory, and reserve a resource with an intent lease before working on it so two of them don’t get in each other’s way. Each entry records which agent wrote it, from which device and when.

3. **Decide**

When an assistant proposes an action, you see it in the panel and approve or reject it. The assistant never approves it. With “Pause coordination” you suspend all coordination that goes through 9xADN.

The panel

## The Hub panel: see, approve and pause

### The visual Hub

Cards for the assistants using the MCP gateway surround the “9xADN · Your computer” node. Teal lines mean memory or activity; dashed amber means an action is waiting for your yes; grey means coordination is paused.

### Approve or Reject

Below the Hub is the approvals strip. Each proposal waits there for your decision, which is single-use. If nothing is pending, it says so: “All up to date · No pending actions”.

### Pause coordination

The pause button is always at the top. While it is active, 9xADN refuses writes to the shared memory, reservations and action proposals that reach it through MCP. It doesn’t close your assistants.

### Close 9xADN

When you’re done, “Tanca 9xADN” asks for confirmation and shuts the program down cleanly, without a terminal.

### Four secondary tabs

Shared memory (.9x), reservations and activity, folders and sync, and connect assistants (MCP): all the detail, without cluttering the main view.

The xen-node v0.02.7 panel is available in Catalan, Spanish and English; its button names are quoted in Catalan, the default language.

The architecture

## Underneath, an organism of .9x sprouts

9xADN’s memory lives in `.9x` sprouts: small pieces with their own identity that can be verified and replicated across your own devices. That’s why your memory is local and yours, and doesn’t depend on any single AI provider’s cloud.

### Hexagonal core in Go

The core and use cases are written in Go, using the standard library, and talk to everything else only through ports: the MCP server, the panel, the files and the sync mailbox.

### End-to-end encryption

If you sync across your devices, `.9x` sprouts are encrypted for each recipient node with X25519 and signed with Ed25519, and travel through a folder you already sync.

### SHA-256 chained log

Each log entry links to the previous one through its SHA-256 hash, so you can check that it hasn’t been altered or truncated.

### Secrets kept out

The shared memory refuses secrets, tokens and keys, and lease tokens don’t travel during sync.

The digital-organism vision and the open lab continue in the interactive sprout panel demo and on Signals.
[Interactive sprout panel demo ](https://9xadn.com/beta/brots/)[The lab, on Signals ](https://9xadn.com/en/signals/)

Transparency

## What 9xADN doesn’t do

- **It isn’t an antivirus or an operating-system lock.** Control is cooperative: it only governs what goes through its MCP server. If an assistant has direct disk access outside 9xADN, the system doesn’t stop it.

- **“Pause coordination” doesn’t close your assistants.** It pauses coordination: while it is active, 9xADN refuses writes, reservations and proposals that reach it through MCP.

- **It isn’t a cloud.** There is no mandatory cloud and no telemetry, but whatever you send to a remote assistant such as Claude or ChatGPT still goes to that provider as usual.

- **It isn’t signed.** v0.02.7 is a test version without code signing: Windows or macOS may show a warning the first time you open it.

---
Beta with an account: I’ll tell you when it opens https://9xadn.com/en/how-it-works/#llista · hola@9xadn.com
