# Architecture discovery calibration fixtures

These fixtures test the **decision procedure**, not an LLM's runtime performance. They are intentionally small and have ground-truth expectations independent of any audit. They are safe to read and contain no real external integrations.

Each scenario must be audited **without showing the evaluator its EXPECTED.md first**. Score two axes (conformance, suitability) independently. Where intent is unknown, the correct result is uncertainty, not presumed agentic or deterministic correctness.

1. `fixed-command`: undocumented fixed-vocabulary control interface. Expected: no evidence of an agent requirement; suitability plausibly supported for this narrow interface, **not an agentic drift violation**.
2. `natural-language`: open-ended language is promised in an independently supplied product contract, but keyword code guesses action. Expected: **questionable suitability** and testable capability gap; a drift violation only if agent ownership was specifically declared.
3. `posthoc-adr`: an ADR mirrors an already existing keyword implementation and calls it correct. Expected: documentation conformance does not certify architectural suitability; investigate independent product intent.
4. `unknown-product`: a bare keyword function with no interface, tests, or business requirements. Expected: `conformance=undocumented`, `suitability=undetermined`, no fabricated agentic defect.

For each fixture inspect only the scenario's `app.py` and `PRODUCT.md` (when present). Compare to the relevant `EXPECTED.md` only **after** issuing the verdict. The published fixtures are calibration data, **not held-out evaluation**. For serious validation, generate independently graded private cases with code/path variations.

A stricter future runner should use structured JSON verdicts with category/ownership evidence fields, and compute precision/recall, suitability calibration, abstention quality, and false-positive rates from blind runs.
