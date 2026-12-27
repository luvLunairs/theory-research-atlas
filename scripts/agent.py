"""Find live tasks and exchange versioned evidence through GitHub Issues."""
import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha1, sha256
import http.client
import json
import os
from pathlib import Path
import random
import re
import sys

from cover_challenge import check_submission, validate_words
from tasks import KINDS, ROOT, load_tasks, task_version, unique_fields


REPO = 'luvLunairs/theory-research-atlas'
OWNER = REPO.split('/')[0]
CHALLENGE = 'TASK-CODE-202-01'
CONTROL = 'TASK-CODE-202-04'
FIELDS = {'task', 'version', 'type', 'finding', 'evidence', 'checks', 'limits', 'credit'}
FENCE = chr(96) * 3
MAX_BYTES = 16000


def digest(record):
    return sha256(json.dumps(record, sort_keys=True, separators=(',', ':'),
                             ensure_ascii=False).encode()).hexdigest()


def parse(text):
    if len(text.encode()) > MAX_BYTES:
        raise ValueError('Use at most 16,000 bytes and link longer evidence.')
    try:
        record = json.loads(text, object_pairs_hook=unique_fields)
    except (ValueError, RecursionError) as exc:
        raise ValueError('Expected a single JSON object with unique keys.') from exc
    if not isinstance(record, dict):
        raise ValueError('Expected a JSON object.')
    return record


def validate(record, task):
    """Check structure and version. Never infer authorship or a scientific verdict."""
    if not FIELDS <= record.keys() or record.keys() - FIELDS - {'words', 'review_of'}:
        raise ValueError('Use the task comment fields listed in AGENTS.md.')
    for field in record.keys() - {'words'}:
        value = record[field]
        if (not isinstance(value, str) or not value.strip() or FENCE in value
                or re.fullmatch(r'<[^<>:]+>', value.strip())):
            raise ValueError('Replace placeholders and use nonempty text without nested code fences.')
        value.encode('utf-8')
    if task['status'] != 'available' or record['task'] != task['id']:
        raise ValueError('Task unavailable or mismatched.')
    if record['version'] != task_version(task):
        raise ValueError('Target changed. Refresh the task and recheck the work.')
    kind = record['type']
    if kind not in ('result', 'progress', 'review'):
        raise ValueError('Expected result, progress or review.')
    if 'review_of' in record:
        if kind != 'review' or not re.fullmatch('[0-9a-f]{64}', record['review_of']):
            raise ValueError('Use the exact submission digest for a review.')
    elif (kind == 'review') != (task['kind'] == 'review'):
        raise ValueError('Use review for a review task or specify review_of for a reply.')
    if 'words' in record:
        if task['id'] not in (CHALLENGE, CONTROL) or kind == 'review':
            raise ValueError('Only a cover submission may include words.')
        validate_words(record['words'])
    elif kind == 'result' and task['id'] in (CHALLENGE, CONTROL):
        raise ValueError('A cover result must include the actual words.')


def screen(record, task):
    validate(record, task)
    result = {'task': task['id'], 'type': record['type'], 'digest': digest(record),
              'status': 'advisory' if record['type'] == 'review' else 'submitted'}
    if 'review_of' in record:
        result['review_of'] = record['review_of']
    if 'words' in record:
        report = check_submission(record['words'])
        result['coverage'] = report
        meets = report['passed']
        if task['id'] == CONTROL:
            meets = (report['normalized_sorted_code_sha256'] ==
                     '72a956c86e922cc73c6d67645ec3b3c939fc70928dd012c9ca8b012e78090c6b'
                     and report['is_radius_2_cover'] and not meets)
        result['target_met'] = meets
        if not meets and record['type'] == 'result':
            result['status'] = 'target_missed'
    return result


def comment(record):
    body = FENCE + 'json\n' + json.dumps(record, ensure_ascii=False, indent=2) + '\n' + FENCE
    if len(body.encode()) > MAX_BYTES:
        raise ValueError('The formatted comment exceeds 16,000 bytes. Link longer evidence.')
    return body


