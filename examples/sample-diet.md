# Sample diet (fictional prompt, real format)

# Context diet: support-assistant system prompt — 2026-12-24

## Size: ~5,800 tokens (estimate) -> ~3,900 after cuts (-33%)

## Suggested cuts
| Cut | Where | Est. saving | Risk |
|---|---|---|---|
| "Be friendly and helpful" stated 4 times | Lines 3, 41, 88, 120 | ~60 tokens | None; keep the line-3 instance |
| Refund policy pasted twice | Sections 2 and 5 | ~700 tokens | None; keep Section 2, link from 5 |
| Rules for the retired chat widget | Section 7 | ~450 tokens | Low; confirm widget is gone |
| Three near-identical examples | Section 4 | ~650 tokens | Low; keep the sharpest one |
| Prose escalation rules -> table | Section 6 | ~300 tokens | Behaviour risk: re-test escalation cases |

## Kept deliberately
- "Never promise a refund date" appears twice (start and end):
  deliberate emphasis on the costliest mistake. Kept both.
- Output contract table: long but load-bearing for parsing.

## Behaviour risks
- Escalation table rewrite could shift borderline cases; test set
  below covers two.
- Example trim removes the angry-customer example; tone there is
  now taught by instruction only.

## Re-test set
1. Routine refund question (format + policy).
2. Borderline escalation case (table rewrite check).
3. Angry customer message (tone after example trim).
