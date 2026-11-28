# HTML Report Format

Single self-contained HTML file, written to the OS temp directory. Tailwind and Mermaid via CDN. Sparse prose; the evidence tables and diagrams carry the weight. Editorial, not dashboard.

## Scaffold

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Agentic architecture audit — {{repo}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      .owner-agent { border-left: 4px solid #059669; }
      .owner-hardcoded { border-left: 4px solid #dc2626; }
      .owner-shadow { border-left: 4px solid #d97706; }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>…</header>
      <section id="capability-ledger">…</section>
      <section id="findings" class="space-y-10">…</section>
      <section id="falsified-candidates">…</section>
      <section id="coverage">…</section>
      <section id="top-recommendation">…</section>
    </main>
  </body>
</html>
```

## Header

Repo, date, scope, and a one-line attestation: *read-only audit; no repository files were modified; runtime evidence collected only in isolated environments with dummy credentials*. Legend: green bar = agent-owned decision, red bar = hardcoded semantic decision, amber = shadow/intentional restriction.

## Architecture discovery (always present)

Include a reconstructed **as-implemented** decision topology, with scope, entry points, configured modes, context/tool accesses, interpretation points, validators and side effects. For each capability distinguish **observed implementation**, **observed behavior**, **declared requirement**, **inferred requirement** and **unknown**. State alternative interpretations of inferred requirements. When documentation is missing, headline `No architectural contract found — suitability is not determined by code alone` rather than reporting conformance success.

## Suitability assessment (separate from drift findings)

Show a comparison of at least plausible deterministic, LLM-assisted, and agent-owned alternatives, with empirical evidence and unknown cost/latency/safety tradeoffs. Distinguish **conformance** (`violation / conforms / undocumented / not_assessed`) from **suitability** (`supported / questionable / undetermined / not_assessed`). Include the experiments, explicit falsifiers, and any product-owner decisions needed. Never call an undocumented workflow legitimate merely because no contract exists.

## Capability ledger

Table, one row per claimed capability:

| Capability | Evidence of requirement (declared/inferred/unknown) | Implemented owner | Observed | Conformance | Suitability | Diagnostic descriptor | Evidence level |

## Finding card

Each finding is one `<article>`:

- **Title** — names the drift in domain terms.
- **Badge row** — classification (`Confirmed` = emerald, `Probable` = amber, `Hypothesis` = slate), severity (high/medium/low), category tag.
- **Files** — monospaced, `file:line`.
- **Expected vs actual ownership** — small table: decision site | intended owner | actual owner | agent authority mode.
- **Before/after diagram** — Mermaid `flowchart` or `sequenceDiagram` showing where the semantic decision sits today (red edge = hardcoded decision) and where the contract says it should sit. Keep ~320px tall, side by side.
- **Causal chain** — the one-line chain Input → path → owner → boundary → consequence, each segment linked to its evidence.
- **Evidence** — quoted code + file:line + config values + traces. Plus **missing evidence** and **alternative explanations considered** (explicit lists — empty lists must say "none identified").
- **Falsification record** — the attack that was run and the answer that survived it.
- **Risk / expected benefit** — one line each.
- **Proposed change** — one line. **Alternatives** — bullets.
- **Measurable outcomes** — capability expected to improve; currently-failing behavior; supporting evidence; the unseen-case evaluation that would validate the improvement; safety invariants that must remain unchanged; **falsification condition** (what result would prove the recommendation wrong).
- **Safety & migration** — only where consequential: select domain-appropriate offline evaluation, replay, sandbox testing, staged authorization or rollout; preserve independent constraints and specify rollback/reconciliation when applicable. Do not prescribe financial-market or execution workflows to informational systems.

## Ownership-decision questions (architectural suitability)

A separate section — never mixed into findings. Each entry: the semantic
decision documented as deterministic; the document and its recorded rationale;
the alternative owner and how the failure modes change in BOTH directions; the
measurement that would decide (replay corpus, unseen-case eval, ablation). These
are questions for `agentic-architecture` / `brainstorming`, not defects, and not
certifications. Frame them neutrally: documentation is evidence of intent, not
of architectural soundness.

## Falsified candidates

One short card per killed draft: the candidate, the attack, why it died. This section proves rigor — never omit it.

## Coverage

Also list requirement-inference sources, potential post-hoc documentation, **unknown product goals**, paths and runtime modes not inspected, and unrun distinguishing experiments. An untested suitability hypothesis is not a confirmed finding.

Bulleted, honest: capabilities identified; execution paths examined; **paths not examined**; runtime configurations assessed; missing evidence; known coverage limitations. Closing line: *representative-path audit — does not establish complete codebase coverage.*

## Top recommendation

One card — or, when falsification killed everything: *"No changes are justified"* with the one-paragraph reasoning.

## Style

Same visual language as `improve-codebase-architecture`'s HTML-REPORT.md: stone/slate, one accent + red for violations + amber for intentional restrictions, `text-xs uppercase tracking-wider` labels in diagrams, serif optional for headings. Mermaid for graph-shaped ownership flows; hand-built divs when layout fights you. No interactivity beyond Mermaid rendering.
