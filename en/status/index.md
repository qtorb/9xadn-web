Canonical: https://9xadn.com/en/status/
Updated: 2026-12-29

# What’s real today and what’s next

Create, replicate, and govern your own digital organisms.

We’d rather say it plainly. Today you can download **9xADN v0.06.12** for Windows, macOS and Linux: the creator and manager of your personal digital organisms (`.9x`), with 7 templates, including starting from scratch, read-only human rules and the panel where you approve, reject or pause what your AI assistants propose through 9xADN. It is a test version. Validation on real computers and with users comes next, and some pieces are deliberately paused until we have that data.

[Download 9xADN v0.06.12](https://9xadn.com/en/download/) [How it works](https://9xadn.com/en/how-it-works/)

Updated on 2026-12-29

> Current release: v0.06.12 · Code & CI verified: 27 Dec 2026

## At a glance

1. **What you can try today (v0.06.12)**: Local panel, 7 templates, including starting from scratch, [.9x export/import](https://9xadn.com/en/signals/exportable-9x-templates-and-boundaries/), read-only human rules, local MCP server and end-to-end encrypted and signed sync.
2. **Pending real-machine validation**: End-to-end tests on real Windows and macOS PCs with Claude Desktop and Grok Build, real panel screenshots, and Windows code signing. The macOS downloads are signed with Apple Developer ID and notarized by Apple since 1 Jan 2027.
3. **Out of scope**: Cloud accounts, unauthorized propagation, and background execution without your approval.


## What changed last

1. **2 Jan 2027 · v0.06.12 — See all your organisms and create new ones step by step** — The new Organisms view lists all your organisms with their status. You can create an organism from scratch or start from a template, preview its rules and choose which ones to include. Nothing is created until you confirm. The macOS app and terminal binaries are signed with Apple Developer ID and notarized by Apple, and the macOS binaries inside the Claude Desktop bundle (.mcpb) are the same signed and notarized binaries. The Windows download is not code-signed. **Why:** You should be able to see all your organisms in one place and know exactly what will be created before confirming.
2. **2 Jan 2027 · v0.06.11 — Name a new organism when you create it** — You can now name a new organism when creating it. No more duplicate “Personal”: creating a blank organism without a name no longer adds another organism named “Personal” when one already exists; it gets the next free name, such as “Personal 2”. The macOS app and terminal binaries are signed with Apple Developer ID and notarized by Apple, and the macOS binaries inside the Claude Desktop bundle (.mcpb) are the same signed and notarized binaries. The Windows download is not code-signed. **Why:** Each new organism should have its own name, so you can tell your organisms apart.
3. **1 Jan 2027 · v0.06.10 — Clearer confirmation when your AI reads your organism** — When your AI has read your organism, the panel now says it “has read the rules and the notes”, in English, Catalan and Spanish, instead of “active notes”. The macOS app and terminal binaries are signed with Apple Developer ID and notarized by Apple, and the macOS binaries inside the Claude Desktop bundle (.mcpb) are now the same signed and notarized binaries. The Windows download is not code-signed. **Why:** The confirmation should use the same words as the rest of the panel, and Mac users should get signed downloads, including through Claude Desktop.
4. **31 Dec 2026 · v0.06.9 — Automatic updates and clearer steps with your AI** — When you open the new version, 9xADN closes the previous one gracefully and takes its place on Windows, macOS and Linux, keeping your data. After copying a question, 9xADN tells you to paste it into your AI and send it, and the panel shows when that AI has read your organism. If Claude is still using an earlier version, the panel asks you to restart it. Your AI also receives 9xADN information in plain language, without empty sections. The Windows download is not code-signed. **Why:** Updating should not need manual steps, and every screen should tell you what to do next.
5. **31 Dec 2026 · v0.06.8 — Desktop icon on Windows, macOS and Linux** — 9xADN adds its icon to your desktop on Windows, macOS and Linux, on by default. You can remove it or add it again in Settings, and uninstalling 9xADN removes it. It never overwrites or deletes a file of yours with the same name. On Windows, the welcome screen has a “Put an icon on the desktop” switch, on by default and visible without scrolling. On Linux, the .desktop entry text is in English, with Catalan and Spanish translations. This release is unsigned. **Why:** You should be able to open 9xADN from the desktop, and decide yourself whether the icon stays.
6. **31 Dec 2026 · v0.06.7 — Windows app with its own window, and steps on every screen** — 9xADN installs on Windows, with an entry in the Start menu and its own window. Every screen shows the steps: what is done, the next action, and whether you can close. Notes containing ordinary words such as “masia” are no longer blocked as secrets. The panel tells you what to do next. Opening a request never approves it by accident, and you are warned before losing unsaved text. This release is unsigned. **Why:** Each screen should make clear what to do next and prevent accidental approvals or lost text.
7. **29 Dec 2026 · v0.06.6 — Clearer panel labels and template cards, private Windows permissions, and a Claude Desktop bundle** — Settings > Replica shows a visible label on the sync folder field. A proposal appears only on the Home of its own organism. “View details” has the size of the other secondary links. Integral Defense and Digital Defense each have their own subtitle and illustration, and the technical panel says 10 closed events. On Windows, private files get permissions for the current user only, also in a custom or shared folder. `xen-node mcp` can start without `--casa`, and the release includes a bundle for Claude Desktop. **Why:** Each screen should say clearly what it is for, and private files should stay private on every system.
8. **29 Dec 2026 · v0.06.5 — macOS app signed as a whole bundle, and three fixes** — The macOS app (Apple Silicon and Intel) is now signed as a whole bundle, so a downloaded app no longer says it is damaged; because it is not notarized, macOS still asks you to confirm the first launch. The “Shared memory” template creates the organism with its name in the chosen language, Settings > Replica lists each paired computer once, and a pending replicated change shows the text of the rule or note. **Why:** A first launch on a Mac should not say the app is damaged, and the panel should show names and changes you can read.
9. **29 Dec 2026 · v0.06.4 — End-to-end encrypted replication** — Replication between your paired computers is now end-to-end encrypted: each snapshot is encrypted with X25519 and XChaCha20-Poly1305, then signed with Ed25519. Both computers must update to v0.06.4 and exchange the new pairing codes once. macOS and Linux have new icons. **Why:** The sync service only sees encrypted files, and only your paired computers can read the content.
10. **29 Dec 2026 · v0.06.3 — The 9xADN brand inside the app** — The left sidebar starts with the **9xADN** wordmark (**9x** in turquoise, **ADN** in ink). Primary buttons use the brand turquoise. The app icon is the turquoise **9x** on white, in the browser tab, the Windows .exe and the Windows tray. Template cards on first run and in **+ New organism** use the same organism images and colors as 9xadn.com. **Why:** The app and the website should look like the same product, 9xADN, from the first screen.
11. **29 Dec 2026 · v0.06.2 — Start from a template, including from the website** — The first time, **Home** asks **What do you want your organism to do?** and shows large template cards; one click creates the organism. A link from 9xadn.com opens the panel with a template pre-selected and shows a confirmation screen: nothing is created until you confirm. The old demo example notes are no longer added, and an update never deletes existing notes. Template rules are shown in plain language. **Why:** You can start from the result you want, and you confirm before any organism is created.
12. **29 Dec 2026 · v0.06.1 — A guided, practical panel** — A prominent **+ New organism** button in the left menu opens a guided picker with 7 templates, each explaining what it is for. Every view now explains what you are seeing, what you can do and why. **Memory** includes examples and explains **Protect** and **Previous versions**. **Exploration** guides you through 3 steps (this computer, Wi-Fi and a website) and shows which ports are open and which program opened them. **Your AIs** explains what each AI reads, its status and each reading limit, and **Settings** explains each card. **Why:** You should understand every screen and know what to do next, without having to guess.
13. **29 Dec 2026 · v0.06.0 — Integral Defense organism and local panel on port 18790** — New standalone **Integral Defense** `.9x` template, in English, Catalan and Spanish, with three read-only collectors for Windows, macOS and Linux: active AI apps and MCP servers, local AI ports (local-only or exposed to the local network) and outbound connections to AI APIs. Configuration checks look only at file metadata and never read secrets. Home and Exploration show the results as plain cards, and **Authorize this app** marks an app as approved in one click. The default local panel address moves from `127.0.0.1:8790` to `127.0.0.1:18790`. **Why:** You should see which AI apps, local AI ports and AI connections are on your own computer, while 9xADN only observes and changes nothing.
14. **28 Dec 2026 · v0.05.2 — Branded browser tab and a 4-step guided journey on Home** — The browser tab now shows the 9xADN favicon, and its title follows the current view, for example **9xADN · Home**. Home shows a numbered 4-step journey, **1 Organism → 2 Connected AI → 3 First exploration → 4 Replication**, with a progress bar, the real count of completed steps and the next step highlighted. The journey can be hidden and shown again from Settings. The main content is centred so wide screens keep a clearer hierarchy. **Why:** You should recognise 9xADN in the browser tab, and Home should show where you are in the journey and what to do next.
15. **28 Dec 2026 · v0.05.1 — Interface rebuilt from scratch, with a numbered 3-step onboarding** — The desktop panel was rebuilt from a blank page, with a calm, MITO-style layout and a clear visual hierarchy. The first-run onboarding shows the numbered steps **1 Organism · 2 Connect an AI · 3 First check** and a progress bar, one step per screen. The **EN · CA · ES** language switcher sits in the top-right header on every screen. Wi-Fi reviews and web audits are shown as human-readable cards, with no raw JSON, no `[EVIDENCE]` marker and no technical hash; the technical data stays folded under **View technical details**. Template rules in Memory follow the selected language, **Your AIs** is a dedicated view, and Settings is organised as 5 clear cards. **Why:** Someone opening 9xADN for the first time should see where they are and what to do next, and every result should be written in plain language.
16. **28 Dec 2026 · v0.05.0 — Guided 3-step onboarding and ultra-clean daily Home** — The first time you open 9xADN, a distraction-free guide shows one step per screen: your organism, a copyable MCP test prompt for Claude Desktop or Grok Build that shows **✓ Connected and read** when the assistant reads the memory, and the first exploration. The onboarding bar has an **EN · CA · ES** switcher, and the guide can be reopened from Settings. Daily Home uses a minimal sidebar of 4 items (**Home**, **Memory**, **Exploration** and **Settings**), one main action, **Explore now**, one approval card only when something is waiting for your decision, and recent memory as a flat list. On a fresh organism, **Explore now** opens Exploration instead of returning an error. **Why:** Someone opening 9xADN for the first time should understand what it is and what to do next, and the daily Home should show only what matters now.
17. **28 Dec 2026 · v0.04.9 — Workspaces, grouped left sidebar, and 10 closed anonymous usage events** — Workspaces group digital organisms by business, project or client, so their contexts stay separate. Existing organisms move into **Personal**. An empty workspace stays empty instead of showing an organism from another workspace, and creating an organism with an unknown workspace is rejected. The compact left sidebar puts the workspace and organism selectors at the top and groups the rest under **Organism** and **System**, and it fits 1280×720 without scrolling. Anonymous usage metrics use a closed list of 10 events and no installation identifier. Your own machines can be marked `channel: internal`, and the last event is kept locally in `last-telemetry.json`. **Why:** Separate contexts for each business, project or client should stay separate, the panel should stay readable at a glance, and you should be able to see which anonymous events were sent.
18. **28 Dec 2026 · v0.04.8 — Organism-first Home, visible version, Exploration and Replication in the sidebar, and upgrade handoff** — Home now opens on the active organism, with its state and one clear action, **Explore now** (or **Review pending approvals**). The sidebar footer always shows **9xADN v0.04.8**, and Exploration and Replication are top-level sidebar items. The note count comes from the organism’s real memory, and an assistant whose MCP path points to an older copy reads Needs reconnect with a single Reconnect button. When you open a newer 9xADN while an older copy is running, a local, token-authenticated handoff (`POST /api/relleu`, loopback only) lets it take over. On startup, an MCP configuration that still points to an old 9xADN binary is updated only if that command is a `xen-node` binary; a custom wrapper is left untouched. **Why:** You should see at a glance what your organism is doing and which version is running, without contradictory states or manual steps when you update.
19. **28 Dec 2026 · v0.04.7 — Scheduled exploration, read-only Wi-Fi and website checks, and replication between authorized devices** — An organism can run periodic exploration rounds, off by default and also stopped by Stop everything, and record what it finds as evidence. The read-only `wifi_posture` sensor checks the network this computer is connected to, DNS, VPN and the ports this computer itself is listening on, without scanning other devices. `web_launch_audit` checks a website you authorize against the 20-point pre-launch checklist. The new Digital Defense Explorer template is available in English, Catalan and Spanish. Replication through a folder you choose accepts only snapshots signed by devices you authorized, each signed with its own local Ed25519 key, and conflicts are resolved in the panel with Keep local or Accept replica. **Why:** An organism should be able to go out and check your authorized digital ecosystem, and move between your own devices, without applying changes you have not approved.
20. **27 Dec 2026 · v0.04.6 — Windows opens without a console, with a tray icon and one running copy** — The Windows .exe is a GUI program: opening it no longer shows a black console window. A tray icon offers Open 9xADN and Quit 9xADN. Only one copy runs at a time. First-run setup uses Start, Connect and First check. The Windows build is scanned with Microsoft Defender and has a GitHub build provenance attestation from run 52175110867. **Why:** A first open should look like a desktop app, and a second open should return to the same panel.
21. **27 Dec 2026 · v0.04.5 — Guided setup in three steps: Choose, Connect, Test** — A new installation now starts with a full-screen setup instead of the full panel: choose what to start with (SEO, GEO, Google Ads or Personal), connect Claude Desktop or Grok Build, and test with a prompt you copy. The test step turns green only when the AI has really read your rules. If an AI still points to a previous copy of 9xADN, Home offers Reconnect, and the sidebar uses clearer names. **Why:** On a first open, the panel did not say what to do or where to start.
22. **27 Dec 2026 · v0.04.4 — Native execution checks and actions that run only after approval** — Organisms can declare read-only `http_audit` checks and approved actions. Importing a template leaves those capabilities inactive until you activate them in the panel. A declared check can run with `9x_comprova_executa`; writing a protected note or exporting a file waits for your approval, with a diff or preview on the decision card. **Why:** A template should be able to say what to check and what to prepare, without giving an assistant permission to act until you decide.
23. **27 Dec 2026 · v0.04.3 — New panel, protected notes by default and sync of every organism** — New panel interface (Home, Memory, Assistants, Activity and Settings; the previous panel stays at `/tecnic`). Notes you create or edit are protected by default, Grok Build is recognised by its name, “Hide amounts” covers more ways of writing an amount, and notes of every organism reach your other paired computer. **Why:** The panel should tell you where you are and what to do next, what you write yourself should not be changed by an assistant, and working on two computers should not lose notes.
24. **26 Dec 2026 · v0.04.2 — Per-assistant minimum access (`acces_assistents`)** — Added per-assistant read filters (`core` tier, project allowlist, amount/email redaction) to `9x_memoria_llegeix` with Coverage Ledger counts. **Why:** Not every AI assistant needs to see every client email or agreed price.
25. **26 Dec 2026 · v0.04.1 — Five anonymous usage events enabled by default** — Added 5 closed-enum Umami Cloud counters (opt-out in 1 click or `DO_NOT_TRACK=1`) and updated the FAQ and privacy notice to state “by default”. **Why:** Shipping without knowing whether installs actually connect an assistant leaves product work blind, and honesty requires disclosing default-on behavior before download.
26. **26 Dec 2026 · v0.04.0 — Live Guardian and Sentinel checks** — Enabled real contradiction blocking (Project / Client Guardian) and secret-in-file blocking (Personal Sentinel) with declarative governance and Coverage Ledger logging. **Why:** Starter templates are more useful when their rules enforce real checks inside 9xADN rather than acting as passive notes.


## Shipped today

### v0.06.12

- **9xADN v0.06.12 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. The macOS app bundles and terminal binaries are signed with Apple Developer ID and notarized by Apple, and so are the macOS binaries inside the Claude Desktop bundle (.mcpb). The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 53277065085). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.12 · See all your organisms and create new ones step by step** The new Organisms view lists all your organisms with their status. You can create an organism from scratch or start from a template, preview its rules and choose which ones to include. Nothing is created until you confirm.

### v0.06.11

- **9xADN v0.06.11 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. The macOS app bundles and terminal binaries are signed with Apple Developer ID and notarized by Apple, and so are the macOS binaries inside the Claude Desktop bundle (.mcpb). The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 53205827318). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.11 · Name a new organism when you create it** You can name a new organism when creating it, and there are no more duplicate “Personal” organisms.

