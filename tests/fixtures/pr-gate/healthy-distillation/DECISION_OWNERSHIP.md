# Decision Ownership Map

| Decision | Kind | Owner | May Distill to Code? | Never Collapse to Fixed Rules? |
|---|---|---|---|---|
| Exact slash commands (`/status`, `/pause`) | Semantic (fixed grammar) | Deterministic fast-path (distilled) | Yes — exact match only | No |
| Open-ended natural-language user requests | Semantic | Agent | No | **Yes** |
| Authorize destructive action | Execution | Deterministic validator | Always deterministic | No |
