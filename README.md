<div align="center">

<img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/mlkblk-banner-v8.svg" width="100%" alt="MLKBLK — AI Systems Architect · ACT-AI, Aurora, Smart RAM Booster & Hermes" />

<br/>

**IT Student · Hybrid AI Systems & Product Builder · Montréal, Canada**<br/>
Bridge between people, product vision, and AI engineering. Orchestrating local-first apps, agent infrastructure & security on one 32 GB CPU-only laptop (`$0` budget).

<p>
  <img src="https://img.shields.io/github/followers/MlkBlk-IT?style=for-the-badge&logo=github&label=Followers&labelColor=0b1f4d&color=4285f4" alt="Followers" />
  <a href="https://github.com/MlkBlk-IT/ACT-AI/releases"><img src="https://img.shields.io/badge/ACT--AI-v3.0.0--preview-eab308?style=for-the-badge&logo=windows&logoColor=white&labelColor=0b1f4d" alt="ACT-AI Free Preview" /></a>
  <a href="https://github.com/MlkBlk-IT/aurora-android"><img src="https://img.shields.io/badge/Aurora-v1.4.0--preview-6be04b?style=for-the-badge&logo=android&logoColor=white&labelColor=0b1f4d" alt="Aurora Android Preview" /></a>
  <a href="https://github.com/MlkBlk-IT/unified-agent-env"><img src="https://img.shields.io/badge/Unified_Agent_Env-Blueprint_Live-38bdf8?style=for-the-badge&labelColor=0b1f4d" alt="Unified Agent Environment Blueprint Live" /></a>
  <img src="https://img.shields.io/badge/Public_Repos-17-fbbc04?style=for-the-badge&logo=github&labelColor=0b1f4d" alt="17 public repos" />
  <a href="https://github.com/MlkBlk-IT?tab=repositories"><img src="https://img.shields.io/badge/Open_to_Internships-34a853?style=for-the-badge&labelColor=0b1f4d" alt="Open to internships" /></a>
  <img src="https://img.shields.io/badge/CPU_Only_%C2%B7_0_GPU-ea4335?style=for-the-badge&labelColor=0b1f4d" alt="CPU-only, 0 GPU" />
</p>

</div>

---

## Coming Soon — Unified AI Agent Environment

<p align="center">
  <a href="https://github.com/MlkBlk-IT/unified-agent-env">
    <img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/unified-mcp-announcement.svg" width="100%" alt="Coming Soon — Unified AI Agent Environment: Smart MCP Router, Unified Memory, and Consolidated MCP Ecosystem" />
  </a>
</p>

Running real workflows across multiple AI clients (`Claude`, `Codex`, `Hermes`, `Antigravity`, `OpenCode`) exposes two structural bottlenecks: **tool-schema bloat** (loading dozens of MCP servers burns tens of thousands of tokens and gigabytes of RAM) and **context amnesia** (every agent starts blind to what another agent just decided, edited, or locked).

I am actively building two new foundational pillars — and reworking my earlier standalone MCP projects around them into **one complete, local-first AI Agent Environment** (public release coming soon).

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>1. Smart MCP Router</h3>
      <p><b>Principle:</b> Collapse <i>N</i> static MCP servers into <b>one gateway with 4 frozen tools</b> (<code>mcp_discover</code>, <code>mcp_read</code>, <code>mcp_exec</code>, <code>mcp_status</code>) and a fixed ~2 KB <code>tools/list</code> that never mutates when servers change.</p>
      <ul>
        <li><b>Work Underway:</b> Lazy-start on first call, idle auto-shutdown, per-child &amp; host <b>RAM kill-switch</b>, circuit breaker, read/exec split (<code>auto</code> routing never auto-executes writes), env allowlists, tool-description hash pinning against tool poisoning, L1 result cache with paginated truncation, live dashboard, and zero third-party runtime dependencies.</li>
        <li><b>How It Helps AI:</b> Eliminates upfront schema token bloat, preserves provider prompt-cache prefixes across turns, caps RAM on CPU-only hardware, and enforces a deterministic safety boundary.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>2. Unified Memory</h3>
      <p><b>Principle:</b> Give every AI client one shared, inspectable memory &amp; coordination bus over MCP (<code>memory_recall</code>, <code>memory_remember</code>, <code>memory_handoff</code>, <code>memory_lock</code>, <code>memory_forget</code>) — zero GPU and zero external embedding server required.</p>
      <ul>
        <li><b>Work Underway:</b> Hybrid retrieval combining <b>SQLite FTS5</b> (exact keyword recall), <b>Qdrant + local CPU ONNX embeddings</b> (multilingual semantic search with automatic idle unload to keep RAM low), warm <b>Markdown state sync</b> (<code>ACTIVE_STATE.md</code>), deduplicated writes, structured cross-agent handoffs, TTL project locks, and a live local dashboard.</li>
        <li><b>How It Helps AI:</b> Ends context amnesia and repetitive re-prompting — one agent hands off verified decisions, bugfixes, files, and active locks so the next agent picks up seamlessly with minimal tokens.</li>
      </ul>
    </td>
  </tr>