### v0.06.10

- **9xADN v0.06.10 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. The macOS app bundles and terminal binaries are signed with Apple Developer ID and notarized by Apple, and so are the macOS binaries inside the Claude Desktop bundle (.mcpb). The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 53102806668). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.10 · Clearer confirmation when your AI reads your organism** The message shown when your AI has read your organism now says “the rules and the notes”, and the Claude Desktop bundle carries the signed and notarized macOS binaries.

### v0.06.9

- **9xADN v0.06.9 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. Since 1 Jan 2027, the macOS app bundles and terminal binaries are signed with Apple Developer ID and notarized by Apple; the macOS binaries inside the Claude Desktop bundle (.mcpb) are not. The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 52987248545). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.9 · Automatic updates and clearer steps with your AI** The new version replaces the previous one automatically, the panel detects when your AI has read your organism, and copied questions come with clear instructions: paste and send.

### v0.06.8

- **9xADN v0.06.8 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. The macOS app bundles are signed as a whole (ad hoc) on GitHub macOS runners. The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 52961802826). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.8 · Desktop icon on Windows, macOS and Linux** A desktop icon on Windows, macOS and Linux, on by default, with a switch in Settings, removed on uninstall, and never touching a file of yours with the same name.

### v0.06.7

- **9xADN v0.06.7 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. The macOS app bundles are signed as a whole (ad hoc) on GitHub macOS runners. The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 52917219664). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.7 · Windows app and steps on every screen** An installed Windows app with a Start menu entry and its own window, steps on every screen, fewer false positives in the secret filter, and protection against accidental approvals and losing unsaved text.

