---
name: context-diet
description: Put a bloated prompt, system prompt, SKILL.md, or context file on a diet without changing its meaning. Use when a prompt is too long, costs too much, hits context limits, or the user asks to shorten, slim, or clean up instructions. Estimates tokens, finds repeated blocks, dead instructions, and oversized examples, and suggests cuts with estimated savings.
license: MIT
metadata:
  author: MONEX-debug
  version: "0.1.0"
---

# Context Diet

Prompts grow by accretion: a rule added here, an example pasted
there, the same instruction stated three ways. Every token is paid
on every run and competes for the model's attention. This skill
finds the fat and estimates the saving — without changing meaning.

## When to use

- A system prompt, skill, or context file is long, costly, or
  crowding the context window.
- Instructions have been edited by many hands over months.
- Before migrating a prompt to a model with a smaller window or
  higher price.

## When not to use

- Legal, safety, or compliance text where exact wording matters —
  flag candidates, let the owner cut.
- Short prompts: under a few hundred tokens, clarity beats brevity.

## Workflow

### 1. Measure first

Run `scripts/context_diet.py <file>`: estimated tokens (labelled
estimate — real tokenizers differ), longest sections, repeated
lines/paragraphs, oversized code/example blocks, possibly dead
instructions. Quote savings as estimates with the same label.

### 2. Cut in safe order

1. **Duplicates.** Same instruction stated twice: keep the clearest
   instance, delete the rest. Check position first — a rule repeated
   at the end is sometimes deliberate emphasis; if so, keep both and
   say why.
2. **Dead instructions.** Rules for removed features, old model
   names, TODOs, deprecated workflows. Confirm with the owner when
   unsure; stale rules still steer behaviour.
3. **Oversized examples.** Trim examples to the instructive part.
   One sharp example beats three similar ones; models imitate
   examples, so keep the best, not the longest.
4. **Longest sections.** Compress prose: tables over paragraphs,
   imperative bullets over explanation, references over inline
   detail (move depth to a linked file loaded on demand).

### 3. Protect the load-bearing parts

Guardrails, output contracts, trigger phrases, and boundary rules
are cut last and never silently. If a cut could change behaviour,
mark it "behaviour risk" with the reason.

### 4. Report cuts with savings

Each suggested cut: what, where, estimated tokens saved, risk.
Total saving and percentage. The user approves; this skill suggests,
it does not rewrite behind their back. Produce the slimmed draft
only when asked, with meaning changes marked.

### 5. Re-test after cutting

Same test prompts before and after. A diet that changes answers
was not a diet, it was an edit.

## Guardrails

- Token numbers are estimates; label them every time.
- Never cut guardrails or safety rules to hit a size target.
- Repetition is sometimes load-bearing (emphasis, position);
  flag, do not assume.
- Keep the original untouched until the slimmed version passes tests.

## Output contract

```markdown
# Context diet: <file> — <date>
## Size: ~<n> tokens (estimate) -> ~<m> after cuts (-<x>%)
## Suggested cuts
| Cut | Where | Est. saving | Risk |
|---|---|---|---|
## Kept deliberately
<repetition or length that is load-bearing, and why>
## Behaviour risks
<cuts that could change answers, and the test that would show it>
## Re-test set
<3 prompts to run before/after>
```

## References

- `references/cut-patterns.md` — what to cut, what to keep, and why.
- `scripts/context_diet.py` — stdlib-only estimator and finder.
