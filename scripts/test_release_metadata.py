"""Run with python -m unittest discover -s scripts -p 'test_*.py'."""
import tempfile
import unittest
from pathlib import Path
from release_metadata import is_milestone, read_version, milestone_notes

def narrative(v, title, completed, entering):
    return f"""## {v} — {title}

Completed chapter: {completed}
Entering chapter: {entering}
Date: 2026-12-18

### Summary
Complete.

### Development decisions
Decisions.

### Worked problems and media
Problems.

### Verification
Checked.

### Continuation
Next work.
"""

class ReleaseTests(unittest.TestCase):
    def test_versions(self):
        for v in ("0.1.00", "0.15.00", "1.2.00"): self.assertTrue(is_milestone(v))
        for v in ("0.0.00", "0.0.01", "0.1.09", "0.2.99"): self.assertFalse(is_milestone(v))
        for v in ("0.1.0", "0.01.00", "v0.1.00", "0.1.100"):
            with self.assertRaises(ValueError): is_milestone(v)

    def test_transition_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/"Design").mkdir()
            n=root/"Design/DEVELOPMENT_NARRATIVE.md"
            preamble=narrative("0.1.00","Preamble: Mathematical Foundations complete → Chapter 1: Limits and Continuity",0,1)
            limits=narrative("0.2.00","Chapter 1: Limits and Continuity complete → Chapter 2: Differentiation",1,2)
            n.write_text("# Narrative\n\n"+limits+"\n"+preamble,encoding="utf-8")
            (root/"VERSION").write_text("0.2.00\n")
            self.assertEqual(read_version(root),"0.2.00")
            title,notes=milestone_notes("0.2.00",root)
            self.assertEqual(title,"v0.2.00 — Chapter 1: Limits and Continuity complete → Chapter 2: Differentiation")
            self.assertIn("Completed chapter: 1",notes)
            self.assertNotIn("Completed chapter: 0",notes)
            title,notes=milestone_notes("0.1.00",root)
            self.assertIn("Preamble: Mathematical Foundations complete",title)
            self.assertIn("Entering chapter: 1",notes)
            for invalid in [
                limits.replace("Completed chapter: 1","Completed chapter: 2"),
                limits.replace("Entering chapter: 2","Entering chapter: 3"),
                limits.replace("Chapter 1:", "Chapter 4:"),
                limits.replace("→ Chapter 2:", "→ Chapter 3:"),
                limits.replace("Date: 2026-12-18","Date: 2026-02-30"),
                limits.replace("Checked.",""),
                limits+"\n"+limits,
                limits+"\n## 0.2.00 — invalid duplicate\n",
                limits.replace("Completed chapter: 1","Completed chapter: 1\nCompleted chapter: 1"),
            ]:
                n.write_text(invalid,encoding="utf-8")
                with self.assertRaises(ValueError): milestone_notes("0.2.00",root)

if __name__=="__main__":
    unittest.main()