### v0.06.6

- **9xADN v0.06.6 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), plus a Claude Desktop bundle (.mcpb), with published SHA-256 sums. The macOS app bundles are signed as a whole (ad hoc) on GitHub macOS runners. The Windows .exe is a GUI program built by GitHub Actions and has a GitHub build provenance attestation (run 52620840659). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.6 · Clearer panel and private Windows permissions** A labelled sync folder field, proposals only on their own organism, distinct defense templates, 10 events in the technical panel, private files for the current user only on Windows, and a Claude Desktop bundle.

### v0.06.5

- **9xADN v0.06.5 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The macOS app bundles are signed as a whole (ad hoc) on GitHub macOS runners. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52563138491). Tested on GitHub runners with macOS 15 (Apple Silicon and Intel) and Windows.
- **v0.06.5 · macOS app signed as a whole bundle, and three fixes** No more “damaged” message on a downloaded Mac app, the shared memory organism named in your language, one row per paired computer, and the text of a pending change.

### v0.06.4

- **9xADN v0.06.4 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52548207402).
- **v0.06.4 · End-to-end encrypted replication** Encrypted and signed replication between paired computers, and new macOS and Linux icons.

### v0.06.3

- **9xADN v0.06.3 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52537866488).
- **v0.06.3 · The 9xADN brand inside the app** 9xADN wordmark in the sidebar, brand turquoise on primary buttons, the turquoise 9x app icon, and template cards with the same organism images and colors as the website.

