import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.join(os.path.dirname(__file__), "..", "skills",
                 "context-diet", "scripts"),
)

import context_diet  # noqa: E402

BLOATED = """# Assistant

Always answer in a friendly and helpful tone at all times.
Always answer in a friendly and helpful tone at all times.
Always answer in a friendly and helpful tone at all times.

## Examples

```text
""" + "example line with plenty of repeated filler text here\n" * 60 + """```

## Old rules

TODO: remove this section, it describes the deprecated workflow.
"""

CLEAN = "# Assistant\n\nAnswer briefly.\n\n## Format\n\nUse a table.\n"


class DietTests(unittest.TestCase):
    def test_token_estimate_is_positive_and_scales(self):
        small = context_diet.estimate_tokens("hello world")
        big = context_diet.estimate_tokens("hello world " * 100)
        self.assertGreater(small, 0)
        self.assertGreater(big, small * 50)
        self.assertEqual(context_diet.estimate_tokens("   "), 0)

    def test_duplicate_lines_found_with_saving(self):
        dupes = context_diet.duplicate_lines(BLOATED)
        self.assertEqual(len(dupes), 2)  # tone line x3, filler line x60
        tone = [d for d in dupes if "friendly" in d["line"]][0]
        self.assertEqual(tone["count"], 3)
        self.assertGreater(dupes[0]["saving_tokens"], 0)

    def test_sections_reported_longest_first_in_report(self):
        secs = context_diet.sections(BLOATED)
        titles = [s["title"] for s in secs]
        self.assertIn("Examples", titles)
        report = context_diet.diet_report(BLOATED)
        self.assertIn("Longest sections", report)
        self.assertIn("Estimate only", report)

    def test_oversized_code_block_flagged(self):
        blocks = context_diet.code_blocks(BLOATED)
        self.assertEqual(len(blocks), 1)
        self.assertGreater(blocks[0]["tokens"], 400)
        self.assertIn("oversized example",
                      context_diet.diet_report(BLOATED))

    def test_dead_instructions_flagged(self):
        dead = context_diet.dead_instruction_candidates(BLOATED)
        self.assertEqual(len(dead), 1)
        self.assertIn("deprecated", dead[0]["text"])

    def test_clean_prompt_reports_no_duplicates(self):
        self.assertEqual(context_diet.duplicate_lines(CLEAN), [])
        self.assertIn("Repeated lines (0)",
                      context_diet.diet_report(CLEAN))


if __name__ == "__main__":
    unittest.main()
