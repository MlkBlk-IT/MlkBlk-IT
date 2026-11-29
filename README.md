<div align="center">

<img src="https://raw.githubusercontent.com/MlkBlk-IT/MlkBlk-IT/main/assets/mlkblk-banner-v5.svg" width="100%" alt="MLKBLK — AI infrastructure & agent-platform builder" />

<br/>

**AI Infrastructure & Agent-Platform builder · Montréal, Canada**<br/>
I build local-first AI systems — MCP servers, context engines, caches and routing planes —
and I document every result honestly: what is verified, what is experimental, what fails.

<a href="https://github.com/MlkBlk-IT?tab=repositories"><img src="https://img.shields.io/badge/open%20to-internships-34a853?style=for-the-badge&labelColor=0b1f4d" alt="open to internships" /></a> <img src="https://img.shields.io/badge/Montr%C3%A9al-QC-4285f4?style=for-the-badge&labelColor=0b1f4d" alt="Montréal, QC" /> <img src="https://img.shields.io/badge/CPU--only%20%C2%B7%200%20GPU-fbbc04?style=for-the-badge&labelColor=0b1f4d" alt="CPU-only, no GPU" /> <img src="https://img.shields.io/badge/100%25%20free--tier-34a853?style=for-the-badge&labelColor=0b1f4d" alt="100% free-tier" />

<br/>

<a href="https://github.com/MlkBlk-IT?tab=followers"><img src="https://img.shields.io/badge/followers-51-4285f4?style=flat-square&labelColor=0b1f4d" alt="followers" /></a> <a href="https://github.com/MlkBlk-IT?tab=repositories"><img src="https://img.shields.io/badge/public%20repos-14-2ea44f?style=flat-square&labelColor=0b1f4d" alt="14 public repos" /></a> <a href="https://github.com/MlkBlk-IT/icy-loom"><img src="https://img.shields.io/badge/MCP%20tools%20indexed-222-34a853?style=flat-square&labelColor=0b1f4d" alt="222 tools indexed" /></a> <a href="https://github.com/MlkBlk-IT/icy-loom"><img src="https://img.shields.io/badge/tests-251-4285f4?style=flat-square&labelColor=0b1f4d" alt="251 tests" /></a> <a href="https://github.com/MlkBlk-IT/kyrx"><img src="https://img.shields.io/badge/KYRX%20token%20saving-96.1%25-ea4335?style=flat-square&labelColor=0b1f4d" alt="96.1% token saving" /></a>

<br/>
<img src="https://komarev.com/ghpvc/?username=MlkBlk-IT&style=flat-square&color=4285f4&label=Visitor+count&labelColor=0b1f4d" alt="Visitor count" />

</div>

---

## Who I am

IT student at **EMICA** (Montréal), self-taught in AI infrastructure and systems security.
I do not just build chatbots — I build the **plumbing agents run on**: MCP gateways, context
engines, multi-provider caches, routing planes, observability and audit trails.

I work **local-first**: one CPU-only laptop (32 GB RAM, no GPU), 100% free-tier APIs.
Every limit is real, every number is measured, every claim is reproducible.

## What I build

| 🤖 AI infrastructure | 🧠 Context & orchestration | 🛡️ Security & systems |
|---|---|---|
| MCP server gateways with governed registries, roles, approvals and audit. | Context engines, state governors, prefix integrity, loop guards, token budgets. | Active Directory, firewall hardening, Hyper-V labs. |
| Multi-provider caching + routing with normalization and live metrics. | Agent-fleet coordination: handles instead of prose, deterministic reducers. | Every change documented and tested. |
| CPU-only caching, semantic search, vector dashboards. | Benchmarks with honest saving/latency numbers. | Malware/RE in isolated VMs (authorized labs only). |

## Domains of expertise

`MCP` · `AI infrastructure` · `agent platforms` · `context engineering` · `multi-provider caching & routing` · `local-first AI` · `AI security / governance` · `observability` · `LoRA fine-tuning (CPU)` · `packaging / releases (PyPI, npm)` · `documented benchmarks` · `Hyper-V & AD labs` · `Android`

## Featured projects