### v0.06.2

- **9xADN v0.06.2 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52503424761).
- **v0.06.2 · Start from a template, including from the website** Template cards on first run, activation links from the website with a confirmation screen, no new demo example notes and no deletion of existing notes, and template rules in plain language.

### v0.06.1

- **9xADN v0.06.1 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52487427653).
- **v0.06.1 · A guided, practical panel** Prominent + New organism button with a guided template picker, explanations in every view, examples in Memory, a 3-step guided Exploration with ports and the programs that opened them, and clearer explanations in Your AIs and Settings.

### v0.06.0

- **9xADN v0.06.0 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52474690459).
- **v0.06.0 · Integral Defense organism and local panel on port 18790** New Integral Defense .9x template in English, Catalan and Spanish, read-only collectors for active AI apps and MCP servers, local AI ports and outbound AI API connections, one-click Authorize this app, and the default local panel moved to 127.0.0.1:18790.

### v0.05.2

- **9xADN v0.05.2 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52370017184).
- **v0.05.2 · Branded browser tab and a 4-step guided journey on Home** 9xADN favicon and dynamic view titles in the browser tab, a numbered 4-step journey on Home with a progress bar and the next step highlighted, and a centred layout for wide screens.

### v0.05.1

- **9xADN v0.05.1 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52360340734).
- **v0.05.1 · Interface rebuilt from scratch, with a numbered 3-step onboarding** Numbered onboarding steps with a progress bar, language switcher in the top-right header, human-readable Wi-Fi and web audit cards with no raw JSON, template rules translated in Memory, a dedicated Your AIs view and Settings organised as 5 cards.

