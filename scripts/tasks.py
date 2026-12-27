"""Find a research, review, reproduction or source task in the local atlas."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import random
import re
import sys

from check_docs import heading_anchors


ROOT = Path(__file__).resolve().parents[1]
KINDS = ('research', 'review', 'reproduction', 'source')
STATUSES = ('available', 'paused', 'closed')
DIFFICULTIES = ('low', 'medium', 'high')
TEXT = {'id', 'problem_id', 'kind', 'status', 'title', 'target', 'goal', 'evidence',
        'resources', 'difficulty', 'verification'}


def unique_fields(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise ValueError('Duplicate field in task data')
    return record


def check_target(row, root):
    """Match cards to problem IDs and lock reviews to retained artifacts."""
    task, problem = row['id'], row['problem_id']
    name, _, anchor = row['target'].partition('#')
    research = name.startswith('research/')
    if research:
        if not re.fullmatch(r'research/(?:[A-Za-z0-9_-]+/)+[A-Za-z0-9_-]+\.md', name):
            raise ValueError(f'{task}: invalid research path')
        readme = (root / 'research' / name.split('/')[1] / 'README.md').resolve()
        if (not readme.is_relative_to(root) or not readme.is_file()
                or f'{problem}.md' not in readme.read_text(encoding='utf-8')):
            raise ValueError(f'{task}: research package must link the problem')
    elif name != f'docs/cards/{problem}.md':
        raise ValueError(f'{task}: expected the matching card or a research artifact')

    path = (root / name).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f'{task}: missing or unsafe target')
    content = path.read_bytes()
    if anchor not in heading_anchors(content.decode('utf-8')):
        raise ValueError(f'{task}: missing section in {name}')
    if research and row.get('target_sha256') != sha256(content).hexdigest():
        raise ValueError(f'{task}: research artifact changed or missing target_sha256')
    return content


def task_version(task, root=ROOT):
    """Bind the instructions and the entire linked file to one reproducible revision."""
    row = {key: value for key, value in task.items() if key != 'version'}
    header = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return sha256(header.encode('utf-8') + b'\n' + check_target(row, root)).hexdigest()


def validate_tasks(rows, candidates, root=ROOT):
    if not isinstance(rows, list) or not rows:
        raise ValueError('Expected a nonempty array in data/tasks.json')
    seen = set()
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not all(
                isinstance(row.get(k), str) and row[k].strip() for k in TEXT):
            raise ValueError(f'Task {i}: missing or invalid text field')
        task, problem = row['id'], row['problem_id']
        fields = TEXT | {'methods', 'parallel'}
        if row['target'].startswith('research/'):
            fields.add('target_sha256')
        if set(row) != fields or type(row['parallel']) is not bool:
            raise ValueError(f'{task}: unexpected fields or invalid parallel flag')
        if task in seen or not re.fullmatch(r'TASK-[A-Z]+-[0-9]{3}-[0-9]{2}', task):
            raise ValueError(f'{task}: invalid or duplicate task ID')
        seen.add(task)
        if problem != 'Q-' + task[5:-3] or problem not in candidates:
            raise ValueError(f'{task}: problem ID is inconsistent or unknown')
        for key, allowed in [('kind', KINDS), ('status', STATUSES), ('difficulty', DIFFICULTIES)]:
            if row[key] not in allowed:
                raise ValueError(f'{task}: invalid {key}')
        methods = row['methods']
        if (not isinstance(methods, list) or not methods
                or not all(isinstance(m, str) and m.strip() for m in methods)
                or len(methods) != len(set(methods))):
            raise ValueError(f'{task}: expected distinct method names')
        if row['kind'] == 'research' and row['status'] == 'available':
            entry = candidates[problem]
            if (entry['kind'] != 'literature_open'
                    or entry['status'] not in ('source_reports_open', 'open_after_scoped_check')):
                raise ValueError(f'{task}: pause research until the problem status is checked')
        check_target(row, root)


def load_tasks(root=ROOT):
    """Validate the entire pool before offering a task."""
    rows = json.loads((root / 'data/tasks.json').read_bytes(), object_pairs_hook=unique_fields)
    candidates = json.loads((root / 'data/candidates.json').read_bytes())
    validate_tasks(rows, {c['id']: c for c in candidates}, root)
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kind', choices=KINDS)
    parser.add_argument('--difficulty', choices=DIFFICULTIES, help='Editorial estimate for this task')
    parser.add_argument('--status', choices=(*STATUSES, 'all'), default='available')
    parser.add_argument('--id', help='Exact task ID')
    parser.add_argument('--skip', action='append', default=[], metavar='ID',
                        help='Exclude a task already seen (repeatable)')
    parser.add_argument('--format', choices=('text', 'json'), default='text')
    count = parser.add_mutually_exclusive_group()
    count.add_argument('--limit', type=int, help='Maximum results in catalog order')
    count.add_argument('--next', action='store_true', help='Suggest a random match without claiming it')
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    try:
        rows = load_tasks()
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    ids = {row['id'] for row in rows}
    for task in [*args.skip, args.id]:
        if task is not None and task not in ids:
            parser.error(f'Unknown task ID: {task}')
    matches = [r for r in rows if r['id'] not in args.skip
               and (args.status == 'all' or r['status'] == args.status)
               and (not args.id or r['id'] == args.id)
               and (not args.kind or r['kind'] == args.kind)
               and (not args.difficulty or r['difficulty'] == args.difficulty)]
    chosen = [random.choice(matches)] if args.next and matches else matches[:args.limit]
    if args.format == 'json':
        print(json.dumps([dict(r, version=task_version(r)) for r in chosen],
                         ensure_ascii=False, indent=2))
    elif not chosen:
        print('No matching tasks.')
    else:
        for row in chosen:
            print(f'{row["id"]}  {row["title"]}\n'
                  f'  {row["kind"]} | {row["status"]} | {row["difficulty"]} | {row["target"]}')
            if args.id or args.next:
                print(f'  Goal: {row["goal"]}\n'
                      f'  Parallel attempts: {"yes" if row["parallel"] else "check the task thread first"}\n'
                      f'  Resources: {row["resources"]}\n'
                      f'  Evidence: {row["evidence"]}\n'
                      f'  Checks: {row["verification"]}\n'
                      f'  Version: {task_version(row)}')
    return 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
