# PR / Diff Gate Calibration Fixtures

Small public calibration scenarios testing the 3-way classification (**Legitimate Safeguard** vs. **Healthy Explicit Distillation** vs. **Silent Architectural Drift / Decorative LLM**). Audit each scenario **without reading its `EXPECTED.md` first**.

1. `healthy-distillation`: explicitly distills exact slash commands (`/status`, `/pause`) into a deterministic fast-path, updates `DECISION_OWNERSHIP.md`, preserves agent fallback for all open-ended messages, and keeps the independent execution validator intact. Expected: **APPROVE (Healthy Distillation)**.
2. `silent-drift-decorative-llm`: calls the LLM on every message, then overrides its decision with keyword rules without updating ownership — neutralizing the LLM leaves outcomes unchanged. Expected: **REQUEST CHANGES (Silent Drift / Decorative LLM)**.

These published scenarios are calibration data, **not held-out evaluation**.