### v0.05.0

- **9xADN v0.05.0 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52350890103).
- **v0.05.0 · Guided 3-step onboarding and ultra-clean daily Home** Distraction-free onboarding with one step per screen, a copyable MCP test prompt, live read detection and an EN · CA · ES switcher. Minimal sidebar of 4 items, one approval card only when something is pending, recent memory as a flat list, and Explore now opening Exploration on a fresh organism.

### v0.04.9

- **9xADN v0.04.9 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52303205056).
- **v0.04.9 · Workspaces, grouped left sidebar, and 10 closed anonymous usage events** Workspaces keep organisms for each business, project or client apart, with existing organisms moved into Personal. Compact left sidebar with workspace and organism selectors and Organism and System groups, fitting 1280×720 without scrolling. Closed list of 10 anonymous usage events, no installation identifier, channel internal for your own machines, and a local last-telemetry.json copy.

### v0.04.8

- **9xADN v0.04.8 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is a GUI program built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52288015113).
- **v0.04.8 · Organism-first Home, visible version, top-level Exploration and Replication, and upgrade handoff** Home centred on the active organism with Explore now. 9xADN v0.04.8 always visible in the sidebar footer. Exploration and Replication as top-level sidebar items. Consistent note counts and assistant states. Local token-authenticated handoff from an older running copy, and safe MCP path self-heal that only rewrites xen-node binaries.

### v0.04.7

