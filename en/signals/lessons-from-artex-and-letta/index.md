Canonical: https://9xadn.com/en/signals/lessons-from-artex-and-letta/
Updated: 2026-12-26

[← All Signals notes](https://9xadn.com/en/signals/) · Note 2 · 26 Dec 2026

By [Albert Garcia Pujadas](https://www.qtorb.com/)

Verified against code: v0.06.12 · 27 Dec 2026

# Lessons from ARTEX and Letta AI

Create, replicate, and govern your own digital organisms.

**ARTEX** is an open-source, AI-powered penetration-testing framework in which large language models coordinate several agents to attack target systems, and it is used here as a cautionary lesson: what it is, what happened, and what we learn from it. In December 2026, researchers reported that autonomous AI agents running ARTEX attacked or probed 51 US government organizations and broke into defense suppliers ([CyberScoop, 24 Dec 2026](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers)). A review of its source code found that ARTEX bypasses its engine’s approval step for every agent and, by default, exposes the operator’s model API keys and database password to commands run by its agents ([Cloud Security Alliance, 1 Dec 2026](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/)).

**What we learn from it.** Those failures, bypassed approvals and exposed operator keys, show why 9xADN separates proposals from human sign-off and keeps secrets isolated. In 9xADN, assistants propose actions through 9xADN and every proposal waits in the panel until you approve or reject it; the assistant never approves its own proposal. The shared memory refuses secrets, tokens and keys, and reservations keep two assistants from working on the same resource at once. Your approval covers only what assistants propose through 9xADN: 9xADN is not an antivirus and does not block what an assistant does directly on disk outside it.

**[Letta AI](https://docs.letta.com/guides/agents/memory-blocks)** works on a different problem: memory. It showed that an agent can keep a persistent memory that survives across models and sessions, that memory can be shared, and that some [memory blocks can be marked read-only](https://docs.letta.com/guides/agents/memory-blocks) so the agent can read them but never rewrite them. 9xADN takes that idea to your own computer: shared `.9x` memory, a versioned history you can review and restore, and read-only human rules that only you can create, edit or delete in the panel. Assistants receive those rules through MCP marked as read-only.

Together they describe what a digital organism needs: a memory that stays yours and learns from your corrections, and rules and approvals that keep the models’ proposals under your control.

## Sources

- [CyberScoop, 24 Dec 2026: Exposed servers reveal how AI agents are going after the US government](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers)
- [Cloud Security Alliance, 1 Dec 2026: Hacking the Hacker’s Agent, target-side code execution against ARTEX](https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/)
- [Letta AI documentation: memory blocks](https://docs.letta.com/guides/agents/memory-blocks)

[← All Signals notes](https://9xadn.com/en/signals/) · [Download 9xADN v0.06.12](https://9xadn.com/en/download/)

## Try it with the starter organism

Download 9xADN v0.06.12 for Windows, macOS and Linux, or see how the Multi-LLM Context organism works with Claude Desktop and Grok Build.

[Download 9xADN v0.06.12](https://9xadn.com/en/download/) · [How it works](https://9xadn.com/en/how-it-works/)
