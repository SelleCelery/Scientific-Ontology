#!/usr/bin/env python3
"""Regression tests for footnotes and published-release path attestation."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_public_format import check_release_state_consistency, extract_markdown_links


class PublicFormatHistoryTests(unittest.TestCase):
    def test_footnote_definition_is_not_a_link(self) -> None:
        text = (
            "This has a footnote[^basis].\n\n"
            "[^basis]: Ordinary Japanese text with `inline code` and spaces.\n"
            "[documentation]: docs/source.md\n"
            "[inline](docs/target.md)\n"
        )
        self.assertEqual(
            sorted((target, image) for target, _, image in extract_markdown_links(text)),
            [("docs/source.md", False), ("docs/target.md", False)],
        )

    def test_published_snapshot_keeps_old_paths_after_move(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._make_published_release(root)
            (root / "old.txt").rename(root / "new.txt")
            (root / "old.en.txt").rename(root / "new.en.txt")
            issues, checked = check_release_state_consistency(root, None)
            self.assertEqual(checked, 2)
            self.assertFalse(issues, [(i.code, i.message) for i in issues])

    def test_published_missing_in_tag_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._make_published_release(root)
            (root / "old.txt").unlink()
            # A different release tag cannot certify the claimed release.
            self._git(root, "tag", "-d", "v5.1.1")
            self._git(root, "tag", "v5.1.2")
            issues, _ = check_release_state_consistency(root, None)
            self.assertEqual([i.code for i in issues], ["PUBLISHED_RELEASE_TAG_UNAVAILABLE"])

    def test_published_invalid_path_is_not_silently_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._make_published_release(root)
            content = (root / "90_Repository_Governance/Release_Update/release_state.yml").read_text(encoding="utf-8")
            (root / "90_Repository_Governance/Release_Update/release_state.yml").write_text(
                content.replace("path: old.txt", "path: never-published.txt"), encoding="utf-8"
            )
            issues, _ = check_release_state_consistency(root, None)
            self.assertEqual([i.code for i in issues], ["PUBLISHED_RELEASE_INCLUDED_PATH_NOT_FOUND"])

    @staticmethod
    def _git(root: Path, *args: str) -> None:
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)

    def _make_published_release(self, root: Path) -> None:
        self._git(root, "init", "-q")
        (root / "old.txt").write_text("old", encoding="utf-8")
        (root / "old.en.txt").write_text("en", encoding="utf-8")
        loc = root / "90_Repository_Governance/Release_Update/release_state.yml"
        loc.parent.mkdir(parents=True)
        loc.write_text('''release:
  version: "5.1.1"
  status: "published"
public_scope:
  guaranteed_inclusions:
    - id: test
      status: included
      path: old.txt
      english_commensuration: old.en.txt
''', encoding="utf-8")
        self._git(root, "add", ".")
        subprocess.run(
            ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "snapshot"],
            check=True, capture_output=True,
        )
        self._git(root, "tag", "v5.1.1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
