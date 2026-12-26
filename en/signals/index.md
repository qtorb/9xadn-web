Canonical: https://9xadn.com/en/signals/
Updated: 2026-12-26

# Signals

Create, replicate, and govern your own digital organisms.

The 9xADN brand and architecture journal: why we build digital organisms, what we take from ARTEX and Letta AI, and where the honest boundaries are.

Note 1 · 26 Dec 2026

## Why digital organisms, not static orchestrators

Most AI setups today are pipelines: a chain of prompts, tools and steps wired inside one app or one cloud. They work until you switch apps, models or providers. Then the context, the rules and the decisions you built up stay behind, locked in someone else’s product.

A `.9x` digital organism starts from the other end. It is a portable, encrypted personal entity that lives on your own devices. It has a name, a mission, human rules and a memory, and it changes as you correct it. The AI models that read it and work with it are interchangeable: you can change your AI without losing your criteria.

That is why 9xADN is a creator and manager of digital organisms, and not one more orchestrator. In v0.03.0 you can already create organisms from scratch or from a starter template, switch between them, pause, hibernate, export and delete them, and govern what assistants propose through 9xADN from one panel.

An organism is not free to do whatever it wants. It lives only on your own authorized devices, it replicates encrypted `.9x` data and never executables, and anything proposed through 9xADN waits for your approval.

Note 2 · 26 Dec 2026

## Standing on ARTEX and Letta AI

9xADN builds on two public lines of work in AI agents and memory.

**Letta AI** showed that an agent can keep a persistent memory that survives across models and sessions, that memory can be shared, and that some memory blocks can be marked read-only so the agent can read them but never rewrite them. 9xADN takes that idea to your own computer: shared `.9x` memory, a versioned history you can review and restore, and read-only human rules that only you can create, edit or delete in the panel. Assistants receive those rules through MCP marked as read-only.

**ARTEX** works from a different angle: the model proposes, the harness enforces. It separates what a model knows from what it intends to do, uses reservations (leases) so work doesn’t collide, keeps secrets isolated, and asks for verifiable evidence. 9xADN follows the same line locally: assistants propose actions through 9xADN, reservations keep two assistants from working on the same resource at once, the shared memory refuses secrets, tokens and keys, and every proposal waits in the panel until you approve or reject it.

Together they describe what a digital organism needs: a memory that stays yours and learns from your corrections, and a harness that keeps the models’ proposals under your rules.

Note 3 · 26 Dec 2026

## Free exportable .9x templates and honest boundaries

A digital organism is easier to understand when you can start from one. v0.03.0 includes three starter templates:

- **Multi-LLM Context** · “Change your AI, not your mind.” Shared criteria, read-only human rules and MCP approvals across Claude Desktop, Grok Build and other local MCP assistants. Ready today.
- **Project / Client Guardian** · a dedicated organism for one project or client, with human rules to check pricing, scope and decisions before anything ships.
- **Personal Sentinel** · a local hygiene organism with human rules to guard key folders, keep secrets out of notes and shared files, and ask before file changes.

Any organism can be exported as a free `.9x-template.json` file, and a template can be imported in one click. The export contains only the name, the mission and the human rules: never private notes, never secrets. 9xADN checks the format and the size (64 KiB at most) of an imported template and refuses secrets.

Replication, in 9xADN, means encrypted `.9x` data moving between your own authorized devices. It never means executables, and it never means spreading to devices you don’t own. Today, sync between your own devices covers the starter organism, Multi-LLM Context; sync for additional organisms comes next.

And the boundaries stay the same: 9xADN is not an antivirus and does not block what an assistant does directly on disk outside 9xADN. Your approval covers what assistants propose through 9xADN. v0.03.0 is a test release without code signing, and validation on real Windows and macOS computers is still pending.

## Try it with the starter organism

Download 9xADN v0.03.0 for Windows, macOS and Linux, or see how the Multi-LLM Context organism works with Claude Desktop and Grok Build.

[Download 9xADN v0.03.0](https://9xadn.com/xen-node/) · [How it works](https://9xadn.com/en/how-it-works/)