### 1. IcyLoom — MCP tool gateway *(the flagship)*
One MCP server, one SQLite file, one ledger that reports what it actually saved.
Governed tool registry, fail-closed relay (unknown tools denied by default), roles,
approvals, drift detection, schema-injection defense, live economy metric.
**222 tools indexed · 16 MCP servers · 21 MCP tools exposed · 251 tests (248 pass, 3 skip, 0 fail) · PyPI + npm**
→ [github.com/MlkBlk-IT/icy-loom](https://github.com/MlkBlk-IT/icy-loom)

### 2. KYRX — content-addressed coordination plane for LLM agent fleets
Agents exchange **handles, not prose**: artifacts named by `blake3(content)`, state computed
by deterministic reducers, the model called only on ambiguous steps.
Fail-closed auth, hash-chained audit trail, WASM sandbox.
**96.1% token saving vs a naive fleet · 0.62 ms p95 claim latency · 205 tests · strict mypy · reproducible `kyrx bench`**
→ [github.com/MlkBlk-IT/kyrx](https://github.com/MlkBlk-IT/kyrx)

### 3. Osiris — cache-aware context engine & state governor
Standard MCP server that makes agents cheaper and more reliable: reference pruning, adaptive
thresholds, loop credit, token calibration, honest `unverified` integrity.
**+71.48% net prompt savings @ 20k tokens · 6 MCP tools · 146 tests · PyPI + npm**
→ [github.com/MlkBlk-IT/osiris](https://github.com/MlkBlk-IT/osiris)

## Repository index

| Category | Repository | Scope |
|---|---|---|
| **MCP** | [icy-loom](https://github.com/MlkBlk-IT/icy-loom) | Governed MCP tool gateway — one server, one SQLite file, fail-closed relay. PyPI + npm. |
| **MCP** | [osiris](https://github.com/MlkBlk-IT/osiris) | Cache-aware context engine & state governor for AI agents. PyPI + npm. |
| **MCP** | [kyrx](https://github.com/MlkBlk-IT/kyrx) | Content-addressed coordination plane for LLM agent fleets. |
| **MCP** | [mcp-loom-mcp](https://github.com/MlkBlk-IT/mcp-loom-mcp) | Portable MCP context server (SQLite + FTS5, 17 tools). Early, v0.1.x. |
| **MCP** | [Mcp-QadGraph](https://github.com/MlkBlk-IT/Mcp-QadGraph) | Qdrant control plane — 3D similarity dashboard + read-only MCP server. |
| **Framework** | [icycache](https://github.com/MlkBlk-IT/icycache) | Universal LLM gateway with local cache, semantic anchors and multi-provider routing. |
| **App** | [smart-ram-booster](https://github.com/MlkBlk-IT/smart-ram-booster) | Windows 11 RAM optimizer — native C# engine + React Fluent UI. |
| **Lab** | [Lab-SRV1](https://github.com/MlkBlk-IT/Lab-SRV1) | Cybersecurity lab — Active Directory, firewall hardening, vulnerable target VM. |
| **Lab** | [Redmi-Note-10-HomeLab](https://github.com/MlkBlk-IT/Redmi-Note-10-HomeLab) | Android phone turned Linux server — kernel, netns, eBPF, zram. |
| **Lab** | [LoFT](https://github.com/MlkBlk-IT/LoFT) | CPU-only LoRA fine-tuning lab on Qwen3 / LFM3, reproducible benchmarks. |
| **Lab** | [OpenClaw](https://github.com/MlkBlk-IT/OpenClaw) | Hybrid local + cloud AI architecture methodology lab. |
| **Documentation** | [hermes-environment](https://github.com/MlkBlk-IT/hermes-environment) | Technical documentation of a CPU-only Hermes agent installation, verified from live config. |

## What's new — updated 2026-11-28

> ### 🚀 KYRX v0.4.0 — a visible coordination mode, a local dashboard and a system tray
> *Compute where it is deterministic, infer where it is ambiguous.*
> MCP server · CPU-first · **9/9 bench criteria** · **205 tests** · strict `mypy` (0 error)
> The `kyrx://economy` resource exposes the mode (`solo`/`fleet`) · `kyrx dashboard` · `kyrx tray`
> **96.1%** token saving vs a naive fleet · p95 claim latency **0.62 ms** · MIT
> **→ [github.com/MlkBlk-IT/kyrx](https://github.com/MlkBlk-IT/kyrx)** · [Release v0.4.0](https://github.com/MlkBlk-IT/kyrx/releases/tag/v0.4.0)

> ### 🚀 KYRX v0.3.0 — content-addressed coordination for agent fleets
> *Compute where it is deterministic, infer where it is ambiguous.*
> MCP server · CPU-first · **9/9 bench criteria** · **182 tests** · strict `mypy`
> **96.1%** token saving vs a naive fleet · p95 claim latency **0.62 ms** · MIT
> **→ [github.com/MlkBlk-IT/kyrx](https://github.com/MlkBlk-IT/kyrx)**

| Date | Project | What shipped |
|---|---|---|
| **2026-11-28** | **[KYRX](https://github.com/MlkBlk-IT/kyrx) v0.4.0** | The plane exposes its coordination mode (`solo`/`fleet`) to clients via `kyrx://economy`; local web dashboard (`kyrx dashboard`) and system tray (`kyrx tray`, extra `tray`); `mypy --strict` 0 error. **205 tests** · **96.1%** token saving. MIT. [Release](https://github.com/MlkBlk-IT/kyrx/releases/tag/v0.4.0) |
| **2026-11-28** | **Portfolio — security & privacy pass** | Full-history secret scan on every public repo (gitleaks 8.30.1, **0 findings**), git author identity moved to GitHub noreply, local network details redacted, GitHub secret scanning + push protection enabled, unified MLKBLK banner v5 across all repository READMEs. |
| **2026-11-22** | **[KYRX](https://github.com/MlkBlk-IT/kyrx) v0.3.0** | First public release — handles not prose, deterministic reducers, fail-closed auth, hash-chained audit, WASM sandbox. **96.1%** token saving · **0.62 ms** p95 · **182 tests**. MIT. [Release](https://github.com/MlkBlk-IT/kyrx/releases/tag/v0.3.0) |
| **2026-11-22** | **[IcyLoom](https://github.com/MlkBlk-IT/icy-loom) V2.3.0 — semantic cache** | New **L2 semantic cache**: same meaning, different words — local embeddings, SQLite storage, pure-stdlib cosine, CPU-only, off by default. Metering fixes, `tool_error` dedup, dashboard semantic metrics. [Release](https://github.com/MlkBlk-IT/icy-loom/releases/tag/v2.3.0) |
| **2026-11-06** | **[Osiris](https://github.com/MlkBlk-IT/osiris) v0.1.2** | Release hardening: npm OIDC publication verified, dashboard refuses non-loopback binds without a token, versioned transactional SQLite migrations, CI matrix Windows + Linux × Python 3.12/3.13. **146 tests.** [Release](https://github.com/MlkBlk-IT/osiris/releases/tag/v0.1.2) |
| **2026-11-06** | **[IcyLoom](https://github.com/MlkBlk-IT/icy-loom) V2.2.2 — PyPI + npm** | wheel + sdist on **PyPI** (trusted publishing, no stored token), CLI on **npm** with provenance. `pip install icyloom` · `npm install -g icyloom`. **248 passed, 3 skipped, 0 failed.** [Release](https://github.com/MlkBlk-IT/icy-loom/releases/tag/v2.2.2) |
| **2026-11-03** | **[IcyCache](https://github.com/MlkBlk-IT/icycache) v0.4.0** | Universal LLM gateway with a local cache — multilingual anchor engine covering **24 languages**, prompt normalization and multi-provider routing. [Release](https://github.com/MlkBlk-IT/icycache/releases/tag/v0.4.0) |

## By the numbers

| 🧰 Tools indexed | 🖥️ MCP servers | 🔌 MCP tools exposed | ✅ Tests (IcyLoom) | 🌍 Languages (IcyCache) |
|:---:|:---:|:---:|:---:|:---:|
| **222** | **16** | **21** | **251** | **24** |

IcyLoom V2: **222 tools indexed across 16 servers**, **21 tools exposed**, **251 tests collected**
(248 passed, 3 skipped, 0 failed — suite re-run locally, exit 0). Published on **PyPI** + **npm**.
Osiris: **+71.48%** net prompt savings at 20k tokens, 6 MCP tools, 146 tests.
KYRX: **96.1%** token saving vs a naive fleet, **0.62 ms** p95 claim latency, 205 tests (v0.4.0).

<sub>Profile counters checked on 2026-11-28 against the GitHub API: 51 followers · 14 public repositories.</sub>

## Skills

**Languages:** Python (`curl_cffi`, stdlib-first), PowerShell 7, JavaScript, SQLite/SQL, Kotlin, Bash
**AI/LLM:** MCP (server + gateway), context engineering, semantic caching, embeddings (Qwen3), LoRA fine-tuning (CPU), RAG, agent orchestration, routing & observability
**Infra/Systems:** Windows Server, Hyper-V, Active Directory, Linux/WSL2, networking, firewall hardening
**Delivery:** packaging (PyPI, npm), CI (GitHub Actions matrix), versioning, changelogs, reproducible benchmarks

## How I work

- Show what is **verified**, what is **experimental**, and what is still **unknown**.
- Keep credentials and private configuration out of source control.
- Prefer local, reversible and low-cost solutions.
- Build small, measure, document the result — no unverified claims.

## Interests

MCP ecosystem · context engineering · agent governance & AI safety · local-first compute ·
cost-aware routing · detection engineering · homelab infrastructure.

## Contact

Montréal, QC · French / English · **Open to internships and apprenticeships** (dev / infra / security).
Open a GitHub **issue or discussion** on any repo — that is the fastest channel.

<div align="center">

<sub>Original projects and documentation by <strong>Malik Belkacemi · MLKBLK-IT</strong> · © 2026</sub>

</div>
