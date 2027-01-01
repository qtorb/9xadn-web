Canonical: https://9xadn.com/en/signals/exportable-9x-templates-and-boundaries/
Updated: 2026-12-26

[← All Signals notes](https://9xadn.com/en/signals/) · Note 3 · 26 Dec 2026

By [Albert Garcia Pujadas](https://www.qtorb.com/)

Verified against code: v0.06.10 · 27 Dec 2026

# Free exportable .9x templates and honest boundaries

Create, replicate, and govern your own digital organisms.

A digital organism is easier to understand when you can start from one. You can build from scratch, share memory across your AIs, or start from a current template. Activate opens a confirmation screen in 9xADN on this computer. You create the organism there.

- **Create from scratch** · Write your own rules, memory and limits. Carry the same organism across the devices you authorize. Activate: http://127.0.0.1:18790/?activa=personal&lang=en
- **Shared memory for your AIs** · Keep one set of rules and notes that Claude Desktop and Grok Build can both read. Rules, protected notes and proposals wait for your approval. Activate: http://127.0.0.1:18790/?activa=multi-llm-context&lang=en
- **Integral Defense** · See which AI apps and connectors run on your computers, which ones your network can reach, and what changed. You decide. Checks are read-only, and exploration stays off until you turn it on. Activate: http://127.0.0.1:18790/?activa=integral-defense&lang=en
- **SEO Technical Guardian** · Find technical problems on your site, such as a wrong canonical or a broken redirect. Findings are saved as evidence notes; changing a protected note waits for your approval. Activate: http://127.0.0.1:18790/?activa=seo-technical-guardian&lang=en
- **Google Ads Performance** · See which search terms spent money without a conversion, and get a proposed list of negative keywords. 9xADN does not edit your campaigns. Activate: http://127.0.0.1:18790/?activa=google-ads-performance&lang=en
- **GEO Entity & Authority** · See how AI assistants name and cite your brand, using facts and sources you can check. Activate: http://127.0.0.1:18790/?activa=geo-entity-authority&lang=en
- **Digital Defense Explorer** · Review this computer’s Wi-Fi setup and a 20-point website check. Findings are saved as evidence notes; changing a protected note waits for your approval. Activate: http://127.0.0.1:18790/?activa=digital-defense-explorer&lang=en

9xADN must be installed and open on this computer. [Download 9xADN](https://9xadn.com/en/download/)

Not opening? Open 9xADN. If another program uses port 18790, the app picks the next free one (up to 18809), and Home shows the same templates.

Any organism can be exported as a free `.9x-template.json` file, and a template can be imported in one click. The export contains the name, the mission, the source template, the human rules, optional governance rules and format metadata: never private notes, memory or history, and never secrets. 9xADN checks the format and the size (64 KiB at most) of an imported template and refuses secrets. You can inspect a synthetic example exported by 9xADN v0.06.10: [digital-defense-explorer.v0047.9x-template.json](https://9xadn.com/examples/digital-defense-explorer.v0047.9x-template.json).

## Specialized templates (.9x-template.json)

Four specialized, practitioner-grade templates separate [EVIDENCE] (primary data observed or measured with source, tool and date) from [HYPOTHESIS] (any inference or unvalidated recommendation, with how it will be tested). You can import them directly in 9xADN v0.06.10 (Settings → Import a .9x file).

- [SEO Technical Guardian](https://9xadn.com/examples/seo-technical-guardian.9x-template.json) · `seo-technical-guardian.9x-template.json`
- [GEO Entity & Authority](https://9xadn.com/examples/geo-entity-authority.9x-template.json) · `geo-entity-authority.9x-template.json`
- [Google Ads Performance & Spend Control](https://9xadn.com/examples/google-ads-performance.9x-template.json) · `google-ads-performance.9x-template.json`
- [Digital Defense Explorer](https://9xadn.com/examples/digital-defense-explorer.v0047.9x-template.json) · `digital-defense-explorer.v0047.9x-template.json`

Each template now includes two executable playbooks, stored as read-only human rules: SEO Technical Guardian (full technical crawl and indexation audit; 48-hour traffic drop triage), GEO Entity & Authority (entity and AI citation audit; competitor citation gap check) and Google Ads Performance (weekly search terms, budget and conversion audit; pre-launch campaign QA gate). When you ask for one by name, a connected assistant follows its steps, saves the snapshot with `9x_memoria_desa` and sends every live change through `9x_accio_proposa` for your approval.

Level 2 templates add native execution (`organism.execucio`) and require v0.04.4. Importing them leaves the capabilities inactive until you activate them in the panel. The domain `example.com` is a placeholder: replace it with your domain before you activate the checks.

- [SEO Technical Guardian](https://9xadn.com/examples/seo-technical-guardian.level-2.9x-template.json) · `seo-technical-guardian.level-2.9x-template.json`
- [GEO Entity & Authority](https://9xadn.com/examples/geo-entity-authority.level-2.9x-template.json) · `geo-entity-authority.level-2.9x-template.json`
- [Google Ads Performance & Spend Control](https://9xadn.com/examples/google-ads-performance.level-2.9x-template.json) · `google-ads-performance.level-2.9x-template.json`


Replication, in 9xADN, means `.9x` data moving between your own authorized devices. It never means executables, and it never means spreading to devices you don’t own. Each paired computer encrypts what it shares end-to-end for your other paired computers and signs it (Ed25519). Only signed data from paired computers is accepted. The sync service only sees encrypted files. Data only, never executables. Sync carries your organisms’ human rules and notes. Only organisms that already exist on the other computer with the same ID are updated. Governance and per-assistant minimum-access settings stay on the computer where you set them.

And the boundaries stay the same: 9xADN is not an antivirus and does not block what an assistant does directly on disk outside 9xADN. Your approval covers what assistants propose through 9xADN. v0.06.10 is a test release without code signing, and validation on real Windows and macOS computers is still pending.

[← All Signals notes](https://9xadn.com/en/signals/) · [Download 9xADN v0.06.10](https://9xadn.com/en/download/)

## Try it with the starter organism

Download 9xADN v0.06.10 for Windows, macOS and Linux, or see how the Multi-LLM Context organism works with Claude Desktop and Grok Build.

[Download 9xADN v0.06.10](https://9xadn.com/en/download/) · [How it works](https://9xadn.com/en/how-it-works/)
