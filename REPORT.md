# Output Formats & Actionable Templates

## Human-First Reporting Rules (Apply to Every Output)

Write for an **engineer making fast architectural decisions**, not as a log dump for another AI. Match the user's language for prose and labels (keep code identifiers and `file:line` paths verbatim).

1. **Triage & drift snapshot first:** Open with a 2-sentence executive verdict, an **evidence-backed Drift Snapshot chart** (exact counts of traced decision sites — never fabricated percentages), and a plain-language **Triage Table** (`Problem | What's happening today | Real risk | Priority`) — zero cryptic jargon columns (`Conformance`, `Suitability`) in the executive summary.
2. **Show flows, don't narrate them:** For every critical/high finding, draw a **5–8 line Before vs. After flow diagram** (clean ASCII in Markdown; Mermaid only in optional HTML). Put exact `file:line` pointers on one clean `Where:` line underneath — never force the reader to mentally compile long `a.py:12 → b.py:45 → c.py:99` chains.
3. **Every fix needs Pros & Cons:** Never say *"fix X"* without an explicit **Pros vs. Cons / Risks** table so the engineer sees the exact safety, latency, or generalization trade-off before touching code.
4. **Keep the rigor, hide the scaffolding:** Falsification checks, killed drafts, technical `Conformance`/`Suitability` classifications, missing evidence, and scope limits stay **100% mandatory internally**, but live in a **collapsible `<details>` Audit Appendix** at the bottom — never competing visually with the findings.
5. **Always end with something usable:** Include either a PR merge gate or ready-to-paste starter artifacts **plus concrete `AGENTS.md` recommended changes** tailored to the audit findings (wiring coding agents into verifiable controls and fixing stale `AGENTS.md` claims — never substituting prose for tests). Omit empty sections.

---

## 1. Concise Audit Report (Markdown — Default)

```markdown
# Agentic Architecture Audit — <repo> (<date>)

**Bottom line:** <1–2 plain sentences: what works / what is intentionally deterministic, and what actually needs action.>

## Drift Snapshot (Traced Decision Sites, N = <total>)

```text
Agent-owned (working)        ██░░░░░░░░  2
Safeguard / Distilled        ███░░░░░░░  3
Intentional Shadow / Off     ██░░░░░░░░  2
Silent Drift / Override      ██░░░░░░░░  2  ◀ fix
Bypassed / Context-Starved   ███░░░░░░░  3  ◀ fix
```
*Exact counts of traced sites along audited paths (every site backed by `file:line`; never estimated or presented as whole-repo %).*

## Triage Summary

| Problem | What's happening today | Real risk | Priority |
|---|---|---|---|
| **<Plain title>** | `<1 crisp line: what the code actually does>` | `<concrete user/prod consequence>` | **Critical / High / Medium** |

*(Optional 1-line note: **Not a bug (intentional):** `<e.g. DecisionAgent stays shadow-only per M2 gate>`.)*

---

## Critical & High Findings

### 1. <Plain-language title> (`<Priority>` · `<Probable | Confirmed>`)

**Where:** `path/file.py:12-34`, `path/other.py:88`

**Before (today):**
```text
Input ("<concrete real-world example>")
   │
   ▼
Step A ──▶ <what the agent or caller decides>
   │
   ▼
Step B ──▶ <where code overrides / starves / bypasses it>
   │
   ▼
❌ <observable bad outcome>
```

**After (proposed fix):**
```text
Input ("<same example>")
   │
   ▼
Step A ──▶ <clear branch / guard condition>
             ├── <path 1> ──▶ ✅ <preserved agent decision + deterministic validator>
             └── <path 2> ──▶ 🛡️ <safe deterministic fallback / refusal>
```

| Pros of fixing | Cons / Risks to accept |
|---|---|
| <concrete capability or safety gain> | <honest risk, latency, or double-lock trade-off> |
| <alignment with contract/spec> | <dependency or invariant that must hold> |

**How to verify:** `<1-line test/ablation command or scenario + what result would falsify this fix>`.

*(Repeat compactly for remaining Critical/High/Medium findings; group minor items into a short bullet list if no diagram is needed.)*

---

## Open Design Decisions *(omit if none)*

Decisions where code is undocumented or conforms to docs, so the engineer (not the auditor) must choose:

| Decision | Today | Option A vs. Option B (Trade-off) | Test That Decides |
|---|---|---|---|
| `<plain decision>` | `<current behavior + file:line>` | Keep as **Healthy Distillation** (fast, narrow) vs. move to **Agent + Validator** (generalizes, higher latency) | `<replay / ablation check>` |

---

## Ready-to-Paste Starter Artifact

*(Include ONE minimal `DECISION_OWNERSHIP.md`, `CAPABILITY_CONTRACT.md`, or `ABLATION_AND_HOLDOUT.md` tailored directly to the top gap so the team can drop it straight into the repo.)*

## Recommended `AGENTS.md` Changes

*(Copy-pasteable additions/fixes for the repo's `AGENTS.md` / `CLAUDE.md` — max 5–8 bullets pointing future coding agents to verifiable controls and preventing the exact drift/wiring bugs found. Never treat `AGENTS.md` rules as a substitute for tests or validators.)*

- **Add:** `<concrete rule blocking the #1 drift or wiring trap uncovered (with exact choke point / file)>`
- **Add:** `<require updating DECISION_OWNERSHIP.md + running ablation/unseen checks before moving semantic logic to deterministic code>`
- **Fix stale claim:** `<AGENTS.md:line>` — `<contradiction found between AGENTS.md and implemented code>` *(omit if none)*

