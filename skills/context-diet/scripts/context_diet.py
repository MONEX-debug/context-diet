#!/usr/bin/env python3
"""Put a bloated prompt or context file on a diet.

Estimates tokens, finds repeated lines/paragraphs, reports the
longest sections and oversized code/example blocks, and suggests
cuts with estimated savings. It never edits the file: cuts are
suggestions for a human to approve, because only you know which
repetition is load-bearing.

Token counts are ESTIMATES (roughly 4 characters or 0.75 words per
token for English text), clearly labelled as such. Real tokenizers
differ per model.

Stdlib-only, read-only, no network.

Example:
  python3 context_diet.py prompt.txt
  python3 context_diet.py SKILL.md --top 5
"""

import argparse
import re
import sys
from collections import Counter

DEAD_MARKERS = ("todo", "deprecated", "old version", "legacy",
                "no longer", "remove this", "placeholder")


def estimate_tokens(text):
    """Rough token estimate: average of chars/4 and words/0.75."""
    if not text.strip():
        return 0
    by_chars = len(text) / 4
    by_words = len(text.split()) / 0.75
    return round((by_chars + by_words) / 2)


def duplicate_lines(text, min_chars=25):
    """Repeated non-trivial lines with count and estimated saving."""
    lines = [line.strip() for line in text.splitlines()]
    counts = Counter(line for line in lines if len(line) >= min_chars)
    dupes = []
    for line, count in counts.most_common():
        if count > 1:
            dupes.append({
                "line": line,
                "count": count,
                "saving_tokens": estimate_tokens(line) * (count - 1),
            })
    return dupes


def duplicate_paragraphs(text, min_chars=80):
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text)
                  if len(p.strip()) >= min_chars]
    counts = Counter(" ".join(p.split()) for p in paragraphs)
    return [{"paragraph": p[:80] + ("…" if len(p) > 80 else ""),
             "count": c,
             "saving_tokens": estimate_tokens(p) * (c - 1)}
            for p, c in counts.most_common() if c > 1]


def sections(text):
    """Split by markdown headings; report estimated tokens per section."""
    parts = re.split(r"^(#{1,3}\s+.+)$", text, flags=re.MULTILINE)
    result = []
    if parts and parts[0].strip():
        result.append(("(preamble)", parts[0]))
    for i in range(1, len(parts) - 1, 2):
        result.append((parts[i].strip("# ").strip(), parts[i + 1]))
    return [{"title": title, "tokens": estimate_tokens(body),
             "chars": len(body)} for title, body in result]


def code_blocks(text):
    blocks = re.findall(r"```[^\n]*\n(.*?)```", text, flags=re.DOTALL)
    return [{"tokens": estimate_tokens(b), "lines": b.count("\n") + 1}
            for b in blocks]


def dead_instruction_candidates(text):
    found = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        low = line.lower()
        if any(marker in low for marker in DEAD_MARKERS):
            found.append({"line": lineno, "text": line.strip()[:100]})
    return found


def diet_report(text, top=5):
    total = estimate_tokens(text)
    dup_lines = duplicate_lines(text)
    dup_paras = duplicate_paragraphs(text)
    secs = sorted(sections(text), key=lambda s: -s["tokens"])
    blocks = sorted(code_blocks(text), key=lambda b: -b["tokens"])
    dead = dead_instruction_candidates(text)
    # Paragraph savings already include their lines; avoid double count
    # by reporting both but totalling only the larger category.
    line_saving = sum(d["saving_tokens"] for d in dup_lines)
    para_saving = sum(d["saving_tokens"] for d in dup_paras)
    saving = max(line_saving, para_saving)

    lines = [
        "# Context diet report",
        "",
        "Estimated size: ~%d tokens (%d chars, %d words). "
        "Estimate only — real tokenizers differ per model."
        % (total, len(text), len(text.split())),
        "Estimated saving from de-duplication alone: ~%d tokens (%s)."
        % (saving, "%.0f%%" % (saving / total * 100) if total else "0%"),
        "",
        "## Longest sections",
    ]
    for sec in secs[:top]:
        lines.append("- %s: ~%d tokens" % (sec["title"], sec["tokens"]))
    if not secs:
        lines.append("- (no headings found; add structure before cutting)")
    lines += ["", "## Repeated lines (%d)" % len(dup_lines)]
    for dupe in dup_lines[:top]:
        lines.append("- x%d (~%d tokens saved): %s"
                     % (dupe["count"], dupe["saving_tokens"],
                        dupe["line"][:90]))
    if not dup_lines:
        lines.append("- (none)")
    lines += ["", "## Repeated paragraphs (%d)" % len(dup_paras)]
    for dupe in dup_paras[:top]:
        lines.append("- x%d (~%d tokens saved): %s"
                     % (dupe["count"], dupe["saving_tokens"],
                        dupe["paragraph"]))
    if not dup_paras:
        lines.append("- (none)")
    lines += ["", "## Code/example blocks (%d)" % len(blocks)]
    for block in blocks[:top]:
        lines.append("- ~%d tokens, %d lines%s"
                     % (block["tokens"], block["lines"],
                        " — oversized example? trim to the instructive part"
                        if block["tokens"] > 400 else ""))
    if not blocks:
        lines.append("- (none)")
    lines += ["", "## Possibly dead instructions (%d)" % len(dead)]
    for item in dead[:top]:
        lines.append("- line %d: %s" % (item["line"], item["text"]))
    if not dead:
        lines.append("- (none flagged; still read for stale rules)")
    lines += [
        "",
        "Cut order: duplicates first, dead instructions second, "
        "oversized examples third, longest sections last. Re-test "
        "behaviour after cutting: repetition is sometimes load-bearing.",
    ]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Estimate tokens and find cuts in a bloated prompt.")
    parser.add_argument("path", help="prompt/context file to analyse")
    parser.add_argument("--top", type=int, default=5,
                        help="rows per report section (default 5)")
    args = parser.parse_args(argv)
    with open(args.path, "r", encoding="utf-8") as handle:
        print(diet_report(handle.read(), top=args.top))
    return 0


if __name__ == "__main__":
    sys.exit(main())
