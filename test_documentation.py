"""Check the Markdown conventions used by AAC without network access."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills/aac-collaborate"
GUIDE = ROOT / "USER_GUIDE.md"
PATTERNS = SKILL / "references/patterns.md"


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

    def test_pattern_catalogs(self):
        guide, reference = read(GUIDE), read(PATTERNS)
        names = re.findall(r"^### (\d+\. .+)$", guide, re.M)
        self.assertEqual(len(names), 16)
        self.assertEqual(names, re.findall(r"^## (\d+\. .+)$", reference, re.M))
        families = ["Execution", "Exploration", "Synthesis and selection",
                    "Verification and improvement", "Coordination", "Adaptation"]
        for text in (guide, reference, read(SKILL / "SKILL.md")):
            for family in families:
                self.assertEqual(text.count(f"| {family} |"), 1, family)
        for number, name in enumerate(names, 1):
            self.assertTrue(name.startswith(f"{number}. "))
            link = f"[{name.split('. ', 1)[1]}](#{slug(name)})"
            for text in (guide, reference):
                self.assertEqual(text.count(link), 1, name)
        self.assertEqual(re.findall(r"^\| .*\]\(#.*$", guide, re.M),
                         re.findall(r"^\| .*\]\(#.*$", reference, re.M))

    def test_skill_metadata_and_navigation(self):
        skill = read(SKILL / "SKILL.md")
        self.assertTrue(skill.startswith("---\n"))
        metadata = skill.split("---\n", 2)[1]
        self.assertIn(f"name: {SKILL.name}\n", metadata)
        self.assertRegex(metadata, r"(?m)^description: \S")
        for path in (SKILL / "references").glob("*.md"):
            self.assertIn(f"]({path.relative_to(SKILL).as_posix()})", skill)
            self.assertIn(f"]({path.relative_to(ROOT).as_posix()})", read(ROOT / "README.md"))