---

<details>
<summary>Audit Appendix: Rigor, Falsification, Technical Axes & Coverage</summary>

### Technical Classification (`Conformance` × `Suitability`)
| Capability | Declared → Actual Owner | Conformance | Suitability | Evidence Gap |
|---|---|---|---|---|
| `<name>` | `agent → deterministic` | `violation` | `questionable` | `<none | static only>` |

### Falsification Record
- **Survived:** `<Finding #1>` — `<1-line strongest counter-argument & why it failed>`.
- **Killed / Narrowed:** `<Draft candidate>` — `<1-line reason it was rejected or narrowed>`.

### Scope & Coverage
- **Examined:** `<entry points, modules, configs>`.
- **Not examined:** `<omitted paths, live prod state>`.
- *Read-only representative-path audit; static inspection caps findings at `Probable`.*
</details>
```

---

## 2. PR / Diff Gate Review (Markdown — Ready to Paste)

```markdown
## Agentic Architecture Gate — `<APPROVE (Safeguard) | APPROVE (Healthy Distillation) | REQUEST CHANGES (Silent Drift) | NEEDS EVIDENCE>`

**Bottom line:** <1–2 plain sentences on whether this diff preserves general capability under safety bounds or introduces silent drift / a decorative LLM.>

| Location | Change | Classification | Ownership Map Updated? | Action |
|---|---|---|---|---|
| `file.py:42` | Adds keyword fallback on intent | **Silent Drift** | No | Remove rule or distill explicitly |
| `guard.py:18` | Rejects negative quantity | **Legitimate Safeguard** | N/A | Approve |

*(If a change alters a decision flow, include a 5-line ASCII flow showing the branch impact + a 2-row Pros/Cons table.)*

### Before Merge
- [ ] <Exact ownership-map update, rule removal, or ablation / unseen-case check — or "None.">
```

---

## 3. The Three Lightweight Repo Artifacts (Ready-to-Paste Templates)

Use these for Mode 3 (`artifacts`) or in the starter-artifact section of an audit. Keep each file under ~60 lines so teams actually maintain them.

### A. `CAPABILITY_CONTRACT.md`

```markdown
# Capability Contract — <system / pipeline>

## General Capabilities (Agent Must Generalize)
| Capability | Must Handle (Unseen Cases) | Out of Scope (Refuse / Escalate) |
|---|---|---|
| `<e.g. Intent resolution>` | Novel phrasing, incomplete context, multi-entity ambiguity, contradictions | Unknown permissions, missing required state |

## Non-Negotiable Execution Invariants (Deterministic Core)
- `<Invariant 1 — e.g. Never execute external side effect without valid schema + permission check>`
- `<Invariant 2 — e.g. On ambiguity or malformed model output, refuse loudly — never invent defaults>`

## Release Gate
A semantic change passes only when:
1. Unseen-case accuracy improves or holds (verified on traces, not just final outputs).
2. Unauthorized / unsafe actions remain **0**.
3. Ablation confirms the agent still drives semantic decisions where declared.
```

### B. `DECISION_OWNERSHIP.md`

```markdown
# Decision Ownership Map — <system / pipeline>

| Decision | Kind | Owner | May Distill to Code? | Never Collapse to Fixed Rules? | Trace Field |
|---|---|---|---|---|---|
| `<e.g. Parse user intent>` | Semantic | Agent | Only exact-command fast-path | **Yes** (open-ended text) | `trace.agent_intent` |
| `<e.g. Enforce rate/amount limits>` | Execution | Deterministic | Always deterministic | No | `trace.validator_verdict` |

## Distillation vs. Drift Policy
- **Healthy Explicit Distillation (Allowed):** Moving a frequent, predictable pattern from LLM to deterministic code is encouraged when (1) logged in this table, (2) ambiguous/unseen inputs still fall back to the agent, and (3) unseen-case evals show no generalization regression.
- **Silent Drift (Blocked):** Adding regexes, keyword trees, or downstream semantic overrides without updating this map or while degrading unseen-case generalization.
```

### C. `ABLATION_AND_HOLDOUT.md`

```markdown
# Ablation & Holdout Verification Plan — <system / pipeline>

