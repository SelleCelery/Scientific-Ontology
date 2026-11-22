#!/usr/bin/env python3
"""DN-6 must compare the published graph to its projection, not the audit graph."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_public_graph import public_projection
from check_dn6_release_gate import gate_data_checks


class DN6PublicGraphParityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'tools').mkdir()
        self.graph = {
            'schema_version': '0.1',
            'nodes': [
                {'id': 'doc:one', 'type': 'document', 'path': 'one.md'},
                {'id': 'observed:unlisted', 'type': 'observed_document', 'path': 'unlisted.md'},
                {'id': 'concept:one', 'type': 'concept'},
            ],
            'edges': [
                {'from': 'doc:one', 'to': 'concept:one', 'relation': 'uses'},
                {'from': 'observed:unlisted', 'to': 'doc:one', 'relation': 'links_to'},
            ],
            'diagnostics': {
                'observed_unregistered_documents': [
                    {'node_id': 'observed:unlisted', 'path': 'unlisted.md'}
                ],
            },
        }
        self.cfg = {'public_boundary': {
            'public_catalog_forbidden_keys': ['internal_only'],
            'public_graph_forbidden_top_level_keys': ['source', 'diagnostics'],
            'strong_relation_types_forbidden_from_provisional_documents': ['owns'],
        }}
        (self.root / 'tools' / 'docs_public_catalog.json').write_text('{}', encoding='utf-8')
        (self.root / 'tools' / 'docs_manifest.yml').write_text(yaml.safe_dump({'documents': []}), encoding='utf-8')
        (self.root / 'tools' / 'docs_graph.json').write_text(json.dumps(self.graph), encoding='utf-8')

    def check_parity(self, public: dict) -> dict:
        (self.root / 'tools' / 'docs_public_graph.json').write_text(json.dumps(public), encoding='utf-8')
        return {c['label']: c for c in gate_data_checks(self.root, self.cfg)}

    def test_valid_projection_passes_even_while_unregistered_gate_blocks(self) -> None:
        checks = self.check_parity(public_projection(self.graph))
        self.assertTrue(checks['public-graph-semantic-parity']['pass'])
        self.assertFalse(checks['no-unregistered-documents']['pass'])
        self.assertTrue(checks['public-graph-no-developer-top-level-data']['pass'])

    def test_missing_registered_document_fails(self) -> None:
        public = public_projection(self.graph)
        public['nodes'] = [n for n in public['nodes'] if n['id'] != 'doc:one']
        self.assertFalse(self.check_parity(public)['public-graph-semantic-parity']['pass'])

    def test_publishing_observed_document_fails(self) -> None:
        public = public_projection(self.graph)
        public['nodes'].append(self.graph['nodes'][1])
        self.assertFalse(self.check_parity(public)['public-graph-semantic-parity']['pass'])

    def test_dropping_public_edge_fails(self) -> None:
        public = public_projection(self.graph)
        public['edges'].clear()
        self.assertFalse(self.check_parity(public)['public-graph-semantic-parity']['pass'])

    def test_mutating_public_metadata_fails(self) -> None:
        public = public_projection(self.graph)
        public['relation_types'] = {'links_to': 'different'}
        self.assertFalse(self.check_parity(public)['public-graph-semantic-parity']['pass'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
