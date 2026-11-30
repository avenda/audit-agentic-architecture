# audit-agentic-architecture

A lightweight, **read-only by default** skill for keeping agentic architectures honest: does your codebase (or PR) actually preserve general agent capabilities under explicit deterministic safety bounds — or has deterministic code silently taken over while leaving the LLM decorative?

It is **not** a regex linter and does **not** assume more LLM calls is better architecture. Moving a frequent, predictable pattern into deterministic code is **healthy distillation** when done explicitly with updated ownership and generalization checks. A defect exists only when a falsifiable causal chain proves **silent semantic drift**, a **decorative LLM**, or a **claimed capability with no mechanism**.

## Three Practical Modes

1. **Full Codebase Audit (`audit`):** Traces representative execution paths across three evidence levels (`Declared` / `Implemented` / `Observed`), runs a fresh-context falsification pass, separates conformance from suitability, and outputs a concise, action-first Markdown report (or optional lean HTML).
2. **PR / Diff Gate (`diff`):** Reviews a PR or diff and classifies deterministic changes into **Legitimate Safeguard**, **Healthy Explicit Distillation**, or **Silent Architectural Drift**, outputting a copy-pasteable PR review block.
3. **Bootstrap / Design Artifacts (`artifacts`):** Generates three minimal, high-leverage repo artifacts — ready to paste (or interactively walked through step-by-step):
   - **Capability Contract** (what the agent must generalize to on unseen cases + deterministic safety invariants)
   - **Decision Ownership Map** (semantic vs. execution owners + decisions that must never collapse to fixed rules)
   - **Ablation & Holdout Eval Plan** (neutralize-LLM ablation check + hidden unseen-case holdout set refreshed from real production failures)
   - **Recommended `AGENTS.md` Changes** (drop-in guardrails and stale-claim fixes that wire coding agents into the verifiable controls above)

## Highlights

- **Built for human decision-making:** Opens with an evidence-backed **Drift Snapshot chart** (ASCII bar chart in Markdown; Mermaid `xychart-beta` in optional HTML) and a plain-language **Triage Table**, explains critical bugs with **Before vs. After flow diagrams**, lists explicit **Pros vs. Cons / Risks** for every fix, and delivers copy-pasteable Markdown outputs.
- **Safeguard vs. Healthy Distillation vs. Silent Drift:** Rewards explicit distillation for cost/latency/predictability while catching silent generalization loss and decorative LLMs.
- **Hidden rigor, zero clutter:** Fresh-context falsification, killed candidates, technical `Conformance`/`Suitability` axes, and coverage limits remain mandatory — tucked cleanly into a collapsible `<details>` Audit Appendix.
- **No vanity metrics:** Avoids synthetic percentages like *"94% semantic ownership"* in favor of unseen-case generalization, zero unauthorized actions, ablation deltas, and trace attribution.
- **Strictly read-only by default:** Never edits your repo or runs unsafe scripts; repo writes happen only on explicit request.

## The Core Skill Is Four Files

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Identity, read-only run contract, 3 modes (`audit`, `diff`, `artifacts`), evidence model |
| [SMELLS.md](SMELLS.md) | 3-way deterministic change classification, 12 smells (incl. Decorative LLM), legitimate variants |
| [DISCOVERY.md](DISCOVERY.md) | Undocumented/post-hoc discovery, suitability comparison, ablation/holdout/trace experiments |
| [REPORT.md](REPORT.md) | Concise Markdown outputs (Audit, PR Gate, 3 Artifacts, Interactive mode) + optional lean HTML |

The core is intentionally small and dependency-free; calibration fixtures live outside the runtime distribution under `tests/fixtures/`.

## Install (Any Harness, Any Model)

Copy the four core files into your harness's skills directory as `audit-agentic-architecture/`:

| Harness | User-level (all projects) | Project-level |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex CLI | `~/.agents/skills/` | `.agents/skills/` |
| Copilot CLI | `~/.agents/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.agents/skills/` | `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skill/` or `.agents/skills/` |
| Cursor | — | `.cursor/skills/` |

Example (any `~/.agents/skills` harness):

```sh
git clone https://github.com/avenda/audit-agentic-architecture.git
mkdir -p ~/.agents/skills/audit-agentic-architecture
cp audit-agentic-architecture/{SKILL.md,SMELLS.md,REPORT.md,DISCOVERY.md} \
   ~/.agents/skills/audit-agentic-architecture/
```

Verify installed files against the repo:

```sh
(cd audit-agentic-architecture && sha256sum SKILL.md SMELLS.md REPORT.md DISCOVERY.md)
(cd ~/.agents/skills/audit-agentic-architecture && sha256sum SKILL.md SMELLS.md REPORT.md DISCOVERY.md)
```

Pin a commit or release tag for reproducible installs. Never hand-edit installed copies — update via `git pull`, re-copy, and re-verify hashes.

### Scope of "Any Model"

Works with any agent that can read files and follow a structured protocol. Fresh-context subagents strengthen path tracing and falsification independence; harnesses without subagents run the steps sequentially in one context.

## Example Prompts

- **Codebase audit:** *"Use `audit-agentic-architecture` to audit `src/pipeline/` and give me a concise Markdown report with immediate actions."*
- **PR / diff gate:** *"Use `audit-agentic-architecture` in diff mode on this PR — classify each new deterministic rule as a safeguard, healthy distillation, or silent drift."*
- **Bootstrap artifacts:** *"Use `audit-agentic-architecture` in artifacts mode to draft the Capability Contract, Decision Ownership Map, and Ablation Test for our support triage agent."*
- **Interactive walkthrough:** *"Run `audit-agentic-architecture` interactively step-by-step on our routing pipeline."*
- **Visual HTML report:** *"Audit this repo with `audit-agentic-architecture` and also generate the optional HTML report."*

## Validation

Historical benchmark results for the drift-audit core (15 synthetic fixtures including held-out adversarial variants, a 3-run multi-file service test, and a real production codebase) plus honest coverage gaps for the newer discovery and PR-gate/artifact pathways are documented in [VALIDATION.md](VALIDATION.md).

## License

MIT — see [LICENSE](LICENSE).