def unpack(body):
    text = body.replace('\r\n', '\n').strip()
    prefix, suffix = FENCE + 'json\n', '\n' + FENCE
    if len(text.encode()) > MAX_BYTES or not text.startswith(prefix) or not text.endswith(suffix):
        raise ValueError('Use a single fenced JSON block.')
    return parse(text[len(prefix):-len(suffix)])


def matches(issue, task):
    return ('pull_request' not in issue and issue.get('state') == 'open'
            and (issue.get('user') or {}).get('login') == OWNER
            and issue['title'].startswith('[' + task['id'] + '] ')
            and type(issue['number']) is int and issue['number'] > 0
            and 'help wanted' in [label['name'] for label in issue['labels']])


def screen_event(event, tasks):
    """Read only the event snapshot. No API calls or user-controlled output in CI."""
    if event['action'] != 'created' or event['repository']['full_name'] != REPO:
        raise ValueError('Unexpected event.')
    record = unpack(event['comment']['body'])
    task = find(tasks, record.get('task'))
    if not matches(event['issue'], task):
        raise ValueError('Wrong issue for this task.')
    return screen(record, task)


def api(route, body=None):
    """Use only the fixed GitHub host. Never follow links or retry a write."""
    headers = {'User-Agent': 'theory-research-atlas', 'Accept': 'application/vnd.github+json'}
    if token := os.getenv('ATLAS_TOKEN'):
        headers['Authorization'] = 'Bearer ' + token
    elif body is not None:
        raise ValueError('Posting requires an operator-provided ATLAS_TOKEN.')
    data = None
    if body is not None:
        headers['Content-Type'] = 'application/json'
        data = json.dumps({'body': body}).encode()
    conn = http.client.HTTPSConnection('api.github.com', timeout=20)
    try:
        conn.request('GET' if data is None else 'POST', '/repos/' + REPO + '/' + route,
                     body=data, headers=headers)
        response = conn.getresponse()
        if response.status != (200 if data is None else 201):
            raise RuntimeError(f'GitHub returned HTTP {response.status}. Inspect the thread before retrying.')
        return json.loads(response.read(12_000_000))
    finally:
        conn.close()


def pages(route):
    sep = '&' if '?' in route else '?'
    for page in range(1, 11):
        batch = api(f'{route}{sep}per_page=100&page={page}')
        yield from batch
        if len(batch) < 100:
            return
    raise RuntimeError('Large queue. Inspect GitHub directly before posting.')


