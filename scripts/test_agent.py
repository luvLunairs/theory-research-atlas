"""Exercise the local and GitHub task paths without making network requests."""
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from io import StringIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import agent
from cover_challenge import CHECKER, ROOT


def issue(task):
    return {'number': 42, 'title': f'[{task["id"]}] {task["title"]}', 'state': 'open',
            'user': {'login': agent.OWNER}, 'labels': [{'name': 'help wanted'}], 'comments': 0}


def message(record, author='writer', number=1):
    return {'id': number, 'body': agent.comment(record), 'user': {'login': author}}


def report(task, **changes):
    return dict({'task': task['id'], 'version': agent.task_version(task), 'type': 'progress',
                 'finding': 'Partial search.', 'evidence': 'One center.', 'checks': 'Counted points.',
                 'limits': 'One sample.', 'credit': 'Test fixture.'}, **changes)


class AgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = [dict(t, status='available') for t in agent.load_tasks()]
        cls.cover = agent.find(cls.tasks, agent.CHALLENGE)
        cls.control = agent.find(cls.tasks, agent.CONTROL)
        cls.source = agent.find(cls.tasks, 'TASK-MODEL-204-02')
        cls.words = CHECKER.with_name('known34.txt').read_text(encoding='ascii').splitlines()

    def setUp(self):
        network = patch.object(agent.http.client, 'HTTPSConnection', side_effect=AssertionError)
        self.connection = network.start()
        self.addCleanup(network.stop)
        (ROOT / 'work').mkdir(exist_ok=True)
        tmp = TemporaryDirectory(dir=ROOT / 'work')
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / 'input.json'

    def cli(self, *args, status=0):
        output = StringIO()
        with redirect_stdout(output), patch.object(agent, 'load_tasks', return_value=self.tasks):
            self.assertEqual(agent.main(args), status)
        return json.loads(output.getvalue())

    def test_offline_preview_round_trip_and_stale_target(self):
        record = report(self.cover)
        self.file.write_text(json.dumps(record), encoding='utf-8')
        result = self.cli('submit', str(self.file))
        self.assertEqual(agent.unpack(result['preview'].replace('\n', '\r\n')), record)
        self.assertEqual(result['digest'], agent.digest(dict(reversed(record.items()))))
        self.assertEqual(result['status'], 'preview')
        for change in ({'version': '0' * 64}, {'task': 'absent'}):
            self.file.write_text(json.dumps(record | change), encoding='utf-8')
            with self.assertRaises(ValueError):
                self.cli('submit', str(self.file), '--post')
        self.connection.assert_not_called()

    def test_reject_malformed_and_oversized_records(self):
        for text in ('[]', '{"a":1,"a":2}', 'x', '[' * 2000, json.dumps({'x': 'a' * agent.MAX_BYTES})):
            with self.assertRaises(ValueError):
                agent.parse(text)
        with self.assertRaises(ValueError):
            agent.comment(report(self.cover, finding='x' * agent.MAX_BYTES))
        for change in ({'credit': ' '}, {'checks': None}, {'finding': agent.FENCE}, {'finding': '<claim>'},
                       {'accepted': True}, {'type': 'review'}, {'review_of': '1' * 64},
                       {'type': 'result'}, {'words': [[]]}, {'type': 'review', 'review_of': 'bad'}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                agent.screen(report(self.cover, **change), self.cover)

    def test_only_the_full_flag_can_publish(self):
        self.file.write_text(json.dumps(report(self.cover)), encoding='utf-8')
        for args in [('claim', self.source['id'], '--p'), ('submit', str(self.file), '--pos')]:
            with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as stop:
                self.cli(*args)
            self.assertEqual(stop.exception.code, 2)
        self.connection.assert_not_called()

    def test_control_is_not_a_challenge_result(self):
        self.file.write_text(json.dumps(report(self.cover, type='result', words=self.words)))
        missed = self.cli('submit', str(self.file), '--post', status=1)
        self.assertFalse(missed['target_met'])
        self.assertTrue(missed['coverage']['is_radius_2_cover'])
        self.assertEqual(missed['status'], 'target_missed')
        control = report(self.control, type='result', words=self.words[::-1])
        self.assertTrue(agent.screen(control, self.control)['target_met'])
        rows = list(agent.history(self.control, [message(control)]))
        with self.assertRaises(ValueError):
            agent.check_history(control, rows)
        agent.check_history(control | {'checks': 'Independent replay with a second checker.'}, rows)
        partial = agent.screen(report(self.cover, words=self.words[:-1]), self.cover)
        self.assertEqual(partial['status'], 'submitted')
        self.assertFalse(partial['target_met'])
        self.connection.assert_not_called()

    def test_event_requires_correct_repo_and_owner_task_thread(self):
        row = issue(self.cover)
        event = {'action': 'created', 'repository': {'full_name': agent.REPO},
                 'issue': row, 'comment': message(report(self.cover, finding='private-input-marker'))}
        invalid = [{'action': 'edited'}, {'repository': {'full_name': 'other/fork'}}]
        for change in ({'pull_request': {}}, {'state': 'closed'}, {'user': {'login': 'other'}},
                       {'labels': []}, {'title': issue(self.control)['title']}, {'number': 0},
                       {'number': True}, {'user': None}):
            invalid.append({'issue': row | change})
        for change in invalid:
            with self.subTest(change=change), self.assertRaises(ValueError):
                agent.screen_event(event | change, self.tasks)
        with self.assertRaises(ValueError):
            agent.thread(self.cover, [row, row | {'number': 43}])
        summary = self.file.with_name('summary.md')
        self.file.write_text(json.dumps(event), encoding='utf-8')
        with patch.dict(os.environ, GITHUB_EVENT_PATH=str(self.file), GITHUB_STEP_SUMMARY=str(summary)):
            self.assertEqual(self.cli('screen')['status'], 'submitted')
        self.assertNotIn('private-input-marker', summary.read_text(encoding='utf-8'))

    def test_review_references_exact_non_review_and_detects_duplicates(self):
        original = report(self.cover, type='result', words=self.words[:2])
        review = report(self.cover, type='review', review_of=agent.digest(original))
        self.assertEqual(agent.screen(review, self.cover)['status'], 'advisory')
        rows = list(agent.history(self.cover, [message(original)]))
        agent.check_history(review, rows)
        for duplicate in (original, original | {'words': self.words[1::-1], 'finding': 'A reordering.'}):
            with self.assertRaises(ValueError):
                agent.check_history(duplicate, rows)
        edited = list(agent.history(self.cover, [message(original | {'limits': 'Edit'})]))
        with self.assertRaises(ValueError):
            agent.check_history(review, edited)
        with self.assertRaises(ValueError):
            agent.check_history(review | {'review_of': agent.digest(review)},
                                list(agent.history(self.cover, [message(review)])))

    def test_inbox_orders_unreviewed_first_and_ignores_self_review(self):
        original = report(self.cover)
        other = report(self.cover, finding='A different partial result.')
        review = report(self.cover, type='review', review_of=agent.digest(original))
        comments = [message(original), message(original), message(other, number=2),
                    message(review), message(review, 'reader'), message(review, 'reader'),
                    message(original | {'words': [[]]}), message(original | {'version': 'stale'}),
                    message(review, 'reader') | {'user': None}, {'body': 'Plain text'}]
        with patch.object(agent, 'pages', side_effect=[[issue(self.cover) | {'comments': len(comments)}],
                                                      comments]):
            inbox = self.cli('inbox')
        self.assertEqual([item['review_of'] for item in inbox], [agent.digest(other), agent.digest(original)])
        self.assertEqual([item['other_account_reviews'] for item in inbox], [0, 1])
        self.assertTrue(inbox[0]['url'].endswith('/42#issuecomment-2'))

    def test_claim_ends_at_six_hours_and_parallel_tasks_remain_available(self):
        now = datetime.now(timezone.utc)
        claim = {'body': '/claim ' + self.source['id'], 'created_at': now.isoformat()}
        self.assertTrue(agent.active_claim(self.source, [claim], now + timedelta(minutes=359)))
        self.assertFalse(agent.active_claim(self.source, [claim], now + timedelta(hours=6)))
        self.assertFalse(agent.active_claim(self.cover, [claim | {'body': '/claim ' + self.cover['id']}], now))
        with patch.object(agent, 'pages', side_effect=[[issue(self.source) | {'comments': 1}], [claim]]):
            self.assertIsNone(self.cli('next', '--kind', 'source'))
        with patch.object(agent, 'pages', side_effect=[[issue(self.source)], []]):
            self.assertEqual(self.cli('claim', self.source['id'])['body'], claim['body'])
        for task, comments in ((self.source, [claim]), (self.cover, [])):
            with patch.object(agent, 'pages', side_effect=[[issue(task)], comments]), \
                    self.assertRaises(ValueError):
                self.cli('claim', task['id'], '--post')

    def test_post_requires_token_and_current_target(self):
        with patch.dict(os.environ, ATLAS_TOKEN=''), self.assertRaises(ValueError):
            agent.api('issues/42/comments', 'test')
        record = report(self.cover)
        self.file.write_text(json.dumps(record), encoding='utf-8')
        for truncated, error in ((True, RuntimeError), (False, ValueError)):
            tree = {'tree': [], 'truncated': truncated}
            with patch.object(agent, 'pages', side_effect=[[issue(self.cover)], []]), \
                    patch.object(agent, 'api', return_value=tree) as request, self.assertRaises(error):
                self.cli('submit', str(self.file), '--post')
            request.assert_called_once_with('git/trees/main?recursive=1')
        with patch.object(agent, 'ensure_current'), \
                patch.object(agent, 'pages', side_effect=[[issue(self.cover)], []]), \
                patch.object(agent, 'api', return_value={'html_url': 'posted-link'}) as post:
            self.assertEqual(self.cli('submit', str(self.file), '--post'), {'posted': 'posted-link'})
        post.assert_called_once_with('issues/42/comments', agent.comment(record))

    def test_pagination_keeps_the_final_partial_page_and_fails_on_truncation(self):
        with patch.object(agent, 'api', side_effect=[list(range(100)), [100]]):
            self.assertEqual(list(agent.pages('issues?state=open')), list(range(101)))
        with patch.object(agent, 'api', return_value=[{}] * 100), self.assertRaises(RuntimeError):
            list(agent.pages('issues/42/comments'))


if __name__ == '__main__':
    unittest.main()
