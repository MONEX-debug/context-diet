# context-diet

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/MONEX-debug/context-diet)](https://github.com/MONEX-debug/context-diet/releases)
[![Tests](https://github.com/MONEX-debug/context-diet/actions/workflows/test.yml/badge.svg)](https://github.com/MONEX-debug/context-diet/actions/workflows/test.yml)

An agent skill that puts a bloated prompt on a diet — **without
changing its meaning**.

Prompts grow by accretion: a rule added here, an example pasted
there, the same instruction stated three ways. Every token is paid
on every run. Context Diet estimates the size, finds repeated
blocks, dead instructions, and oversized examples, and suggests
cuts with estimated savings, in safe order: duplicates, dead rules,
fat examples, longest sections last.

| Sample finding | Typical saving |
|---|---|
| Same instruction stated 3 times | 2 copies, zero meaning lost |
| Rules for a removed feature | Whole section, plus fewer wrong turns |
| 900-token example teaching one point | Trim to the instructive 150 tokens |
| Prose where a table would do | 30–50% of the section |

## Install

```bash
npx skills add MONEX-debug/context-diet
```

Or copy `skills/context-diet/` into your agent's skills directory.

## Example

> "My system prompt is 6,000 tokens and costs a fortune. Slim it
> without changing behaviour."

> "This SKILL.md keeps growing. What can go?"

The diet reports estimated size, longest sections, repeated
lines/paragraphs, oversized example blocks, and possibly dead
instructions — each cut with an estimated token saving and a
behaviour-risk note. Guardrails and output contracts are cut last
and never silently.

See [`examples/sample-diet.md`](examples/sample-diet.md) for the
output format.

## What it checks

- Estimated tokens (labelled estimate — real tokenizers differ).
- Repeated lines and paragraphs, with de-duplication savings.
- Longest sections and oversized code/example blocks.
- Dead instructions: TODOs, deprecated workflows, old model names.
- Load-bearing repetition that should stay, and why.

## The helper script

```bash
python3 skills/context-diet/scripts/context_diet.py prompt.txt
python3 skills/context-diet/scripts/context_diet.py SKILL.md --top 10
```

Stdlib-only, read-only, no network. It suggests cuts; it never edits
your file.

## Safety

Readable before install: one `SKILL.md`, one reference checklist, one
small stdlib-only Python script. It reads one file and prints a
report.

## Related

- [free-trial-audit](https://github.com/MONEX-debug/free-trial-audit) —
  audit an AI tool's free trial before you enter a card.
- [skill-safety-audit](https://github.com/MONEX-debug/skill-safety-audit) —
  audit an agent skill before you install it.
- [new-model-audit](https://github.com/MONEX-debug/new-model-audit) —
  audit a new model launch before switching or paying.
- [skill-porter](https://github.com/MONEX-debug/skill-porter) —
  port a skill between Claude, ChatGPT, and generic agents.
- [prompt-migration-check](https://github.com/MONEX-debug/prompt-migration-check) —
  check what breaks when a prompt moves between models.
- [skill-fusion](https://github.com/MONEX-debug/skill-fusion) —
  combine two skills into one without conflicts.

If this slimmed your prompt and your bill, a star helps other
builders find the diet.

## License

MIT