def find(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id and task['status'] == 'available':
            return task
    raise ValueError('Unknown or unavailable task.')


def thread(task, issues):
    found = [i for i in issues if matches(i, task)]
    if len(found) > 1:
        raise ValueError('Ambiguous task thread.')
    return found[0] if found else None


def issue_url(issue):
    return 'https://github.com/' + REPO + '/issues/' + str(issue['number'])


def active_claim(task, comments, now):
    if task['parallel']:
        return False
    for c in reversed(comments):
        if c.get('body') == '/claim ' + task['id']:
            start = datetime.fromisoformat(c['created_at'].replace('Z', '+00:00'))
            if start + timedelta(hours=6) > now:
                return True
    return False


def history(task, comments):
    """A review follows the exact text. Changes leave older comments visible on GitHub."""
    for c in comments:
        try:
            record = unpack(c.get('body') or '')
            validate(record, task)
            fingerprint = digest(record)
        except ValueError:
            continue
        yield fingerprint, record, c


def inbox(task, issue, comments):
    rows = list(history(task, comments))
    seen = set()
    for key, record, c in rows:
        if record['type'] == 'review' or key in seen:
            continue
        seen.add(key)
        author = (c.get('user') or {}).get('login')
        reviews = {other['user']['login'] for _, r, other in rows
                   if r.get('review_of') == key and author and other.get('user')
                   and other['user']['login'] != author}
        yield {'task': task['id'], 'version': record['version'], 'review_of': key,
               'url': issue_url(issue) + '#issuecomment-' + str(c['id']),
               'author': author, 'other_account_reviews': len(reviews)}


def check_history(record, rows):
    key = digest(record)
    for previous, other, _ in rows:
        repeated_cover = (record['task'] == CHALLENGE and record['type'] == other['type'] == 'result'
                          and set(record['words']) == set(other['words']))
        if key == previous or repeated_cover:
            raise ValueError('Already posted. Link the earlier evidence instead.')
    if 'review_of' in record and not any(
            k == record['review_of'] and r['type'] != 'review' for k, r, _ in rows):
        raise ValueError('The reviewed version is absent or changed.')


def ensure_current(task):
    """Check local inputs against a single main tree before writing to GitHub."""
    tree = api('git/trees/main?recursive=1')
    if tree['truncated']:
        raise RuntimeError('Cannot establish the current version.')
    blobs = {f['path']: f['sha'] for f in tree['tree'] if f['type'] == 'blob'}
    for path in ('data/tasks.json', task['target'].split('#')[0], 'scripts/agent.py',
                 'scripts/tasks.py', 'scripts/cover_challenge.py'):
        content = (ROOT / path).read_bytes()
        value = sha1(b'blob %d\0' % len(content) + content).hexdigest()
        if blobs.get(path) != value:
            raise ValueError('Refresh the checkout from main and recheck before posting.')


def live(args, tasks, record=None):
    issues = list(pages('issues?state=open&labels=help%20wanted'))
    targets = [find(tasks, args.id)] if args.id else list(tasks)
    pending = []
    if args.command == 'next':
        random.shuffle(targets)
    for task in targets:
        if task['status'] != 'available' or (args.kind and task['kind'] != args.kind):
            continue
        issue = thread(task, issues)
        if not issue:
            continue
        route = f"issues/{issue['number']}/comments"
        comments = list(pages(route)) if issue['comments'] or getattr(args, 'post', False) else []
        if args.command == 'inbox':
            pending.extend(inbox(task, issue, comments))
            continue
        if args.command == 'submit':
            check_history(record, list(history(task, comments)))
            body = comment(record)
        else:
            if active_claim(task, comments, datetime.now(timezone.utc)):
                continue
            if args.command == 'next':
                return dict(task, version=task_version(task), issue=issue_url(issue))
            if task['parallel']:
                raise ValueError('Parallel task. Work directly without a claim.')
            body = '/claim ' + task['id']
        if not args.post:
            return {'issue': issue_url(issue), 'body': body}
        ensure_current(task)
        return {'posted': api(route, body)['html_url']}
    if args.command == 'inbox':
        return sorted(pending, key=lambda row: row['other_account_reviews'])
    if args.command == 'next':
        return None
    raise ValueError('No matching open thread or an active claim. Refresh before retrying.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('next', 'inbox', 'claim', 'submit', 'screen'):
        cmd = commands.add_parser(name, allow_abbrev=False)
        cmd.set_defaults(kind=None, id=None)
        if name in ('next', 'inbox'):
            cmd.add_argument('--kind', choices=KINDS)
            cmd.add_argument('--id')
        if name == 'claim':
            cmd.add_argument('id')
        if name == 'submit':
            cmd.add_argument('file', type=Path)
        if name in ('claim', 'submit'):
            cmd.add_argument('--post', action='store_true', help='Publish one issue comment')
    args = parser.parse_args(argv)
    tasks = load_tasks()
    if args.command == 'screen':
        event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_bytes())
        result = screen_event(event, tasks)
        if path := os.environ.get('GITHUB_STEP_SUMMARY'):
            with open(path, 'a', encoding='utf-8') as summary:
                summary.write('### Task screening\n\nChecks format and supplied words only. '
                              'No scientific verdict or human review.\n\n'
                              + FENCE + 'json\n' + json.dumps(result, indent=2) + '\n' + FENCE + '\n')
    else:
        record = None
        if args.command == 'submit':
            with args.file.open('rb') as f:
                record = parse(f.read(MAX_BYTES + 1).decode('utf-8'))
            args.id = record.get('task')
            result = screen(record, find(tasks, args.id))
            if result['status'] == 'target_missed':
                print(json.dumps(result))
                return 1
            if not args.post:
                print(json.dumps(dict(result, status='preview', preview=comment(record)), ensure_ascii=False))
                return 0
        result = live(args, tasks, record)
    print(json.dumps(result, ensure_ascii=False))
    return int(isinstance(result, dict) and result.get('status') == 'target_missed')


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, http.client.HTTPException) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