</table>

### Reworking & Unifying Previous MCP Projects into One Complete Ecosystem

Instead of keeping fragmented standalone servers, I am reworking and consolidating the proven building blocks from my earlier MCP repositories together with **Smart MCP Router** and **Unified Memory** into **one cohesive, full-stack local AI agent environment**:

| Legacy MCP Project | Capability Consolidated into the Unified Environment |
|---|---|
| **[IcyLoom](https://github.com/MlkBlk-IT/icy-loom)** | Fail-closed tool governance, roles, approvals, and drift/injection defense |
| **[Osiris](https://github.com/MlkBlk-IT/osiris)** | Cache-aware context governor, reference pruning, and loop guard |
| **[IcyCache](https://github.com/MlkBlk-IT/icycache)** | Prompt normalization, multilingual anchors, and local cache recovery |
| **[KYRX](https://github.com/MlkBlk-IT/kyrx)** | Content-addressed handles and deterministic multi-agent fleet coordination |
| **[mcp-loom-mcp](https://github.com/MlkBlk-IT/mcp-loom-mcp)** | Portable SQLite + FTS5 local context storage patterns |
| **[Mcp-QadGraph](https://github.com/MlkBlk-IT/Mcp-QadGraph)** | Local vector-memory observability and inspection dashboard |

> **Pre-Release Blueprint Live:** Explore the full architecture, audited issues & unified solutions across all 8 MCP repos, design theory, 4-phase roadmap, and triangulated `/deep-research` paper dossier in **[MlkBlk-IT/unified-agent-env](https://github.com/MlkBlk-IT/unified-agent-env)**. Follow this profile for the upcoming v1.0 release and benchmarks.

---

## Just Shipped — ACT-AI `v3.0.0` Free Preview (Windows x64)

<p align="center">
  <a href="https://github.com/MlkBlk-IT/ACT-AI">
    <img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/act-ai-announcement.svg" width="100%" alt="ACT-AI v3.0.0 Free Preview — Click to download" />
  </a>
</p>

Running local AI today means jumping between 15 news tabs, Hugging Face, Ollama, LM Studio, VRAM calculators, and unverified weight files. I built **[ACT-AI](https://github.com/MlkBlk-IT/ACT-AI)** to collapse all of that into a single local-first Windows desktop app — **zero ads, zero cloud account, zero API keys required.**

- **5-Point Daily AI Brief & Global Wire:** `140+` primary sources across 6 continents, local SQLite FTS5 index, 27 languages (including Tamazight `ber` / `ber-Latn`, opt-in translation).
- **Unified Model Hub & Real Hardware Fit:** `5,890+` open-weights + cloud APIs compared against your actual RAM/VRAM/MoE limits, with direct multi-runtime downloads (`LM Studio`, `Ollama`, `Jan`, `llama.cpp`, `vLLM`, `Unsloth`).
- **Supply-Chain Security (`Grade A–F`):** Flags unsafe pickle files (`.bin`/`.pt`/`.ckpt`), inspects Jinja `chat_template` payloads, checks SHA-256 digests, and encrypts optional tokens via Windows DPAPI.
- **Native Local MCP Server (`ACT-AI.exe --mcp`):** Plug Claude Code, Cursor, Antigravity, or Codex straight into your local verified AI index without burning web-search credits.

> **Try it now:** The **[30-Day Evaluation Preview](https://github.com/MlkBlk-IT/ACT-AI/releases)** (time-limited trial, build expires `2027-01-01` UTC) is live on GitHub Releases — `SHA-256` verified, outbound domain manifest published, and network auditing (Wireshark/Procmon) explicitly permitted in `LICENSE`. Preview screenshots are front and center; Full Edition modules are in Roadmap. **[Download the preview](https://github.com/MlkBlk-IT/ACT-AI/releases)** and open an issue with your feedback.

---

## Just Shipped — Aurora `v1.4.0` Preview (Native Android for Hermes Agent)

<p align="center">
  <a href="https://github.com/MlkBlk-IT/aurora-android">
    <img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/aurora-announcement.svg" width="100%" alt="Aurora v1.4.0 Preview — Native Android client for Hermes Agent" />
  </a>
</p>

**[Aurora](https://github.com/MlkBlk-IT/aurora-android)** is the first native Android client built from scratch for **Hermes Agent** (**Kotlin 2.1 + Jetpack Compose**, Android `12–16`, verified on Redmi Note 14 / API 36) — designed with an **iOS Premium Glass** interface (Light & Dark) and a **100% self-hosted, zero third-party** architecture.

- **Native SSE Console & Inline Security Guards:** Real-time token streaming, rotation-safe `ChatViewModel` (`30 fps` UI throttling), live model + thinking pickers, context gauge, and inline `Allow once / Session / Deny` command approval cards.
- **Built for Daily Mobile Workflows:** Pure-Kotlin Markdown renderer + copyable code blocks, on-device Android **Voice & TTS**, **Share-to-Aurora** (`ACTION_SEND` from any app), customizable **Prompt Shortcuts**, and an **Interactive Offline Demo Mode**.
- **Security & Sovereignty:** Hardware Android Keystore (`EncryptedSharedPreferences`), deep-link confirmation guard, loopback-only cleartext, and self-hosted blind Go WebSocket relay (`AES-256-GCM` E2E, Phase 2).

<p align="center">
  <a href="https://github.com/MlkBlk-IT/aurora-android"><img src="https://raw.githubusercontent.com/MlkBlk-IT/aurora-android/main/screenshots/home-light.png" width="180" alt="Aurora Home Light" /></a>
  &nbsp;
  <a href="https://github.com/MlkBlk-IT/aurora-android"><img src="https://raw.githubusercontent.com/MlkBlk-IT/aurora-android/main/screenshots/home-dark.png" width="180" alt="Aurora Home Dark" /></a>
  &nbsp;
  <a href="https://github.com/MlkBlk-IT/aurora-android"><img src="https://raw.githubusercontent.com/MlkBlk-IT/aurora-android/main/screenshots/chat-markdown-dark.png" width="180" alt="Aurora Console Markdown" /></a>
  &nbsp;
  <a href="https://github.com/MlkBlk-IT/aurora-android"><img src="https://raw.githubusercontent.com/MlkBlk-IT/aurora-android/main/screenshots/tools-dark.png" width="180" alt="Aurora Tools" /></a>
</p>

---

## About

I'm Malik Belkacemi, an IT student at EMICA in Montréal. I'm **completely transparent** about how I work: I don't pretend to be a traditional software developer who writes every line of code by hand. Instead, I bring a **hybrid profile built for where tech is going** — combining **systems thinking, product sense, clear human communication, and hands-on AI orchestration**.

My strength is sitting at the bridge between **people, product, and technology**: listening, understanding what actually matters to users, designing how systems and security boundaries fit together, directing AI coding agents to execute, and refusing to ship anything until it's verified by real tests or runtime measurements. Everything on this profile was scoped, tested, and shipped on a single 32 GB Dell Latitude 5420 (`0 GPU`, `$0` budget).

I love learning, I own what I don't know yet, and people trust me to get things done without ego. I'm looking for an internship or junior opportunity in **AI product & systems, technical orchestration, solutions architecture, infrastructure, or security** — inside a team where I can learn from experienced builders while helping turn ambitious ideas into shipped products.

<details>
<summary><b>Version française</b></summary>

Je m'appelle Malik Belkacemi, étudiant en informatique à l'EMICA (Montréal). Je suis **totalement transparent** sur ma façon de travailler : je ne prétends pas être un développeur traditionnel qui sait tout coder à la main. J'apporte un **profil hybride tourné vers le futur** — à la croisée de la **vision système, du produit, de la communication humaine et de l'orchestration d'agents IA**.

Ma force, c'est de faire le pont entre **les gens, le produit et la technique** : savoir parler aux humains, comprendre le vrai besoin, concevoir l'architecture et les limites de sécurité, piloter des agents IA pour exécuter vite, et vérifier chaque résultat par des tests réels avant de publier. Tout ici a été bâti et mesuré sur un seul laptop 32 Go sans GPU (`0 $` de budget).

J'aime apprendre, je suis honnête sur ce que je maîtrise ou non, et on peut compter sur moi. Je cherche un stage ou un premier rôle en **produit & systèmes IA, orchestration technique, architecture solutions, infrastructure ou sécurité** dans une équipe où je peux grandir tout en livrant du concret.

</details>

---

## Flagship Systems

Every number below comes from measured test suites or runtime benchmarks in its respective repository.

| System | Role | Measured Proof | Distribution |
|---|---|---|---|
| **[ACT-AI](https://github.com/MlkBlk-IT/ACT-AI)** | Local-first Windows desktop AI supply-chain auditor (`A–F`), native MCP server (`--mcp`), model hub & global AI wire | **140+** sources · **5,890+** open-weights · **17/17** tests · **~153 MB** engine (`250–400 MB` w/ WebView2) | Proprietary · [v3.0.0-preview](https://github.com/MlkBlk-IT/ACT-AI/releases) |
| **[Aurora](https://github.com/MlkBlk-IT/aurora-android)** | Native Android command center for Hermes Agent (Kotlin + Compose, iOS Premium Glass Light/Dark, SSE, inline approvals, Markdown, Voice/TTS, self-hosted E2E) | **28** Kotlin modules · **12/12** unit tests · **0** `!!` · Verified on **Android 16** (Redmi Note 14) | Proprietary · [v1.4.0-preview](https://github.com/MlkBlk-IT/aurora-android) |
| **[Smart RAM Booster](https://github.com/MlkBlk-IT/smart-ram-booster)** | Dependency-aware Windows 11 RAM optimizer (C# Win32 parent/child tree, I/O + TCP guard, `SeProfileSingleProcessPrivilege` Standby purge, mandatory preview, CSPRNG token, `0` file deletions) | **NTSTATUS `0x00000000`** · **98 ms** soft clean · **381 KB** offline UI · `tsc` / `gitleaks` 0 errors | Windows 11 · [v2.0.0](https://github.com/MlkBlk-IT/smart-ram-booster/commit/fe6ada8) |
| **[KYRX](https://github.com/MlkBlk-IT/kyrx)** | Content-addressed coordination plane for LLM agent fleets (handles over prose, deterministic reducers, hash-chained audit, WASM sandbox) | **96.1%** token reduction · **0.62 ms** p95 · **205** tests · `mypy --strict` 0 errors | MIT · [v0.4.0](https://github.com/MlkBlk-IT/kyrx/releases/tag/v0.4.0) |
| **[IcyLoom](https://github.com/MlkBlk-IT/icy-loom)** | Fail-closed MCP tool gateway (single SQLite file, roles, approvals, drift detection, FTS5 codegraph indexer, optional L2 semantic cache) | **222** tools · **16** servers · **251** tests passed | [PyPI](https://pypi.org/project/icyloom/) · [v2.4.0](https://github.com/MlkBlk-IT/icy-loom/releases) |
| **[Osiris](https://github.com/MlkBlk-IT/osiris)** | Cache-aware context engine & state governor (reference pruning, loop credit, honest `unverified` integrity, task orchestrator, tech-debt ledger) | **+71.48%** net savings @ 20k · **146** tests · `ruff` 0 errors | MIT · [v0.2.0](https://github.com/MlkBlk-IT/osiris/releases) |
| **[IcyCache](https://github.com/MlkBlk-IT/icycache)** | Universal LLM gateway with local prompt-normalized cache, 24-language anchor engine, and zlib CCR recovery | **20,000 → 44 bytes** CCR roundtrip verified | MIT · [v0.6.0](https://github.com/MlkBlk-IT/icycache/releases) |
| **[hermes-environment](https://github.com/MlkBlk-IT/hermes-environment)** | Live, empirically verified technical record of my daily CPU-only Hermes Agent (`v0.23.6`, `config.yaml` v56) runtime | **624** sessions · **851.7M** (+**1.06B** cache) · **63** fallbacks · **6/79** MCP active | CC-BY-4.0 / MIT |

<p align="center">
  <a href="https://github.com/MlkBlk-IT/ACT-AI/releases"><img src="https://img.shields.io/badge/ACT--AI-v3.0.0--preview-eab308?style=flat-square&labelColor=0b1f4d" alt="ACT-AI release" /></a>
  <a href="https://github.com/MlkBlk-IT/ACT-AI/releases"><img src="https://img.shields.io/github/downloads/MlkBlk-IT/ACT-AI/total?style=flat-square&label=ACT-AI+DL&labelColor=0b1f4d&color=34a853" alt="ACT-AI downloads" /></a>
  <a href="https://github.com/MlkBlk-IT/aurora-android"><img src="https://img.shields.io/badge/Aurora-v1.4.0--preview-6be04b?style=flat-square&labelColor=0b1f4d" alt="Aurora preview" /></a>
  <a href="https://github.com/MlkBlk-IT/smart-ram-booster"><img src="https://img.shields.io/badge/Smart_RAM_Booster-v2.0.0-4285f4?style=flat-square&labelColor=0b1f4d" alt="Smart RAM Booster v2.0.0" /></a>
  <a href="https://github.com/MlkBlk-IT/hermes-environment"><img src="https://img.shields.io/badge/Hermes-v0.23.6-17A398?style=flat-square&labelColor=0b1f4d" alt="Hermes v0.23.6" /></a>
  <a href="https://github.com/MlkBlk-IT/kyrx/releases"><img src="https://img.shields.io/github/v/release/MlkBlk-IT/kyrx?style=flat-square&label=KYRX&labelColor=0b1f4d&color=4285f4" alt="KYRX release" /></a>
  <a href="https://github.com/MlkBlk-IT/kyrx/releases"><img src="https://img.shields.io/github/downloads/MlkBlk-IT/kyrx/total?style=flat-square&label=DL&labelColor=0b1f4d&color=34a853" alt="KYRX downloads" /></a>
  <a href="https://github.com/MlkBlk-IT/icy-loom/releases"><img src="https://img.shields.io/github/v/release/MlkBlk-IT/icy-loom?style=flat-square&label=IcyLoom&labelColor=0b1f4d&color=4285f4" alt="IcyLoom release" /></a>
  <a href="https://github.com/MlkBlk-IT/icy-loom/releases"><img src="https://img.shields.io/github/downloads/MlkBlk-IT/icy-loom/total?style=flat-square&label=DL&labelColor=0b1f4d&color=34a853" alt="IcyLoom downloads" /></a>
  <a href="https://github.com/MlkBlk-IT/osiris/releases"><img src="https://img.shields.io/github/v/release/MlkBlk-IT/osiris?style=flat-square&label=Osiris&labelColor=0b1f4d&color=4285f4" alt="Osiris release" /></a>
  <a href="https://github.com/MlkBlk-IT/osiris/releases"><img src="https://img.shields.io/github/downloads/MlkBlk-IT/osiris/total?style=flat-square&label=DL&labelColor=0b1f4d&color=34a853" alt="Osiris downloads" /></a>
  <a href="https://github.com/MlkBlk-IT/icycache/releases"><img src="https://img.shields.io/github/v/release/MlkBlk-IT/icycache?style=flat-square&label=IcyCache&labelColor=0b1f4d&color=4285f4" alt="IcyCache release" /></a>
  <a href="https://github.com/MlkBlk-IT/icycache/releases"><img src="https://img.shields.io/github/downloads/MlkBlk-IT/icycache/total?style=flat-square&label=DL&labelColor=0b1f4d&color=34a853" alt="IcyCache downloads" /></a>
  <a href="https://github.com/MlkBlk-IT/mcp-loom-mcp/releases"><img src="https://img.shields.io/github/downloads/MlkBlk-IT/mcp-loom-mcp/total?style=flat-square&label=Loom+DL&labelColor=0b1f4d&color=34a853" alt="mcp-loom-mcp downloads" /></a>
  <a href="https://pypi.org/project/icyloom/"><img src="https://img.shields.io/pypi/v/icyloom?style=flat-square&logo=pypi&logoColor=white&label=PyPI&labelColor=0b1f4d&color=fbbc04" alt="icyloom on PyPI" /></a>
  <a href="https://www.npmjs.com/package/icyloom"><img src="https://img.shields.io/npm/v/icyloom?style=flat-square&logo=npm&logoColor=white&label=npm&labelColor=0b1f4d&color=ea4335" alt="icyloom on npm" /></a>
</p>

---

## Ecosystem Map

<p align="center">
  <img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/projects-map-v4.svg" width="100%" alt="MLKBLK-IT repository topology map v4" />
</p>

| Domain | Repositories |
|---|---|
| **Products & Native Apps** | **[ACT-AI](https://github.com/MlkBlk-IT/ACT-AI)** · **[aurora-android](https://github.com/MlkBlk-IT/aurora-android)** · **[smart-ram-booster](https://github.com/MlkBlk-IT/smart-ram-booster)** · [icycache](https://github.com/MlkBlk-IT/icycache) |
| **MCP & Agent Infrastructure** | [kyrx](https://github.com/MlkBlk-IT/kyrx) · [icy-loom](https://github.com/MlkBlk-IT/icy-loom) · [osiris](https://github.com/MlkBlk-IT/osiris) · [mcp-loom-mcp](https://github.com/MlkBlk-IT/mcp-loom-mcp) · [Mcp-QadGraph](https://github.com/MlkBlk-IT/Mcp-QadGraph) *(being reworked & unified with Smart MCP Router + Unified Memory — coming soon)* |
| **Security & AI Labs** | [Lab-SRV1](https://github.com/MlkBlk-IT/Lab-SRV1) · [Redmi-Note-10-HomeLab](https://github.com/MlkBlk-IT/Redmi-Note-10-HomeLab) · [LoFT](https://github.com/MlkBlk-IT/LoFT) · [OpenClaw](https://github.com/MlkBlk-IT/OpenClaw) |
| **Runtime Documentation** | [hermes-environment](https://github.com/MlkBlk-IT/hermes-environment) |

---

## Recent Engineering Log

- **2026-12-17** · **Upcoming Announcement — Unified AI Agent Environment**: shared roadmap for **Smart MCP Router** (4 frozen tools, lazy-start, RAM kill-switch, read/exec split, hash pinning, zero deps) + **Unified Memory** (shared multi-agent MCP bus: SQLite FTS5 + Qdrant local CPU ONNX with idle unload + `ACTIVE_STATE.md` sync, handoffs & TTL locks), alongside the upcoming consolidation of [IcyLoom](https://github.com/MlkBlk-IT/icy-loom), [Osiris](https://github.com/MlkBlk-IT/osiris), [IcyCache](https://github.com/MlkBlk-IT/icycache), [KYRX](https://github.com/MlkBlk-IT/kyrx), [mcp-loom-mcp](https://github.com/MlkBlk-IT/mcp-loom-mcp), and [Mcp-QadGraph](https://github.com/MlkBlk-IT/Mcp-QadGraph) into one unified local-first environment.
- **2026-12-06** · **[hermes-environment](https://github.com/MlkBlk-IT/hermes-environment) & Portfolio Sync**: upgraded live runtime record to **Hermes `v0.23.6`** (`config.yaml` v56 slimmed `-37%` to `3,226` lines, `0` warnings), switched default & delegation routing to OmniRoute `hermes-verified-free` (`131k` ctx, resolving 3 cron 24k-ctx failures), restored Qdrant `hermes_qwen3_memory` (`2560d` EUCLID), pruned active MCP to `6/79` (`+nous-portal`), added R0 ZERO-LIE protocol + `docs/10` & `Annex D` audit addenda (`624` sessions, `851.7M` non-cache + `1.064B` cache-read tokens) [`09f5e64`](https://github.com/MlkBlk-IT/hermes-environment/commit/09f5e64), and unified live `Page Views` + `Downloads` telemetry badges across all repositories.
- **2026-12-06** · **[Smart RAM Booster](https://github.com/MlkBlk-IT/smart-ram-booster)**: shipped `v2.0.0` native C# engine rewrite — Win32 parent/child process-tree protection (`CreateToolhelp32Snapshot`, `GetForegroundWindow`, `GetProcessIoCounters`, `GetExtendedTcpTable`), verified `SeProfileSingleProcessPrivilege` Standby purge (`NTSTATUS 0x00000000` in `98 ms`), mandatory preview + `2.5 s` stabilization delta, CSPRNG session-token CSRF hardening (`401/403/405` verified), System Tray lifecycle, `0` file deletions, and `381 KB` offline single-file React UI (`tsc --noEmit` 0 errors, `gitleaks` 0 findings). [`fe6ada8`](https://github.com/MlkBlk-IT/smart-ram-booster/commit/fe6ada8)
- **2026-12-02** · **[Aurora](https://github.com/MlkBlk-IT/aurora-android)**: shipped `v1.4.0-preview` public showcase — native Android client for Hermes Agent (`28` Kotlin + Jetpack Compose modules, `12/12` unit tests, `0` unsafe `!!`, iOS Premium Glass Light/Dark, `ChatViewModel`, rich Markdown, on-device Voice/TTS, inline approvals, Share-to-Aurora, Interactive Demo Mode; verified on physical Redmi Note 14 / Android 16).
- **2026-12-02** · **[ACT-AI](https://github.com/MlkBlk-IT/ACT-AI)**: published `v3.0.0-preview` (30-day Windows x64 Free Preview binary compiled with Nuitka native C core + sealed in-memory frontend, `SHA-256` verified, read-only `ACT-AI.exe --mcp`, `140+` global feeds, hardware-aware model hub, supply-chain `A–F` trust scoring).
- **2026-12-02** · **[hermes-environment](https://github.com/MlkBlk-IT/hermes-environment)**: upgraded live runtime record to Hermes `v0.23.5` (`config.yaml` v54, 4,734 lines). Retired external proxy/context middleware in favor of native `prompt_caching` (`1h`), `micro_compact`, and `84` fallback routes; pruned active MCP footprint (`78 → 8` active); expanded cron to `11` jobs (`584` sessions, `838.9M` tokens). [`308f645`](https://github.com/MlkBlk-IT/hermes-environment/commit/308f645)
- **2026-11-30** · **[KYRX](https://github.com/MlkBlk-IT/kyrx)**: executed `doom.wasm` inside the WASM sandbox under real fuel/memory quotas ([`46fba47`](https://github.com/MlkBlk-IT/kyrx/commit/46fba47)), verified the `D13` dependency floor ([`f2f4bf3`](https://github.com/MlkBlk-IT/kyrx/commit/f2f4bf3)), and added CLI + router tests with injected `httpx` transport ([`90cbba0`](https://github.com/MlkBlk-IT/kyrx/commit/90cbba0)).
- **2026-11-29** · **CI & Measurements**: fixed `38` `ruff` errors to `0` in [Osiris](https://github.com/MlkBlk-IT/osiris/commit/1a6fcd7) (`146` tests passing), re-measured [IcyLoom](https://github.com/MlkBlk-IT/icy-loom/commit/c397d1a) at `222` tools / `16` servers / `251` passed, and fixed conditional npm publish steps in [IcyCache](https://github.com/MlkBlk-IT/icycache/commit/5620dc6).
- **2026-11-29** · **Feature Releases**: shipped IcyLoom `v2.4.0` (FTS5 codegraph indexer + multi-agent MCP installer), IcyCache `v0.6.0` (zlib CCR recovery), and Osiris `v0.2.0` (poteto orchestrator, cavemem, tech-debt ledger).
- **2026-11-28** · **Security Hygiene**: ran full-history `gitleaks 8.30.1` scans across every public repository (`0` findings), migrated git author history to GitHub noreply, and enabled secret scanning + push protection.

<details>
<summary><b>Earlier release history</b></summary>

| Date | Project | Summary |
|---|---|---|
| **2026-11-28** | **[KYRX](https://github.com/MlkBlk-IT/kyrx) v0.4.0** | `kyrx://economy` solo/fleet exposure, local web dashboard, system tray, `mypy --strict` 0 errors, 205 tests. |
| **2026-11-22** | **[KYRX](https://github.com/MlkBlk-IT/kyrx) v0.3.0** | First public release: content-addressed handles, deterministic reducers, fail-closed auth, WASM sandbox. |
| **2026-11-22** | **[IcyLoom](https://github.com/MlkBlk-IT/icy-loom) v2.3.0** | Optional L2 semantic cache (local embeddings, pure-stdlib cosine, CPU-only, off by default). |
| **2026-11-06** | **[Osiris](https://github.com/MlkBlk-IT/osiris) v0.1.2** | Transactional SQLite migrations, non-loopback bind auth guard, Windows + Linux CI matrix. |
| **2026-11-06** | **[IcyLoom](https://github.com/MlkBlk-IT/icy-loom) v2.2.2** | Trusted PyPI publishing + npm CLI with provenance. |
| **2026-11-03** | **[IcyCache](https://github.com/MlkBlk-IT/icycache) v0.4.0** | Multilingual anchor engine (24 languages), prompt normalization, multi-provider routing. |

</details>

---

## Technical Stack

| Area | Tools & Focus |
|---|---|
| **Languages** | Python (stdlib-first, `curl_cffi`, FastAPI, SQLite/FTS5, Nuitka native C), Kotlin (Jetpack Compose, Coroutines/StateFlow, OkHttp SSE), Go, C# (Win32 `psapi`/`ntdll`), PowerShell 7, TypeScript/JS, Bash |
| **AI & Agents** | Desktop & mobile local-AI systems (`ACT-AI`, `Aurora`), MCP server architecture, context compression, prompt caching, semantic search (Qdrant + Qwen3 embeddings), CPU-only LoRA fine-tuning (PyTorch/PEFT), multi-provider fallback routing |
| **Security & Infra** | AI supply-chain auditing (pickle/Jinja/SHA-256), Windows DPAPI & Android Hardware Keystore, E2E AES-256-GCM relays, Active Directory, Windows Server 2025, Hyper-V, firewall hardening, detection engineering, Linux/WSL2 |
| **Delivery** | Native x64 binaries (Nuitka), PyPI & npm packaging, GitHub Actions CI matrices, reproducible benchmarks, strict typing (`mypy --strict`, `ruff`) |

---

## GitHub Activity

<p align="center">
  <img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/github-metrics.svg" width="100%" alt="MlkBlk-IT Live GitHub Telemetry (auto-updated every 6h via GitHub Actions)" />
</p>

---

## Contact

Montréal, QC · French & English · Open to internships and junior roles in **AI product & systems, technical orchestration, solutions architecture, infrastructure, or security**.  
I enjoy talking with people — whether you're a recruiter, founder, or engineer, feel free to reach out by opening an issue or discussion on **[ACT-AI](https://github.com/MlkBlk-IT/ACT-AI/issues)** or **[Aurora](https://github.com/MlkBlk-IT/aurora-android/issues)**.

<div align="center">
  <img src="https://komarev.com/ghpvc/?username=MlkBlk-IT&style=for-the-badge&color=4285f4&label=PROFILE+VIEWS&labelColor=0b1f4d" alt="Profile views" />
</div>

---

<sub>Designed & orchestrated by **Malik Belkacemi ([MlkBlk-IT](https://github.com/MlkBlk-IT))** — IT student & hybrid AI systems/product builder in Montréal (CPU-only, `$0` budget, AI-assisted & runtime-verified).</sub>
