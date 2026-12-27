"""Screen a proposed cover for the 33-word challenge in Q-CODE-202.

A passing list contains at most 33 distinct seven-digit ternary words.
Every ternary word of length seven must differ from some listed word in
at most two positions. A 34-word list is allowed only as a control.

For VSPEC-CODE-202-01, use the retained sources in a clean checkout with
CPython 3.12.16 and its standard library. Run offline with
python -I -B scripts/cover_challenge.py FILE
and keep the input bytes, JSON, exit status, revision and runtime version.
FILE is a local ASCII file with one word per line (LF or CRLF). Exit 0
requires a pass. Exit 1 means the list misses the target, 2 rejects the
input, and 3 signals a checker failure. No exit status grants a review.
"""

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / 'research/K3-7-2-PROOF-20261020/proof/check_cover.py'
CHECKER_SHA256 = '2b8f7cc9552e3b3bbff141105655804fdb02eed32d7795ab6bb13bd7ffba82d6'
MAX_BYTES = 34 * 9


def _distance_report(words):
    """Run only the pinned checker, without reopening the file or loading cached bytecode."""
    try:
        source = CHECKER.read_bytes()
    except OSError as exc:
        raise RuntimeError('Coverage checker unavailable.') from exc
    if hashlib.sha256(source).hexdigest() != CHECKER_SHA256:
        raise RuntimeError('Coverage checker digest mismatch.')
    module = {'__name__': 'check_cover'}
    exec(compile(source, str(CHECKER), 'exec'), module)
    return module['check_code'](words)


def _covered_count(words):
    """Independently count a union of balls by replacing any two coordinates."""
    points = set()
    for word in words:
        for i, j in itertools.combinations(range(7), 2):
            for a, b in itertools.product('012', repeat=2):
                # A replacement can keep the original digit, covering distances 0 and 1.
                points.add(word[:i] + a + word[i+1:j] + b + word[j+1:])
    return len(points)


def _meets_target(size, uncovered):
    return 1 <= size <= 33 and uncovered == 0


def validate_words(words: list[str]) -> None:
    """Check input structure without running the coverage calculation."""
    if type(words) is not list or not 1 <= len(words) <= 34:
        raise ValueError('Expected a list of 1 to 34 words.')
    if any(type(w) is not str or len(w) != 7 or not re.fullmatch('[012]{7}', w) for w in words):
        raise ValueError('Each word must contain exactly seven digits from 0, 1 and 2.')
    if len(set(words)) != len(words):
        raise ValueError('Duplicate words are not allowed.')


def check_submission(words: list[str]) -> dict:
    """Check a bounded list of literal words. No paths or commands are accepted."""
    validate_words(words)
    report = _distance_report(words)
    uncovered = 2187 - _covered_count(words)
    if (report['code_size'] != len(words) or report['ambient_words_checked'] != 2187
            or report['uncovered_count'] != uncovered
            or report['is_radius_2_cover'] != (uncovered == 0)
            or (report['covering_radius'] <= 2) != (uncovered == 0)):
        raise RuntimeError('The coverage checks disagree.')
    canonical = ('\n'.join(sorted(words)) + '\n').encode('ascii')
    return {
        'passed': _meets_target(len(words), uncovered),
        'code_size': len(words),
        'ambient_words_checked': report['ambient_words_checked'],
        'is_radius_2_cover': report['is_radius_2_cover'],
        'covering_radius': report['covering_radius'],
        'uncovered_count': uncovered,
        'normalized_sorted_code_sha256': hashlib.sha256(canonical).hexdigest(),
    }


def _read_words(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError('Use a regular local file.')
    with path.open('rb') as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES or not re.fullmatch(rb'(?:[012]{7}\r?\n){0,33}[012]{7}(?:\r?\n)?', raw):
        raise ValueError('Use 1 to 34 lines with one seven-digit ternary word per line.')
    return raw.decode('ascii').splitlines()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    args = parser.parse_args(argv)
    try:
        report = check_submission(_read_words(args.file))
    except OSError:
        parser.error('Cannot read the input file.')
    except ValueError as exc:
        parser.error(str(exc))
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 3
    print(json.dumps(report, sort_keys=True))
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
