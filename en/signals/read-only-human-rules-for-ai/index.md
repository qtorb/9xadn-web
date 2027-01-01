Canonical: https://9xadn.com/en/signals/read-only-human-rules-for-ai/
Updated: 2026-12-26

[← All Signals notes](https://9xadn.com/en/signals/) · Note 4 · 26 Dec 2026

By [Albert Garcia Pujadas](https://www.qtorb.com/)

Verified against code: v0.06.10 · 27 Dec 2026

# Read-only human rules for AI assistants

Create, replicate, and govern your own digital organisms.

If you work with more than one AI assistant, for example Claude Desktop and Grok Build, they often end up sharing the same notes and rules. The trouble starts when each assistant can also edit those rules. One assistant rephrases a rule to fit the task in front of it, another “improves” it later, and a third reads the result as if you had written it. Nothing breaks loudly. The rules simply drift, session after session, away from what you decided.

The fix is to separate what assistants may change from what only you may change. [Letta AI’s memory blocks](https://docs.letta.com/guides/agents/memory-blocks) do this with a `read_only` flag: blocks are read-write by default, but when a block is read-only, the agent cannot update it. Letta suggests this for shared policies that every agent should read but none should rewrite. That idea inspired the read-only human rules in 9xADN.

## How read-only human rules work in 9xADN v0.06.10

- **Stored with the organism.** Each digital organism keeps its human rules in `organismes.json`, a local file on your computer.
- **Visible to assistants, marked read-only.** When an assistant calls `9x_memoria_llegeix`, it receives the human rules of the active organism (or of the organism it asks for), each marked `read_only: true`.
- **Not writable by any MCP tool.** No Model Context Protocol tool can create, change or delete a human rule. Assistants can read the rules and are told to respect them, but they cannot edit them.
- **Edited only by you.** Only you can create, edit or delete human rules, in the local panel.
- **Versioned history.** Every edit or deletion you make is kept in `regles-historial.json`, with the text before and after, so you can review how a rule changed. This history is capped, not unlimited: `regles-historial.json` keeps at most the latest 200 changes across your organisms and stays within 128 KiB, and when either limit is reached the oldest changes are dropped. The panel shows the 20 most recent changes for each organism.

## Who can do what with human rules

| Actor | What they can do |
| --- | --- |
| **Human (local panel)** | Read, create, edit and delete human rules; pause or hibernate organisms; approve or reject the changes assistants propose through MCP. |
| **Connected AI assistant (via local MCP)** | Read the human rules, marked `read_only: true`, and the memory view it is authorized to see, subject to per-assistant minimum access; propose changes with `9x_accio_proposa`, which wait for your decision; never create, edit or delete human rules directly, because no MCP tool can write them. |

One boundary to keep in mind: this protection covers what assistants do through 9xADN. If an assistant writes to files on disk directly, outside 9xADN, 9xADN does not stop it.

Why must the rules be strictly read-only for assistants? In real-world agentic incidents, when an agent can write its own standing rules, a single instruction can turn into a permanent rule that bypasses future approval prompts. Keeping human rules editable only by you, in the local panel, prevents that failure mode by design.

## From repeated rejections to a rule, with your approval

Rules often start as corrections. If you reject the same kind of proposal twice, that rejection is probably a rule you have not written down yet. v0.04.0 adds deterministic local consolidation, with no model involved: 9xADN reviews an organism’s memory and rejections and suggests changes. It detects expired, duplicated or superseded entries, and repeated rejections (two or more discards with the same summary or the same “reconsider if” condition), which it proposes to promote to a `read_only` human rule.

The suggestion appears in the panel, and nothing changes until you press Apply or Discard. No background language model rewrites your rules. A connected AI can save or update unprotected notes, but protected notes stay locked. The rule becomes fixed only when you decide it should.

## Sources

- [Letta AI documentation: memory blocks and read-only blocks](https://docs.letta.com/guides/agents/memory-blocks)

[← All Signals notes](https://9xadn.com/en/signals/) · [Download 9xADN v0.06.10](https://9xadn.com/en/download/)

## Try it with the starter organism

Download 9xADN v0.06.10 for Windows, macOS and Linux, or see how the Multi-LLM Context organism works with Claude Desktop and Grok Build.

[Download 9xADN v0.06.10](https://9xadn.com/en/download/) · [How it works](https://9xadn.com/en/how-it-works/)
