"""Check the Markdown conventions used by AAC without network access."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills/aac-collaborate"


def read(path):
    return path.read_text(encoding="utf-8")


def headings(text):
    return re.findall(r"^#{1,6} (.+)$", text, re.M)


def slug(label):
    return re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")


class DocumentationTests(unittest.TestCase):
    def test_local_links(self):
        docs = [*ROOT.glob("*.md")]
        for folder in ("skills", "examples", "experiments"):
            docs.extend((ROOT / folder).rglob("*.md"))
        for doc in docs:
            text = read(doc)
            self.assertEqual(len(re.findall(r"^ *```", text, re.M)) % 2, 0, doc)
            prose = re.sub(r"^ *```.*?^ *``` *$", "", text, flags=re.M | re.S)
            for link in re.findall(r"\]\(([^)]+)\)", prose):
                if re.match(r"[a-zA-Z]+:", link):
                    continue
                path, _, anchor = link.partition("#")
                target = (doc.parent / path).resolve() if path else doc
                with self.subTest(doc=doc.name, link=link):
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists())
                    if anchor:
                        self.assertIn(anchor, {slug(h) for h in headings(read(target))})

    def test_optional_references_are_reachable(self):
        core = read(SKILL / "SKILL.md")
        references = list((SKILL / "references").glob("*.md"))
        self.assertTrue(references, "Missing optional skill references")
        for path in references:
            self.assertIn(f"]({path.relative_to(SKILL).as_posix()})", core)

    def test_skill_omits_trial_examples(self):
        # Check the whole installed package, including optional handoffs.
        hints = ("imports.py", "retried imports", "feed.py", "paginated feed",
                 "composed-investigation.md", "experiments/retries", "experiments/pagination")
        for path in SKILL.rglob("*.md"):
            text = read(path).lower()
            for hint in hints:
                with self.subTest(path=path, hint=hint):
                    self.assertNotIn(hint, text)

    def test_skill_metadata(self):
        skill = read(SKILL / "SKILL.md")
        self.assertTrue(skill.startswith("---\n"))
        metadata = skill.split("---\n", 2)[1]
        self.assertIn(f"name: {SKILL.name}\n", metadata)
        self.assertRegex(metadata, r"(?m)^description: \S")