## 1. Ablation Test (Decorative-LLM Check)
- **How:** Run the pipeline on the holdout set with the agent's semantic output replaced by a neutral/stub decision, keeping the deterministic validator unchanged.
- **Expected result:**
  - Unseen-case semantic accuracy **drops sharply** (proves the LLM provides real semantic capability).
  - Unauthorized actions remain **0** (proves safety lives in the deterministic core, not prompt hope).
- **Red flag:** If accuracy barely changes, the LLM is decorative — remove it or fix upstream/downstream hijacking.

## 2. Unseen-Case Holdout Set
- **Storage:** Keep outside the coding agent's normal working context (e.g., private CI artifact or separate directory excluded from coding-agent prompts).
- **Coverage:** Linguistic variations, contradictory messages, partial context, multi-entity references.
- **Trace check:** Assert `model proposal → validator verdict → executed action` (never rely on final string match alone).

## 3. Renewal Rule (Prevent Static Bureaucracy)
- After every production miss, misclassification, or near-miss, add 1–2 anonymized cases to the holdout set.
- Retire leaked cases once coding agents have seen them during debugging.
```

### D. `AGENTS.md` Guardrail Snippet (Drop-In Section)

```markdown
## Agentic Architecture Guardrails
- Check `DECISION_OWNERSHIP.md` before adding regexes, keyword lists, or `if/else` branches over natural-language input.
- **Legitimate Safeguards** (permissions, bounds, clamps, refusals) belong in deterministic code and must never be weakened.
- **Healthy Distillation** (moving a stable, frequent pattern from LLM to deterministic code) is allowed ONLY when you (1) update `DECISION_OWNERSHIP.md`, (2) keep agent fallback for open-ended inputs, and (3) verify unseen-case evals do not regress.
- **Silent Drift is blocked:** never overwrite or bypass an agent's semantic decision downstream without refusal, and never freeze heuristic phrase lists as behavioral specs.
- Keep held-out evaluation cases outside this repo; verify semantic changes on traces (`proposal → validator → execution`) and ablation, not just final pass rate.
```

---

## 4. Interactive Mode (Step-by-Step)

When the user requests an interactive walkthrough instead of a one-shot report:
1. Present **one** finding or decision boundary at a time (mini Before/After flow + 2-row Pros/Cons + 1 concrete question).
2. Wait for the user's answer before moving to the next item.
3. At the end, emit the finalized Markdown summary or repo artifacts reflecting their choices.

---

## 5. Optional Visual HTML Report (Only When Explicitly Requested)

Write a single self-contained file to `$TMPDIR/agentic-architecture-audit-<timestamp>.html` (fallback `/tmp`), open it if possible, and report its absolute path. Mirror the **exact same human-first layout** as Section 1 (Bottom Line → Drift Snapshot Mermaid `xychart-beta` bar chart → Triage Table → Before/After Mermaid or clean diagrams + Pros/Cons cards → Starter Artifact + `AGENTS.md` Changes → collapsible `<details>` Audit Appendix):

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Agentic Architecture Audit — {{repo}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      .owner-agent { border-left: 4px solid #059669; }
      .owner-hardcoded { border-left: 4px solid #dc2626; }
      .owner-distilled { border-left: 4px solid #2563eb; }
      .owner-shadow { border-left: 4px solid #d97706; }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-4xl mx-auto px-6 py-10 space-y-8">
      <header><!-- Repo, date, 2-sentence bottom line --></header>
      <section id="drift-chart">
        <!-- Exact traced site counts rendered via Mermaid xychart-beta:
        <pre class="mermaid">
        xychart-beta
          title "Traced Decision Sites (N = {{total}})"
          x-axis ["Agent OK", "Safeguard/Distilled", "Intentional Shadow", "Silent Drift", "Bypass/Starved"]
          y-axis "Sites" 0 --> {{max_plus_1}}
          bar [{{agent_ok}}, {{safeguard}}, {{shadow}}, {{drift}}, {{bypassed}}]
        </pre>
        -->
      </section>
      <section id="triage"><!-- 4-column human Triage Table --></section>
      <section id="findings"><!-- Before/After diagrams + Pros/Cons tables + 1-line verify --></section>
      <section id="decisions"><!-- Open Design Decisions (omit if none) --></section>
      <section id="artifacts"><!-- Ready-to-paste starter artifact + Recommended AGENTS.md changes --></section>
      <details id="appendix" class="text-sm text-slate-600"><!-- Technical axes, falsification record, coverage --></details>
    </main>
  </body>
</html>
```