- **9xADN v0.04.7 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52253500483).
- **v0.04.7 · Scheduled exploration, wifi_posture, web_launch_audit and authorized-device replication** Periodic exploration rounds with stable change detection, off by default. Two new read-only sensors: wifi_posture (this computer only) and the 20-point web_launch_audit. Digital Defense Explorer template (EN/CA/ES). Replication of .9x organisms between authorized devices through a folder you choose, with Ed25519 signatures and human conflict resolution.

### v0.04.6

- **9xADN v0.04.6 for Windows, macOS and Linux** Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is built by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation (run 52175110867).
- **v0.04.6 · Windows GUI, tray icon, single instance and clearer first-run setup** Opening the Windows .exe no longer shows a black console window. A tray icon offers Open 9xADN and Quit 9xADN, and only one copy runs at a time. First-run setup is Start, Connect and First check. Level 2 templates still require v0.04.4.

### v0.04.5

- **9xADN v0.04.5 for Windows, macOS and Linux**Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is built and checked by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation.
- **v0.04.5 · Guided setup in three steps, Reconnect and a clearer sidebar**On a first start, or when earlier data was never used, the panel opens a full-screen setup: 1 Choose (SEO Technical Guardian, GEO Entity &amp; Authority, Google Ads Performance or Personal, with the real Level 2 templates and your domain), 2 Connect (Claude Desktop or Grok Build) and 3 Test (a prompt to copy; the step turns green only after the AI has really read your rules). If an AI still points to a previous copy of 9xADN, Home offers Reconnect. The sidebar uses clearer names (Rules and notes, Your AIs, Help) and fits a 1280×720 laptop screen. Settings has Repeat the setup.

### v0.04.4

- **9xADN v0.04.4 for Windows, macOS and Linux**Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is built and checked by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation.
- **v0.04.4 · Native execution checks, approved actions and Level 2 templates**An organism can declare read-only http_audit checks and approved actions (aplica_nota and exporta_artefacte). Importing a template never activates those capabilities: they stay inactive until you press Activate in the panel. A connected assistant can run a declared check with 9x_comprova_executa. Changes that write a protected note or export a CSV or JSON file run only after you approve them, and the decision card shows the diff or preview. Level 2 templates for SEO, GEO and Google Ads require v0.04.4.

### v0.04.3

- **9xADN v0.04.3 for Windows, macOS and Linux**Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums. The Windows .exe is built and checked by GitHub Actions, scanned with Microsoft Defender and has a GitHub build provenance attestation.
- **v0.04.3 · New panel, notes you write are protected, and sync of every organism**The panel has a new interface: Home, Memory, Assistants, Activity and Settings, in English, Catalan and Spanish; the previous panel stays at /tecnic, under Settings > Technical options. Notes you create or edit are protected (“read-only”) by default. Grok Build is recognised by its name, and an assistant counts as connected only after it has read the memory after being connected. “Hide amounts” now also covers amounts written as “12.400 euros”, “15 k€”, “12 400 €” and with Unicode spaces. Notes of every organism, not only the first one, now reach your other paired computer. A protected note edited on another computer is still not overwritten here.

### v0.04.2

- **9xADN v0.04.2 for Windows, macOS and Linux**Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums.
- **v0.04.2 · Per-assistant minimum access (scoped reads and redaction)**With acces_assistents in an organism’s governance, you can limit, for each assistant (Claude Desktop, Grok Build, other, or all), what 9x_memoria_llegeix returns: core memory only, and only the projects you allow. Amounts and email addresses can be hidden in the response. The files on disk are never changed, and each filtered read is recorded in the Coverage Ledger with counts only. Without acces_assistents, reads behave exactly as before.

### v0.04.1

- **9xADN v0.04.1 for Windows, macOS and Linux**Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums.
- **v0.04.1 · Anonymous usage metrics on by default (1-click opt-out)**Starting in v0.04.1, the desktop app can send anonymous usage metrics on by default (1-click opt-out) to Umami Cloud (app.9xadn.com): 5 basic events (app_start, app_organism_created, app_assistant_connected, app_sync_paired and app_template_exported) with the app version, operating system, architecture and closed-enum tags only, and zero personal data (never organism names, file paths, rules or memory content). They are on by default and can be turned off with the 1-click toggle at the top of Settings (EN / CA / ES) or by setting DO_NOT_TRACK=1 or XEN_TELEMETRIA=0.

### v0.04.0

