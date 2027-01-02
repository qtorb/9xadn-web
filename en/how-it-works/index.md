Canonical: https://9xadn.com/en/how-it-works/
Updated: 2026-12-29

# How 9xADN digital organisms work

Create, replicate, and govern your own digital organisms.

9xADN is the creator and manager of your personal digital organisms (.9x). This page starts with the lifecycle of a digital organism: create, switch, read-only human rules, pause or hibernate, and export or import. Pick a template below and activate it in 9xADN on this computer. The app opens a confirmation screen. You create the organism there. If an assistant later proposes a change through 9xADN, the proposal waits in the panel until you approve or reject it.

Creator and manager of your personal digital organisms (.9x), on your own devices.

[Download 9xADN v0.06.11](https://9xadn.com/en/download/) [See the interactive demo](https://9xadn.com/en/#use-cases)

## How 9xADN works in 3 seconds

1. Your `.9x` digital organism (owned by you): live memory, immutable human rules, and read-only sensors (Wi-Fi, Web 20-point, HTTP).
2. Local 9xADN engine (human governance): explores your digital ecosystem, returns [EVIDENCE], and waits for your Approve click.
3. Action and replication: governs Claude Desktop and Grok Build via MCP, and replicates with local Ed25519 signing.

## 1st-gen AI agents vs. 2nd-gen digital organisms — 9xADN

Ownership, memory, motion and governance differ: 2nd-gen organisms are owned by you, keep live local memory, can run scheduled exploration (off by default), and wait for your Approve click.

## 9xADN in brief

1. **Local `.9x` organisms:** Your memory, mission, and read-only human rules live as local files on your computer—no mandatory account or cloud.
2. **Scoped local MCP access:** Assistants like Claude Desktop and Grok Build read the same organism over local MCP, under your read-only rules and per-assistant minimum access.
3. **Human approval before applying:** Proposals wait in your local panel with evidence and audit logging before a proposal is applied through 9xADN.


The digital organism lifecycle

## The lifecycle of a 9xADN digital organism

9xADN is the local creator and manager of your personal digital organisms (.9x). In v0.06.11, every organism follows the same lifecycle:

1. **Create**

   Create an organism from scratch, share memory across your AIs, or start from Integral Defense, SEO Technical Guardian, GEO Entity & Authority, Google Ads Performance or Digital Defense Explorer.
2. **Switch**

   Switch between your organisms from the selector at the top of the panel. Each organism keeps its own name, mission, memory and human rules.
3. **Read-only human rules**

   Write the human rules of each organism. Only you can create, edit or delete them in the panel; assistants receive them through MCP marked as read-only and cannot change them.
4. **Pause or hibernate**

   Pause or hibernate an organism. While the active organism is paused or hibernated, 9xADN refuses memory writes, reservations and action proposals that reach it through MCP.
5. **Export and import**

   Export any organism as a clean `.9x-template.json` template with its name, mission, source template, human rules, optional governance rules and format metadata, never private notes, memory, history or secrets, or as a full `.9x` package (`<slug>.9x.json`) with its identity, traits, human rules, memory and lifecycle state, and import a template or a package in one click.

Assistants connect to the active organism, and you govern what they propose through 9xADN from the panel. The templates below are the way to start.


Start here

## Pick a template and activate it

Each Activate button opens 9xADN on this computer with that template selected. You confirm before anything is created.

### Create from scratch

Write your own rules, memory and limits. Carry the same organism across the devices you authorize.

Activate: http://127.0.0.1:18790/?activa=personal&lang=en

### Shared memory for your AIs

Keep one set of rules and notes that Claude Desktop and Grok Build can both read. Rules, protected notes and proposals wait for your approval.

Activate: http://127.0.0.1:18790/?activa=multi-llm-context&lang=en

### Integral Defense

See which AI apps and connectors run on your computers, which ones your network can reach, and what changed. You decide. Checks are read-only, and exploration stays off until you turn it on.

Activate: http://127.0.0.1:18790/?activa=integral-defense&lang=en

### SEO Technical Guardian

Find technical problems on your site, such as a wrong canonical or a broken redirect. Findings are saved as evidence notes; changing a protected note waits for your approval.

Activate: http://127.0.0.1:18790/?activa=seo-technical-guardian&lang=en

### Google Ads Performance

See which search terms spent money without a conversion, and get a proposed list of negative keywords. 9xADN does not edit your campaigns.

Activate: http://127.0.0.1:18790/?activa=google-ads-performance&lang=en

### GEO Entity & Authority

See how AI assistants name and cite your brand, using facts and sources you can check.

Activate: http://127.0.0.1:18790/?activa=geo-entity-authority&lang=en

### Digital Defense Explorer

Review this computer’s Wi-Fi setup and a 20-point website check. Findings are saved as evidence notes; changing a protected note waits for your approval.

Activate: http://127.0.0.1:18790/?activa=digital-defense-explorer&lang=en

9xADN must be installed and open on this computer. [Download 9xADN](https://9xadn.com/en/download/)

Not opening? Open 9xADN. If another program uses port 18790, the app picks the next free one (up to 18809), and Home shows the same templates.

## Three steps: connect, share and decide

Assistants connect to 9xADN through MCP, the open protocol that lets desktop AI apps like Claude Desktop and Grok Build connect to local tools. You stay the one who decides what gets applied through 9xADN.

8

MCP tools

Status, shared memory (read and save), reservations (claim and release) and actions (propose and check status).

1

panel to decide

The panel shows the assistants connected to 9xADN on your computer and the proposals waiting for your approval: Approve, Reject or Pause.

0

mandatory clouds

The `.9x` memory lives on your computer. Since v0.04.1, the desktop app sends 10 closed anonymous usage events to Umami Cloud by default; you can turn them off in one click.

1. **Connect**

   Connect Claude Desktop, Grok Build or another compatible desktop assistant to 9xADN. The guided setup does it in one click and keeps a backup of the assistant’s configuration.
2. **Share**

   Assistants read and save notes in the shared `.9x` memory, and can reserve a resource before working on it so two of them don’t get in each other’s way. Each entry records which assistant wrote it, from which device and when.
3. **Decide**

   When an assistant proposes an action through 9xADN, you see it in the panel and approve or reject it. The assistant never approves it. With “Pause coordination” you suspend all coordination that goes through 9xADN.

The panel

## The 9xADN panel: see, approve and pause

### Your assistants at a glance

Cards for the assistants connected surround “9xADN · Your computer”. Teal lines mean memory or activity; dashed amber means an action is waiting for your approval; grey means coordination is paused.

### Approve or Reject

Above the diagram of your assistants is the approvals area. Each proposal waits there for your decision, which is single-use. If nothing is pending, it says so: “All up to date · No pending actions”.

### Pause coordination

The pause button is always at the top. While it is active, 9xADN refuses writes to the shared memory, reservations and action proposals that reach it from your assistants. It doesn’t close your assistants.

### Close 9xADN

When you’re done, “Close 9xADN” asks for confirmation and shuts the program down cleanly, without a terminal.

### Home and four working tabs

Home shows your assistants and the approvals waiting for you. Next to it, four tabs: Memory (the shared .9x notebook, with rules, projects and history), Assistants (connection status and setup), Activity (temporary reservations, proposal history, local usage and rejected proposals) and Settings (folders and backups, Git audit and manual MCP setup).

The 9xADN v0.06.11 panel is available in Catalan, Spanish and English.

Transparency

## What 9xADN doesn’t do

- **It isn’t an antivirus or an operating-system lock.** Your approval only covers what assistants propose through 9xADN. If an assistant has direct disk access outside 9xADN, the system doesn’t stop it.
- **“Pause coordination” doesn’t close your assistants.** It pauses coordination: while it is active, 9xADN refuses writes, reservations and proposals that reach it from your assistants.
- **It isn’t a cloud.** There is no mandatory cloud. Since v0.04.1, the desktop app sends 10 closed anonymous usage events to Umami Cloud by default; you can turn them off in one click. Whatever you send to a remote assistant such as Claude or ChatGPT still goes to that provider as usual.
- **Windows isn’t signed.** The Windows download of v0.06.11 is a test version without code signing, so Windows may show a warning the first time you open it. The macOS downloads are signed with Apple Developer ID and notarized by Apple.

The architecture

## Technical details: how the memory is built

Technically, 9xADN runs a local MCP (Model Context Protocol) server on your computer, with 8 tools for status, shared memory, reservations, approvals and read-only checks.

Each 9xADN digital organism keeps its memory in `.9x` files: small pieces with their own identity that can be verified and replicated across your own devices. That’s why your memory is local and yours, and doesn’t depend on any single AI provider’s cloud.

Hexagonal architecture (ports and adapters). The core doesn’t know where data comes from or where it’s stored: it receives requests through the ports and applies the rules.

### Hexagonal core in Go

The core and use cases are written in Go, using the standard library, and talk to everything else only through ports: the MCP server, the panel, the files and the sync mailbox.

### End-to-end encrypted and signed sync

If you sync across your devices, the data travels as a snapshot through a folder you already sync. Each paired computer encrypts what it shares end-to-end for your other paired computers and signs it (Ed25519). Only signed data from paired computers is accepted. The sync service only sees encrypted files. Data only, never executables. Only organisms that already exist on the other computer with the same ID are updated. Governance and per-assistant minimum-access settings stay on the computer where you set them.

### SHA-256 chained log

Each log entry links to the previous one through its SHA-256 hash, so you can check that it hasn’t been altered or truncated.

### Secrets kept out

The shared memory refuses secrets, tokens and keys, and reservation tokens don’t travel during sync.
