<div align="center">

**Malik Belkacemi** — IT student (EMICA, Montréal) · Building local-first AI systems & products · Open to internships

</div>

---

## What I'm working on

| Project | What it does | Status |
|---------|--------------|--------|
| [ACT-AI](https://github.com/MlkBlk-IT/ACT-AI) | Windows desktop app: model hub, supply-chain audit (A–F), native MCP server, global AI feed aggregator | v3.0.0 preview (30-day trial) |
| [Aurora](https://github.com/MlkBlk-IT/aurora-android) | Native Android client for Hermes Agent (Kotlin + Compose, SSE, inline approvals, Markdown, Voice/TTS) | v1.4.0 preview |
| [Smart RAM Booster](https://github.com/MlkBlk-IT/smart-ram-booster) | Windows 11 RAM optimizer (C# Win32, process-tree protection, standby purge, zero file deletions) | v2.0.0 |
| [LoFT](https://github.com/MlkBlk-IT/LoFT) | CPU-only LoRA fine-tuning lab (Qwen3 / LFM3, dataset repair, TIES merge, hallucination tests) | Active |
| [Lab-SRV1](https://github.com/MlkBlk-IT/Lab-SRV1) | Cybersecurity lab: AD, firewall hardening, vulnerable target VM | Active |

---

## Infrastructure & MCP

| Project | Role | Key metric |
|---------|------|------------|
| [kyrx](https://github.com/MlkBlk-IT/kyrx) | Coordination plane for agent fleets (handles, deterministic reducers, WASM sandbox) | 96.1% token reduction, 0.62 ms p95 |
| [icy-loom](https://github.com/MlkBlk-IT/icy-loom) | Fail-closed MCP tool gateway (SQLite, roles, approvals, drift detection, FTS5 indexer) | 222 tools, 16 servers, 251 tests |
| [osiris](https://github.com/MlkBlk-IT/osiris) | Cache-aware context engine & state governor (pruning, loop guard, token calibration) | +71.48% net savings @ 20k tokens |
| [icycache](https://github.com/MlkBlk-IT/icycache) | Universal LLM gateway with local cache, 24-language anchor engine, multi-provider routing | 20k → 44 bytes CCR roundtrip |
| [Mcp-QadGraph](https://github.com/MlkBlk-IT/Mcp-QadGraph) | Qdrant 3D similarity dashboard + read-only MCP server (9 tools, pure Python) | 3,860 skills indexed |
| [mcp-loom-mcp](https://github.com/MlkBlk-IT/mcp-loom-mcp) | SQLite + FTS5 context server for local/cloud LLM workflows (17 tools) | v0.1.x |

---

## Other projects

- [Redmi-Note-10-HomeLab](https://github.com/MlkBlk-IT/Redmi-Note-10-HomeLab) — Android → Linux server (kernel, namespaces, eBPF, zram)
- [OpenClaw](https://github.com/MlkBlk-IT/OpenClaw) — Hybrid local+cloud AI architecture lab (V1→V2 methodology)
- [hermes-environment](https://github.com/MlkBlk-IT/hermes-environment) — Live verified record of daily CPU-only Hermes Agent runtime
- [awesome-mcp-servers](https://github.com/MlkBlk-IT/awesome-mcp-servers) — Curated MCP server collection

---

## How I work

- **CPU-only, $0 budget** — everything built and measured on a 32 GB Dell Latitude 5420 (i7-1185G7, no GPU)
- **Verified, not claimed** — numbers come from test suites, benchmarks, or runtime logs; unknown = stated as unknown
- **Local-first, privacy-aware** — no required cloud accounts, no telemetry without consent, DPAPI/Keystore for secrets
- **AI-assisted, human-directed** — I orchestrate agents to execute; I review and verify every result before shipping
- **Security-minded** — supply-chain auditing (pickle/Jinja/SHA-256), fail-closed defaults, least privilege

---

## Stack (what I actually use daily)

**Languages:** Python (stdlib-first, FastAPI, SQLite/FTS5, Nuitka), Kotlin (Compose, Coroutines, OkHttp), C# (Win32), PowerShell 7, Go, TypeScript, Bash  
**AI/Infra:** MCP servers, Hermes Agent, Qdrant + Qwen3 embeddings, local LoRA (PyTorch/PEFT), multi-provider fallback routing  
**Security:** AD, Windows Server 2025, Hyper-V, firewall hardening, detection engineering, Linux/WSL2  
**Delivery:** Native binaries (Nuitka), PyPI/npm, GitHub Actions CI, strict typing (mypy --strict, ruff)

---

## Contact

Montréal, QC · French & English · Open to internships/junior roles in **AI product & systems, technical orchestration, solutions architecture, infrastructure, or security**

Feel free to open an issue or discussion on [ACT-AI](https://github.com/MlkBlk-IT/ACT-AI/issues) or [Aurora](https://github.com/MlkBlk-IT/aurora-android/issues).

---

<sub>Built by Malik Belkacemi ([MlkBlk-IT](https://github.com/MlkBlk-IT)) — IT student & hybrid AI systems builder in Montréal (CPU-only, $0 budget, verified at runtime).</sub>