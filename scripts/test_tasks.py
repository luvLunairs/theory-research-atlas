"""Exercise task references, revision binding and offline selection."""
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
from io import StringIO
import json
import unittest
from unittest.mock import patch

import tasks


class TaskPoolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = tasks.load_tasks()
        cls.by_id = {r['id']: r for r in cls.rows}
        cls.candidates = {c['id']: c for c in
                          json.loads((tasks.ROOT / 'data/candidates.json').read_bytes())}

    def query(self, *args):
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(tasks.main(['--format', 'json', *args]), 0)
        return json.loads(output.getvalue())

    def test_exact_challenge_matches_card(self):
        row = self.by_id['TASK-CODE-202-01']
        self.assertEqual(row['kind'], 'research')
        self.assertEqual(row['target'], 'docs/cards/Q-CODE-202.md#problem')
        self.assertEqual(row['goal'], 'Find at most 33 distinct length-7 words over {0,1,2} '
                         'such that every ternary word of length 7 is within Hamming distance '
                         '2 of at least one of them.')
        card = (tasks.ROOT / 'data/cards/Q-CODE-202.json').read_bytes()
        self.assertIn('at most 33', json.loads(card)['target'])

    def test_bad_metadata_never_enters_the_pool(self):
        row = self.by_id['TASK-CODE-202-01']
        for change in ({'id': 'TASK-CODE-000-01'}, {'problem_id': 'Q-MATH-430'},
                       {'methods': []}, {'methods': ['a', 'a']}, {'evidence': ' '},
                       {'kind': 'approved'}, {'status': 'active'}, {'parallel': 1},
                       {'difficulty': 'unknown'}, {'other': True}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                tasks.validate_tasks([row | change], self.candidates)
        with self.assertRaisesRegex(ValueError, 'duplicate task ID'):
            tasks.validate_tasks([row, row], self.candidates)
        with self.assertRaisesRegex(ValueError, 'Duplicate field'):
            json.loads('{"id":"x","id":"y"}', object_pairs_hook=tasks.unique_fields)

    def test_only_active_research_requires_open_evidence(self):
        row = self.by_id['TASK-CODE-202-01']
        for status in ('resolved', 'disproved', 'unverified', 'known_result'):
            candidates = {row['problem_id']: {'kind': 'literature_open', 'status': status}}
            with self.assertRaisesRegex(ValueError, 'pause research'):
                tasks.validate_tasks([row | {'status': 'available'}], candidates)
            tasks.validate_tasks([row | {'status': 'paused'}], candidates)

    def test_rejects_missing_mismatched_and_unsafe_targets(self):
        row = self.by_id['TASK-CODE-202-01']
        for target in ('docs/cards/Q-MATH-203.md#problem', 'docs/cards/Q-CODE-202.md#missing',
                       '../README.md', 'https://example.org/test.md'):
            with self.subTest(target=target), self.assertRaises(ValueError):
                tasks.validate_tasks([row | {'target': target}], self.candidates)
        draft = self.by_id['TASK-CODE-202-02']
        for change in ({'target_sha256': '0' * 64}, {'target': 'research/../AGENTS.md#x'},
                       {'id': 'TASK-MATH-430-99', 'problem_id': 'Q-MATH-430'}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                tasks.validate_tasks([draft | change], self.candidates)

    def test_version_binds_file_bytes_and_fields_but_ignores_key_order(self):
        row = self.by_id['TASK-CODE-202-01']
        raw = (tasks.ROOT / row['target'].split('#')[0]).read_bytes()
        header = json.dumps(row, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
        digest = sha256(header.encode() + b'\n' + raw).hexdigest()
        self.assertEqual(tasks.task_version(dict(reversed(row.items()))), digest)
        self.assertNotEqual(tasks.task_version(row | {'goal': 'Changed'}), digest)
        with patch.object(tasks.Path, 'read_bytes', return_value=raw + b'\n'):
            self.assertNotEqual(tasks.task_version(row), digest)

    def test_cli_json_has_reusable_versions(self):
        rows = self.query('--status', 'all')
        self.assertEqual(len(rows), len(self.rows))
        for row in rows:
            self.assertEqual(row['version'], tasks.task_version(row))
            row.pop('version')
            self.assertEqual(row, self.by_id[row['id']])

    def test_next_uses_only_matching_tasks_without_claiming(self):
        row = self.by_id['TASK-MODEL-204-02'] | {'status': 'available'}
        paused = self.by_id['TASK-FORMAL-104-01'] | {'status': 'paused'}
        with patch.object(tasks, 'load_tasks', return_value=[paused, row]):
            self.assertEqual(self.query('--next', '--kind', 'source')[0]['id'], row['id'])
            self.assertEqual(self.query('--limit', '1', '--status', 'all')[0]['id'], paused['id'])
            self.assertEqual(self.query('--next', '--skip', row['id']), [])
            self.assertEqual(self.query('--id', paused['id']), [])
            self.assertEqual(self.query('--kind', 'research'), [])
            self.assertEqual(self.query('--difficulty', 'high'), [])
            self.assertEqual(row['status'], 'available')

    def test_cli_reports_invalid_requests(self):
        for args in (['--id', 'missing'], ['--skip', 'typo'], ['--limit', '0']):
            with self.subTest(args=args), redirect_stderr(StringIO()), self.assertRaises(SystemExit) as stop:
                tasks.main(args)
            self.assertEqual(stop.exception.code, 2)


if __name__ == '__main__':
    unittest.main()
