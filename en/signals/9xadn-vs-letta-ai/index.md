Canonical: https://9xadn.com/en/signals/9xadn-vs-letta-ai/
Updated: 2026-12-26

[← All Signals notes](https://9xadn.com/en/signals/) · Note 5 · 26 Dec 2026

By [Albert Garcia Pujadas](https://www.qtorb.com/)

Verified against code: v0.06.11 · 27 Dec 2026

# 9xADN vs. Letta AI: what they share and where they differ

Create, replicate, and govern your own digital organisms.

[Letta AI](https://docs.letta.com/guides/agents/memory) is one of the best-known projects for stateful agents, agents that keep memory across conversations. 9xADN learned from its approach to memory, so it is fair to ask how the two relate. The short answer: they share several ideas about memory, but they are built for different people and different jobs.

## What they share

- **Stateful memory shared across agents.** In Letta, a memory block can be attached to several agents at once, so an update is visible everywhere. In 9xADN, Claude Desktop, Grok Build and other local MCP assistants read and propose changes to the same shared memory of a digital organism.
- **Read-only memory.** Letta lets you mark a [memory block as read-only](https://docs.letta.com/guides/agents/memory-blocks/), so the agent can read it but cannot update it. 9xADN applies the same principle to human rules: assistants receive them marked `read_only: true`, and only you can change them. See [Note 4 · Read-only human rules for AI assistants](https://9xadn.com/en/signals/read-only-human-rules-for-ai/).
- **Core and archive.** Letta keeps [memory blocks](https://docs.letta.com/guides/agents/memory-blocks/) always visible in context, while [archival memory](https://docs.letta.com/guides/agents/archival-memory/) is queried on demand. 9xADN v0.06.11 organizes memory in `core` and `archive` tiers: assistants read core memory by default, plus the number of archived entries, and reach archive entries only through a search or on request.
- **Memory consolidation.** Letta has explored memory consolidation with [sleep-time compute](https://www.letta.com/blog/sleep-time-compute), where agents use downtime to rethink and rewrite their memory. 9xADN v0.06.11 consolidates too, but deterministically and with no model: it suggests cleaning up expired, duplicated or superseded entries and promoting repeated rejections to human rules, and nothing changes until you approve.

## Where they differ

**Letta AI** is a platform for building, running and managing stateful agents, aimed at developers and teams who design custom agents: their prompts, tools, memory and multi-agent setups. To be fair, Letta already runs locally: its CLI can run agents in-process with all agent state kept on the device and no Letta account required, alongside its self-hosted App Server and Letta Cloud. Its long-term memory is [MemFS](https://docs.letta.com/concepts/memfs/), a Git-backed memory filesystem of Markdown files with full version history.

**9xADN** (v0.06.11) is a single-binary local desktop app for Windows, macOS and Linux, with no Docker, no database and no cloud account. It is for individuals who already use Claude Desktop, Grok Build and other local MCP assistants and want portable personal `.9x` digital organisms, with bi-temporal memory (entries can carry validity dates and be queried as of a given date), deterministic consolidation that you approve, a local Coverage Ledger of the governance decisions made by the harness, and free exportable `.9x` templates.

|  | 9xADN | Letta AI |
| --- | --- | --- |
| **Local execution** | Yes (single local binary + MCP server) | Yes (local CLI / server) |
| **Managed object** | `.9x` personal digital organism | Stateful Letta agent |
| **Primary use case** | Share memory & human rules across existing desktop assistants (Claude Desktop, Grok Build, etc.) | Build, run, and manage stateful agents |
| **Governance** | Read-only human rules, per-assistant minimum access, and MCP approvals in a local panel | Depends on agent mode and developer configuration |

## Looking for a local alternative to Letta AI?

If you want stateful agents that run on your own computer, Letta itself already offers that: its local CLI keeps agent state on the device, needs no Letta account, and stores memory in Git-backed MemFS. In that sense, you do not need an alternative to Letta to run agents locally.

9xADN answers a different need. It does not build or run agents of its own. It is a local app and MCP server that lets the desktop assistants you already use, such as Claude Desktop and Grok Build, share one memory and one set of read-only human rules, with changes proposed through 9xADN waiting for your approval in a local panel.

The two are complementary when you build stateful agents with Letta and also want the assistants on your computer to respect the same memory and rules. Pick Letta when your job is to build, run and manage stateful agents. Pick 9xADN when your job is to govern existing desktop assistants locally, with human rules that only you can edit.

## Verdict: complementary, not mutually exclusive

Pick Letta AI when you are building custom agent backends and want a platform to design and run stateful agents. Pick 9xADN when you want to govern your own desktop AI assistants locally, with memory and rules that stay on your devices and under your approval. A team could even use both: Letta to build agents, and 9xADN to keep a person’s shared rules and memory consistent across the assistants on their computer.

## Sources

- [Letta AI documentation: memory blocks](https://docs.letta.com/guides/agents/memory-blocks/)
- [Letta AI documentation: introduction to stateful agents](https://docs.letta.com/guides/agents/memory)
- [Letta AI documentation: archival memory](https://docs.letta.com/guides/agents/archival-memory/)
- [Letta blog: Sleep-time Compute](https://www.letta.com/blog/sleep-time-compute)
- [Letta documentation: self-hosting and local runtime](https://docs.letta.com/self-hosting/)
- [Letta documentation: MemFS](https://docs.letta.com/concepts/memfs/)

[← All Signals notes](https://9xadn.com/en/signals/) · [Download 9xADN v0.06.11](https://9xadn.com/en/download/)

## Try it with the starter organism

Download 9xADN v0.06.11 for Windows, macOS and Linux, or see how the Multi-LLM Context organism works with Claude Desktop and Grok Build.

[Download 9xADN v0.06.11](https://9xadn.com/en/download/) · [How it works](https://9xadn.com/en/how-it-works/)