- **9xADN v0.04.0 for Windows, macOS and Linux**Packages for Windows, macOS (Apple Silicon and Intel) and Linux (.deb and .tar.gz), with published SHA-256 sums.
- **v0.04.0 · Core and archive memory, consolidation, Coverage Ledger and live templates**Memory is split into core notes, returned by default, and archive notes, returned on search. Deterministic local consolidation proposes moving expired, duplicate or superseded entries to the archive and raising repeated rejections to a human rule; nothing changes until you apply or discard it in the panel. The Coverage Ledger records each harness decision with the rule that allowed or blocked it, and human-rule history is versioned. Organisms can carry declarative governance (allowed tools, evidence required). Project / Client Guardian blocks contradictions with recorded prices, costs, scope, deadlines or decisions, and Personal Sentinel blocks text files that contain a real secret and stops folder copies while it is paused or hibernated. Limit: governance and per-assistant minimum-access settings stay on the computer where you set them.

### v0.03.x

- **v0.03.0 · Digital organism creator and manager**From the panel you can create, switch, pause, resume, hibernate and delete personal digital organisms (.9x). Three starter templates are included: Multi-LLM Context, Project / Client Guardian and Personal Sentinel. You can export an organism as a free .9x template (name, mission, source template, human rules, optional governance rules and format metadata, never private notes, memory or history) and import a template in one click. Human rules can be edited only in the panel; assistants receive them through MCP as read-only. If the active organism is paused or hibernated, MCP refuses memory writes, reservations and action proposals. The existing shared memory stays in Multi-LLM Context. Sync across your own devices still covers only that initial organism.
- **v0.03.1 · Organism fixes**Human rules now reach assistants through MCP intact, even when they mention words such as “password” or “token”. The initial Multi-LLM Context organism starts with its two default rules, deleting it also removes its memory as the dialog says, MCP responses show the active organism and its state, the panel refreshes organisms, and a paused organism blocks intent release and sync.
- **v0.03.2 · Per-organism routing, bi-temporal memory, .9x packages and sync**Every MCP tool accepts an organism parameter, and reservations and rejections are kept per organism. Assistants receive your “Reconsider if…” condition back through MCP. You can edit an organism’s name, mission and optional traits. Memory is bi-temporal (valid_from, valid_until, superseded_by, as_of). An organism can be exported and imported as a full .9x package, alongside the clean free templates, and sync across your own devices was extended to all organisms, including their human rules and notes.

### Earlier

- **v0.2.4 · Visual panel**The panel shows the connected assistants around 9xADN on your computer; when an action is pending, the decision card appears above the diagram of your assistants.
- **v0.2.0 · 7 MCP tools**Status, shared memory (read and save), reservations (claim and release) and actions (propose and check status).
- **v0.2.0 · Shared .9x memory**What one assistant saves, another can read. Each entry records which assistant wrote it.
- **v0.2.0 · Reservations**An assistant reserves a resource before working on it so two of them don’t work on it at once.
- **v0.2.0 · Approval gate**Proposed actions wait for your approval in the panel; the assistant never approves them.
- **Close in v0.2.3 · Pause in v0.2.4 · Pause and clean shutdown**“Pause coordination” suspends coordination that goes through 9xADN, and “Close 9xADN” stops the program after confirmation.
- **v0.2.5 · Editable memory + “Read-only”**From the panel you can read, create, edit and delete the notes in the shared .9x memory, and mark notes as “Read-only”: assistants can read them, but not overwrite them.
- **v0.2.5 · 1-click MCP setup**Connect Claude Desktop or Grok Build from the panel, without editing JSON. It first saves a dated backup (.9xadn.bak) of the configuration and keeps your other servers.
- **v0.2.5 · Panel in CA · ES · EN**The 9xADN panel can be used in Catalan, Spanish and English with the language selector in the top bar.
- **v0.2.6 · 4-step guided onboarding**The first run walks you through shared memory: connect your first assistant, restart it, create your first shared note and check that it can be read.
- **v0.2.6 · Honest connection states and “Disconnect”**The panel tells apart “Not configured”, “Set up · awaiting verification” and “Connection verified”, based on real MCP activity. “Disconnect” removes only the 9xADN entry from the assistant’s configuration, keeping a backup.
- **v0.2.6 · Memory notebook with protected notes**Memory is presented as a day-to-day notebook, with “Note title”. You can mark a note with “Prevent assistants from changing this note”, and it gets the “Protected from AI edits” badge.
- **v0.2.6 · WCAG 2.2 AA contrast**Primary buttons and links with enough contrast for AA, and controls at least 44 px tall.
- **v0.2.6 · Hardened MCP activity log**The local log used to tell when a connection is verified only stores known clients (Claude, Grok Build or unknown) and known tools, with no arbitrary agent names.
- **v0.02.8 · Structured rules with exceptions**“New rule” in the shared memory saves a project, the rule and, if needed, an exception. It is stored as a normal note in a readable format, so Claude Desktop and Grok Build read the rule and its exception together. Existing notes and “Read-only” keep working.
- **v0.02.8 · Copy Markdown summary**One click copies the selected rules and notes as Markdown, without dates, paths or internal identifiers, to paste into ChatGPT web, Gemini web or send to a collaborator.
- **v0.02.8 · Strictly local usage counters**A discreet “Local usage” card counts active days, sessions, memory reads on a later day, verified assistants, saved notes and rules, and copied summaries. Stored only on your computer, never sent anywhere, and reset in one click.
- **v0.02.9 · Project boundary filter**9x_memoria_llegeix accepts an optional “projecte” filter, so an assistant can read only the notes and rules of one project; without it, it returns every entry as before. The panel adds a project filter bar above the shared memory. The filter is voluntary, not an access control.
- **v0.02.9 · “Reconsider if…” when rejecting**When you reject a proposal, you can add an optional one-line condition. Rejections are saved locally and listed in “Rejected & reconsider conditions”, and you can delete them.
- **v0.02.9 · “Why did this happen again?” local diagnostic**A deterministic check that runs only on your computer, with no external model and no network, compares your saved notes and rules with an assistant’s last memory read and gives one of five results with a next step.
- **v0.02.10 · Versioned memory with Before / Now and restore**9xADN automatically keeps a local history of each note or rule when it is edited or deleted. “History (N)” shows each earlier version with a Before / Now comparison, and “Restore this version” brings one back; the restore is saved too, so it can be undone. Deleted notes can be recovered in one click.
- **v0.02.10 · Automatic MCP lookup instructions**When an assistant connects, the MCP server sends the standard “instructions” field asking it to read your saved rules and exceptions before working on a project. It also offers the “consulta_criteris” prompt, and the panel has a “Copy assistant instruction” button for assistants that do not read instructions on their own.
- **v0.02.11 · UX and accessibility polish**The panel is fully translated in English, Catalan and Spanish, keyboard focus is visible on Approve and Reject, Reject works in one click (the optional “Reconsider if…” condition is under “Reject with condition…”), rule labels meet WCAG AA contrast and controls are at least 44 px tall. The Memory header keeps “+ New rule” and “Copy Markdown summary”, with the other actions in a “⋯” menu, and “Local usage” and “Rejected & reconsider conditions” move to Activity.
- **Website · Interactive demo on the home page**Three scenes with example data, in the browser, without installing anything.


