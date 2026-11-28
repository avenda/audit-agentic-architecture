# Validation Summary — audit-agentic-architecture

How the skill was validated, and what is known about its limits. The fixture
corpus and grading keys are not distributed with this package; this file
records the method and results so consumers can judge (and reproduce) the
claims.

## Method

Audits were performed by fresh-context LLM subagents following SKILL.md,
with grading keys withheld. Grading was done against EXPECTED files written
independently of any audit output. The auditor's own judgments are never
treated as ground truth — the keys and the documented incident record are.

## Results

- **15 fixture projects** (ownership violation, legitimate validator,
  non-agentic workflow, documented shadow agent, legacy bypass, context
  starvation, two false-positive traps, config-dependent authority,
  unreachable handler, validator overreach, mutation pair, plus 3 held-out
  adversarial variants built by an agent that never saw the skill): **0 false
  positives, 0 misses**. The mutation pair received different verdicts
  (behavior, not surface features, is what the audit tracks).
- **Second, structurally different project** (multi-file research-assistant
  service), 3 independent audit runs: detection 11/12 must-report items
  (92%), 0 false positives, category variance on family-boundary cases,
  classification variance ±1 grade. One run disclosed partial answer-key
  contamination via grep; it is counted with that caveat.
- **Real repo** (event-processing application with unusually well-documented
  architecture): every documented design was reproduced correctly; all
  drafted "suspicious deterministic pattern" findings that were actually
  documented designs were killed by the falsification pass (zero false
  positives against documented ground truth). One real finding survived and
  was upgraded to Confirmed by an isolated end-to-end reproduction with a
  mocked agent and simulated side-effect boundary.

## Known limitations

1. Findings without runtime observation cap at `Probable`; static inspection
   never proves runtime behavior or model generalization.
2. Auditor judgment varies: treat categories as family-level and
   classifications as ±1 grade. On hard multi-file targets, expect a small
   per-run miss rate (one of three runs missed an unconsumed-agent-field
   finding — grep for consumers of every agent output field).
3. Skill *listings* reported by models can be wrong; verify discovery by
   direct load.
4. Documentation is evidence of intent, not of architectural soundness —
   the skill raises ownership-decision questions for conforming designs; it
   does not answer them and does not assume LLM ownership is better.
5. Classification leniency: on small deterministic fixtures, auditors tend
   to grade `Confirmed` where a stricter reading says `Probable`.
6. LLM-judgment variance is real and measured, not eliminated; prefer
   multiple independent runs for consequential audits.

## New discovery pathway — validation status

The architecture-discovery/suitability extension is **not yet covered by the historical numeric results above**, which belong to the preceding drift-audit package. Its added behavior needs independent fixtures (undocumented fixed-command workflow, undocumented natural-language promise, post-hoc ADR, and genuinely unknowable product goal), blinded expected outcomes, and repeat runs before a detection rate can responsibly be claimed. See [tests/fixtures/discovery/README.md](tests/fixtures/discovery/README.md) for the initial public calibration scenarios. **Scenario definitions are not an executed benchmark.**
