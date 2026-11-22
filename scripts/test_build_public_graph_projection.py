#!/usr/bin/env python3
"""Public graph projection must not publish unregistered observed documents."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_public_graph import public_projection


class PublicGraphProjectionTests(unittest.TestCase):
    def test_unregistered_nodes_and_edges_are_not_published(self) -> None:
        original = {
            'schema_version': '1',
            'source': {'sha256': 'private'},
            'diagnostics': {'observed_unregistered_documents': [{'path': 'secret.md'}]},
            'nodes': [
                {'id': 'doc:public', 'type': 'document', 'path': 'public.md'},
                {'id': 'observed:secret', 'type': 'observed_document', 'path': 'secret.md'},
                {'id': 'concept:one', 'type': 'concept'},
            ],
            'edges': [
                {'from': 'doc:public', 'to': 'concept:one', 'relation': 'uses'},
                {'from': 'observed:secret', 'to': 'concept:one', 'relation': 'uses'},
                {'from': 'concept:one', 'to': 'observed:secret', 'relation': 'mentions'},
            ],
        }
        before = json.dumps(original, sort_keys=True)
        result = public_projection(original)
        self.assertEqual([n['id'] for n in result['nodes']], ['doc:public', 'concept:one'])
        self.assertEqual(len(result['edges']), 1)
        self.assertEqual(result['edges'][0]['from'], 'doc:public')
        self.assertNotIn('source', result)
        self.assertNotIn('diagnostics', result)
        self.assertEqual(before, json.dumps(original, sort_keys=True))

    def test_public_document_nodes_are_unchanged(self) -> None:
        result = public_projection({'nodes': [{'id': 'doc:a', 'type': 'document', 'path': 'a.md'}], 'edges': []})
        self.assertEqual(result['nodes'][0]['path'], 'a.md')


if __name__ == '__main__':
    unittest.main(verbosity=2)
