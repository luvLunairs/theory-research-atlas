"""Boundary, integrity and replay tests for the covering challenge."""

from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import cover_challenge as cover
from research_records import statement_digest


BASELINE = cover.CHECKER.with_name('known34.txt')
WORDS = BASELINE.read_text(encoding='ascii').splitlines()


class CoverChallengeTests(unittest.TestCase):
    def test_accepted_size_alone_and_coverage_alone_are_insufficient(self):
        self.assertTrue(cover._meets_target(33, 0))
        self.assertFalse(cover._meets_target(33, 1))
        self.assertFalse(cover._meets_target(34, 0))

        # The published control covers every word but exceeds the challenge limit.
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            self.assertEqual(cover.main([str(BASELINE)]), 1)
        result = json.loads(stdout.getvalue())
        self.assertEqual(result['ambient_words_checked'], 2187)
        self.assertEqual(result['code_size'], 34)
        self.assertEqual(result['covering_radius'], 2)
        self.assertEqual(result['uncovered_count'], 0)
        self.assertTrue(result['is_radius_2_cover'])
        self.assertFalse(result['passed'])
        self.assertEqual(result, cover.check_submission(WORDS[::-1]))
        self.assertEqual(result['normalized_sorted_code_sha256'],
                         '72a956c86e922cc73c6d67645ec3b3c939fc70928dd012c9ca8b012e78090c6b')

        shorter = cover.check_submission(WORDS[:-1])
        self.assertEqual(shorter['code_size'], 33)
        self.assertEqual(shorter['uncovered_count'], 27)
        self.assertFalse(shorter['passed'])

    def test_counts_agree_with_small_exact_examples(self):
        # One ball covers 1 + 7*2 + 21*4 points. Opposite centers have disjoint balls.
        for words, covered in [(['0000000'], 99), (['0000000', '2222222'], 198)]:
            result = cover.check_submission(words)
            self.assertEqual(result['uncovered_count'], 2187 - covered)
            self.assertFalse(result['passed'])

    def test_bad_data_rejected_before_checker_runs(self):
        with patch.object(cover, '_distance_report') as verifier:
            for value in (None, {}, (), '0000000', [], [False], [0], [['0']], WORDS + ['0000000'],
                          ['0012200'] * 2, ['000000'], ['00000000'], ['0000003'], ['000000\n'],
                          [' 000000'], ['\uff10000000'], ['0' * 10000], ['../data']):
                with self.subTest(value_type=type(value)), self.assertRaises(ValueError):
                    cover.check_submission(value)
            verifier.assert_not_called()

    def test_file_format_and_size_limit(self):
        directory = cover.ROOT / 'work'
        directory.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            path = Path(tmp) / 'code.txt'
            with self.assertRaises(ValueError):
                cover._read_words(Path(tmp))
            for ending in (b'\n', b'\r\n'):
                path.write_bytes(ending.join(w.encode() for w in WORDS) + ending)
                self.assertEqual(cover._read_words(path), WORDS)
            for raw in (b'', b'1234567', b'0000000\n\n', b'0000000\r', b'0000000\x00',
                        b'0000000\xff', b'0000000\n' * 35, b'0' * 10000):
                path.write_bytes(raw)
                with self.assertRaises(SystemExit) as stopped, redirect_stderr(io.StringIO()):
                    cover.main([str(path)])
                self.assertEqual(stopped.exception.code, 2)

    def test_integrity_and_disagreement_fail_closed(self):
        with patch.object(cover, 'CHECKER_SHA256', '0' * 64):
            with self.assertRaisesRegex(RuntimeError, 'digest mismatch'):
                cover.check_submission(WORDS)
            with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()) as stdout:
                self.assertEqual(cover.main([str(BASELINE)]), 3)
                self.assertEqual(stdout.getvalue(), '')
        with patch.object(cover, '_covered_count', return_value=2187):
            with self.assertRaisesRegex(RuntimeError, 'disagree'):
                cover.check_submission(WORDS[:-1])

    def test_specification_matches_current_card_and_retained_checker(self):
        spec = json.loads((cover.ROOT / 'data/verification-specs/VSPEC-CODE-202-01.json')
                          .read_text(encoding='utf-8'))
        card = json.loads((cover.ROOT / 'data/cards/Q-CODE-202.json').read_text(encoding='utf-8'))
        self.assertEqual(spec['problem_id'], card['id'])
        self.assertEqual(spec['statement_digest'], statement_digest(card))
        self.assertEqual(spec['method'], 'finite_construction')
        self.assertIn('scripts/cover_challenge.py', spec['checker']['source_artifacts'])
        self.assertIn(cover.CHECKER.relative_to(cover.ROOT).as_posix(), spec['checker']['source_artifacts'])


if __name__ == '__main__':
    unittest.main()
