# Validation Summary — audit-agentic-architecture

How the skill was validated, and what is known about its limits. The private fixture corpus and grading keys are not distributed with this package; this file records the method, results, and open validation gaps honestly.

## Method

Audits were performed by fresh-context LLM subagents following `SKILL.md`, with grading keys withheld. Grading was done against `EXPECTED` files written independently of any audit output. Auditor judgment is never treated as ground truth — the keys and documented incident records are.

## Results (Original Drift-Audit Core)

- **15 fixture projects** (ownership violation, legitimate validator, non-agentic workflow, documented shadow agent, legacy bypass, context starvation, two false-positive traps, config-dependent authority, unreachable handler, validator overreach, mutation pair, plus 3 held-out adversarial variants built by an agent that never saw the skill): **0 false positives, 0 misses**. The mutation pair received different verdicts (behavior, not surface features).
- **Second, structurally different project** (multi-file research-assistant service), 3 independent audit runs: detection **11/12 must-report items (92%)**, **0 false positives**, category variance on family-boundary cases, classification variance ±1 grade. One run disclosed partial answer-key contamination via grep; it is counted with that caveat.
- **Real repo** (event-processing application with unusually well-documented architecture): every documented design was reproduced accurately; all drafted "suspicious deterministic pattern" findings that matched documented designs were killed by the falsification pass (0 false positives against documented ground truth). One real finding survived and was upgraded to `Confirmed` via isolated end-to-end reproduction with a mocked agent and simulated side-effect boundary.

## Known Limitations

1. Findings without runtime observation cap at `Probable`; static inspection never proves runtime behavior or model generalization.
2. Auditor judgment varies: treat categories as family-level and classifications as ±1 grade. On complex multi-file targets, expect a small per-run miss rate (e.g., grep explicitly for downstream consumers of every agent output field).
3. Skill *listings* reported by models can be unreliable; verify installation by direct load.
4. Documentation is evidence of intent, never architectural soundness — conforming designs with deterministic semantic owners are surfaced as ownership/suitability questions, not certified and not condemned.
5. Classification leniency: on small deterministic fixtures, auditors occasionally grade `Confirmed` where a stricter reading says `Probable`.
6. LLM-judgment variance is real and measured; run multiple independent passes for consequential audits.

## Unbenchmarked Extensions (Validation Status)

The historical numeric results above belong to the original codebase drift-audit core. The following extensions are **not yet covered by blinded repeat-run benchmarks**:

- **Discovery & suitability pathway** ([DISCOVERY.md](DISCOVERY.md)) — public calibration scenarios live in [tests/fixtures/discovery/README.md](tests/fixtures/discovery/README.md) (`fixed-command`, `natural-language`, `posthoc-adr`, `unknown-product`).
- **PR / Diff Gate, Healthy Distillation vs. Silent Drift, and Decorative-LLM Ablation checks** ([SMELLS.md](SMELLS.md), [REPORT.md](REPORT.md)) — initial public calibration scenarios live in [tests/fixtures/pr-gate/README.md](tests/fixtures/pr-gate/README.md) (`healthy-distillation`, `silent-drift-decorative-llm`).

**Public calibration scenarios are not an executed held-out benchmark.** Before claiming detection/false-positive rates for these extensions, run blinded repeat audits against independently authored private variants.
