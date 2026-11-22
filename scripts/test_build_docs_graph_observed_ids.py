#!/usr/bin/env python3
"""Regression: Japanese observed Markdown paths retain distinct graph identities."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_docs_graph import GraphBuilder, make_observed_node, observed_path_key
from build_docs_index import fallback_doc_id


class ObservedNodeIdentityTests(unittest.TestCase):
    FIRST = '01_Sat_Truth/Transcendent_Source/応用形而上学体系_生成記録稿.md'
    SECOND = '01_Sat_Truth/Transcendent_Source/応用形而上学体系_解説書.md'

    def test_japanese_paths_have_distinct_stable_ids(self) -> None:
        self.assertEqual(fallback_doc_id(self.FIRST), fallback_doc_id(self.SECOND))
        first = observed_path_key(self.FIRST)
        second = observed_path_key(self.SECOND)
        self.assertNotEqual(first, second)
        self.assertEqual(first, observed_path_key(self.FIRST))
        self.assertEqual(second, observed_path_key(self.SECOND))

    def test_both_files_are_preserved_as_observed_nodes_and_diagnostics(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            for rel in (self.FIRST, self.SECOND):
                file = root / rel
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text('# Title\n', encoding='utf-8')
            builder = GraphBuilder(root)
            ids = [make_observed_node(builder, root, rel) for rel in (self.FIRST, self.SECOND)]
            self.assertEqual(len(set(ids)), 2)
            self.assertEqual(len(builder.nodes), 2)
            self.assertEqual(len(builder.diagnostics['observed_unregistered_documents']), 2)
            self.assertEqual({node['path'] for node in builder.nodes.values()}, {self.FIRST, self.SECOND})
            self.assertTrue(all(node['identity_source'] == 'path_fallback_sha256' for node in builder.nodes.values()))
            self.assertEqual(make_observed_node(builder, root, self.FIRST), ids[0])
            self.assertEqual(len(builder.diagnostics['observed_unregistered_documents']), 2)

    def test_hash_collision_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            first = root / self.FIRST
            first.parent.mkdir(parents=True, exist_ok=True)
            first.write_text('# Title\n', encoding='utf-8')
            builder = GraphBuilder(root)
            make_observed_node(builder, root, self.FIRST)
            with patch('build_docs_graph.observed_path_key', return_value=observed_path_key(self.FIRST)):
                with self.assertRaisesRegex(ValueError, 'Observed document ID collision'):
                    make_observed_node(builder, root, self.SECOND)


if __name__ == '__main__':
    unittest.main(verbosity=2)
