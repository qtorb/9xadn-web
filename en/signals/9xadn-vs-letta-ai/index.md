Canonical: https://9xadn.com/en/signals/9xadn-vs-letta-ai/
Updated: 2026-12-26

[← All Signals notes](https://9xadn.com/en/signals/) · Note 5 · 26 Dec 2026

By [Albert Garcia Pujadas](https://www.qtorb.com/)

# 9xADN vs. Letta AI: what they share and where they differ

Create, replicate, and govern your own digital organisms.

[Letta AI](https://docs.letta.com/guides/agents/memory) is one of the best-known projects for stateful agents, agents that keep memory across conversations. 9xADN learned from its approach to memory, so it is fair to ask how the two relate. The short answer: they share several ideas about memory, but they are built for different people and different jobs.

## What they share

- **Stateful memory shared across agents.** In Letta, a memory block can be attached to several agents at once, so an update is visible everywhere. In 9xADN, Claude Desktop, Grok Build and other local MCP assistants read and propose changes to the same shared memory of a digital organism.
- **Read-only memory.** Letta lets you mark a [memory block as read-only](https://docs.letta.com/guides/agents/memory-blocks/), so the agent can read it but cannot update it. 9xADN applies the same principle to human rules: assistants receive them marked `read_only: true`, and only you can change them. See [Note 4 · Read-only human rules for AI assistants](https://9xadn.com/en/signals/read-only-human-rules-for-ai/).
- **Core and archive.** Letta keeps [memory blocks](https://docs.letta.com/guides/agents/memory-blocks/) always visible in context, while [archival memory](https://docs.letta.com/guides/agents/archival-memory/) is queried on demand. 9xADN v0.04.1 organizes memory in `core` and `archive` tiers: assistants read core memory by default, plus the number of archived entries, and reach archive entries only through a search or on request.
- **Memory consolidation.** Letta has explored memory consolidation with [sleep-time compute](https://www.letta.com/blog/sleep-time-compute), where agents use downtime to rethink and rewrite their memory. 9xADN v0.04.1 consolidates too, but deterministically and with no model: it suggests cleaning up expired, duplicated or superseded entries and promoting repeated rejections to human rules, and nothing changes until you approve.

## Where they differ

**Letta AI** is a developer platform, with an API and SDK and a server that persists agent state, for developers and teams who build custom stateful agents from scratch: their prompts, tools, memory blocks and multi-agent setups.

**9xADN** (v0.04.1) is a single-binary local desktop app for Windows, macOS and Linux, with no Docker, no database and no cloud account. It is for individuals who already use Claude Desktop, Grok Build and other local MCP assistants and want portable personal `.9x` digital organisms, with bi-temporal memory (entries can carry validity dates and be queried as of a given date), deterministic consolidation that you approve, a local Coverage Ledger of the governance decisions made by the harness, and free exportable `.9x` templates.

## Verdict: complementary, not mutually exclusive

Pick Letta AI when you are building custom agent backends and want a platform to design and run stateful agents. Pick 9xADN when you want to govern your own desktop AI assistants locally, with memory and rules that stay on your devices and under your approval. A team could even use both: Letta to build agents, and 9xADN to keep a person’s shared rules and memory consistent across the assistants on their computer.

## Sources

- [Letta AI documentation: memory blocks](https://docs.letta.com/guides/agents/memory-blocks/)
- [Letta AI documentation: introduction to stateful agents](https://docs.letta.com/guides/agents/memory)
- [Letta AI documentation: archival memory](https://docs.letta.com/guides/agents/archival-memory/)
- [Letta blog: Sleep-time Compute](https://www.letta.com/blog/sleep-time-compute)

[← All Signals notes](https://9xadn.com/en/signals/) · [Download 9xADN v0.04.1](https://9xadn.com/xen-node/)

## Try it with the starter organism

Download 9xADN v0.04.1 for Windows, macOS and Linux, or see how the Multi-LLM Context organism works with Claude Desktop and Grok Build.

[Download 9xADN v0.04.1](https://9xadn.com/xen-node/) · [How it works](https://9xadn.com/en/how-it-works/)