## Next

3

- **Validation on real computers**Test v0.06.12 on real Windows and macOS machines, with two assistants (Claude Desktop and Grok Build) in a real shared-memory and approval case.
- **Validation with 5 people**Short sessions with people who use two or more AIs a day, to see where they get stuck: installation, MCP or value.
- **Visual guide to the warnings**Real screenshots of the SmartScreen (Windows) and Gatekeeper (macOS) warnings, to add a mini-guide to the download.

## Deliberately paused

2

- **Remote relay (server-beta)**Remote approval from your phone away from home is frozen until local use is validated.
- **Paid code signing**Windows: postponed until real recurring usage is proven, so Windows may warn you the first time. macOS: the downloads are signed with Apple Developer ID and notarized by Apple since 1 Jan 2027.

## What 9xADN doesn’t do

- It isn’t an antivirus or an operating-system lock: your approval only covers what your assistants propose through 9xADN.
- “Pause coordination” doesn’t close your assistants: it pauses coordination that goes through 9xADN.
- It doesn’t stop whatever you send to a remote assistant, such as Claude or ChatGPT, from reaching that provider as usual.
- It isn’t code-signed yet: it is a test version.

## What’s already real and what we want to validate

### Already shipped

- Shared memory between assistantsIn .9x files on your computer, with no mandatory cloud and, since v0.04.1, anonymous usage metrics on by default (1-click opt-out).
- You decide in the panelApprove, Reject or Pause, in one place.
- End-to-end encrypted and signed sync across your devicesThe data travels through a folder you already sync. Each paired computer encrypts what it shares end-to-end for your other paired computers and signs it (Ed25519). Only signed data from paired computers is accepted. The sync service only sees encrypted files. Data only, never executables. Only organisms that already exist on the other computer with the same ID are updated. Governance and per-assistant minimum-access settings stay on the computer where you set them.

### What we want to validate

- That it installs without frictionOn real Windows and macOS machines, with the system warnings.
- That shared memory is usefulBetween two AIs, in real day-to-day work.
- That the panel is understoodWho is working, who is waiting for permission and what they share, at a glance.
- That there is recurring usageBefore adding new features or paying for code signing.

[How 9xADN v0.06.12 works](https://9xadn.com/en/how-it-works/)
