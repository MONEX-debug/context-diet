# Cut patterns: what to cut, what to keep

## Cut first (safe)

| Pattern | Why it is safe |
|---|---|
| Exact duplicate lines/paragraphs | Meaning survives in the kept copy |
| Dead instructions (removed features, old names, TODOs) | They steer behaviour wrongly, not just cost tokens |
| Placeholder/example filler never replaced | Teaches nothing |
| Restated identity ("You are X" in three sections) | Once is enough |

## Cut carefully (behaviour risk)

| Pattern | Risk |
|---|---|
| Near-duplicate examples | Each may teach a different edge; keep the sharpest, note the loss |
| Prose -> table compression | Borderline cases can shift; re-test them |
| Repeated guardrail at start and end | Often deliberate emphasis; keep both unless size forces a choice |
| Long reference material inline | Move to an on-demand file only if the runtime actually loads it |

## Keep (load-bearing)

- Guardrails, refusal rules, approval gates.
- Output contracts downstream code parses.
- Trigger phrases and boundary rules.
- The one example that teaches the hard case.

## Estimation honesty

Token counts here are estimates (roughly 4 characters or 0.75 words
per token for English). Label them, compare before/after with the
same estimator, and never quote an estimate as a bill.
