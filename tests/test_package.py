"""Verify a movable skill bundle without a host project or sibling skills."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class BundleTests(unittest.TestCase):
    def test_all_resources_reachable_inside_skill(self):
        pending = [ROOT / "SKILL.md"]
        seen = set()
        while pending:
            path = pending.pop()
            if path in seen:
                continue
            seen.add(path)
            if path.suffix != ".md":
                continue
            for href in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if href.startswith(("https://", "#")):
                    continue
                local = Path(href.split("#")[0])
                self.assertFalse(local.is_absolute(), f"{path}: {href}")
                target = (path.parent / local).resolve()
                self.assertIn(ROOT, target.parents, f"{path}: {href} escapes skill")
                self.assertTrue(target.is_file(), f"{path}: missing {href}")
                pending.append(target)

        for directory, pattern in (("assets", "*.md"), ("references", "*.md"),
                                   ("scripts", "*.py")):
            for resource in (ROOT / directory).rglob(pattern):
                self.assertIn(resource, seen, f"Unreachable resource: {resource}")


if __name__ == "__main__":
    unittest.main()
