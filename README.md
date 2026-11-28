# audit-agentic-architecture

A reusable, **read-only** skill that audits a codebase for **agentic
architecture drift**: does the code actually delegate the intended
reasoning, planning, interpretation, and tool-selection to the LLM agent —
or has deterministic code gradually taken over those responsibilities?

It is not a regex linter and does not assume more LLM calls means better
architecture. Deterministic validation, regexes, and state machines are not
defects; a finding exists only when a falsifiable causal chain
(input → reachable execution path → semantic decision owner →
validation/execution boundary → observable consequence) shows a semantic
decision whose intended owner is the agent but whose actual owner is
hardcoded semantics — or a claimed capability with no mechanism behind it.

Highlights:

- **Three evidence levels** — declared (docs/ADRs), implemented (call sites,
  config, reachable paths), observed (runtime/controlled tests). Docs are
  treated as intent, never as proof of runtime behavior or soundness.
- **Falsification pass** — a separate fresh-context reviewer actively attacks
  every drafted finding (unreachable? disabled? documented safety invariant?
  shadow-only?). Killed candidates are reported too.
- **Architectural-suitability questions** — conforming-but-documented
  deterministic ownership of semantic decisions is flagged as a question for
  design, not certified and not condemned.
- **Coverage honesty** — paths not examined, missing evidence, and known
  limitations are part of the report.
- **Strictly read-only** run contract, including indirect side effects; HTML
  report to the temp directory; nothing persisted without explicit request.

## The core skill is four files

| File | Purpose |
|---|---|
| `SKILL.md` | identity, read-only run contract, 6-phase process |
| `SMELLS.md` | 11 architectural smells, each with its legitimate variant + false-positive discipline |
| `DISCOVERY.md` | Reconstruct architectures without ADRs; compare suitability separately from conformance |
| `REPORT.md` | HTML report format: capability ledger, evidence-graded finding cards, falsified candidates, coverage |

The core is intentionally small and dependency-free; supporting evaluation fixtures may be kept outside the runtime distribution. The skill is
instructions for an LLM agent with file-read access to the audited repo.

## Install (any harness, any model)

The skill uses the cross-harness `skills/<name>/SKILL.md` convention
(name + description YAML frontmatter, markdown body). Copy the four core files
into your harness's skills directory as `audit-agentic-architecture/`:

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

Verify the installed files against the checked-out repository using:

```sh
(cd audit-agentic-architecture && sha256sum SKILL.md SMELLS.md REPORT.md DISCOVERY.md)
(cd ~/.agents/skills/audit-agentic-architecture && sha256sum SKILL.md SMELLS.md REPORT.md DISCOVERY.md)
```

The four hashes should match pairwise. Pin a commit or release tag if you need reproducible installations.

Updating: `git pull` in the clone, re-copy, re-verify hashes. Never hand-edit an installed copy — treat installed copies as read-only artifacts of this repository.

Note: skill *listings* reported by a model can be unreliable — verify with a
direct load, not a "list your skills" question.

### Scope of "any model"

The skill is written for any agent that can read files, follow a multi-phase
process, and (optionally) dispatch fresh-context subagents for path tracing
and falsification. If your harness has no subagents, run the phases
sequentially in one context — the methodology holds; independence of the
falsification pass is stronger with subagents, so prefer them where
available.

## Auditing undocumented projects

A missing ADR or capability contract no longer yields an implicit deterministic-workflow approval. The auditor reconstructs the implemented decision topology, separates inferred requirements from confirmed ones, compares deterministic / hybrid / agentic alternatives, and explicitly reports suitability as **undetermined** where product goals cannot be established. Documentation conformity and architectural suitability are independent. See [DISCOVERY.md](DISCOVERY.md).

## Using it

Invoke the skill (it is deliberately not auto-invoked) and point it at a
codebase. It will: gather declared architecture (specs/ADRs), trace
representative execution paths input → external side effect, fill a
decision-ownership table, falsify every draft finding, classify capabilities,
and write a self-contained HTML report to the OS temp directory. You pick a
finding; it hands the evidence bundle to your design/brainstorming process.
It never implements, never writes to the audited repo, and never needs
credentials.

## Validation

The skill was validated on 15 synthetic fixture projects (including a
mutation pair and held-out adversarial variants), a second structurally
different multi-file agentic project (3 independent audit runs: 92%
detection, 0 false positives, variance measured and disclosed), and a real
production event-processing codebase with documented incidents. Validation methodology and
honest limitations are summarized in [VALIDATION.md](VALIDATION.md); the
fixture corpus itself is not distributed.

## License

MIT — see [LICENSE](LICENSE).
