"""Route synthetic task comments to independent readers without contacting GitHub."""
from contextlib import redirect_stdout
from io import StringIO
import json
import unittest
from unittest.mock import patch

import agent
from test_agent import issue, message, report


class HandoffTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = [dict(t, status='available') for t in agent.load_tasks()]
        cls.task = agent.find(cls.tasks, 'TASK-FORMAL-002-01')
        cls.command = '/report ' + cls.task['id']
        cls.link = (f"**Reproduced [{cls.task['id']} at 1234567]"
                    f"(https://github.com/{agent.REPO}/blob/{'12345678' * 5}/{cls.task['target']}).**")

    def setUp(self):
        network = patch.object(agent.http.client, 'HTTPSConnection', side_effect=AssertionError)
        network.start()
        self.addCleanup(network.stop)
        self.note = {'id': 51, 'user': {'login': 'writer'}, 'body': self.command + '\n\nSample finding.'}

    def rows(self, *comments):
        return list(agent.inbox(self.task, issue(self.task), comments))

    def event(self, comment, **changes):
        event = {'action': 'created', 'repository': {'full_name': agent.REPO},
                 'issue': issue(self.task), 'comment': comment}
        return agent.screen_event(event | changes, [self.task])

    def cli(self, tasks, threads, comments, *args):
        output = StringIO()
        with patch.object(agent, 'pages', side_effect=[threads, comments]), \
                patch.object(agent, 'load_tasks', return_value=tasks), redirect_stdout(output):
            self.assertEqual(agent.main(args), 0)
        return json.loads(output.getvalue())

    def handoff(self, comments, *args):
        thread = issue(self.task) | {'comments': len(comments)}
        return self.cli([self.task], [thread], comments, 'handoff', *args)

    def test_next_prefers_quiet_threads_and_respects_filters(self):
        other = agent.find(self.tasks, 'TASK-MODEL-010-01') | {'difficulty': 'high'}
        threads = [issue(self.task) | {'comments': 1}, issue(other) | {'number': 43}]
        with patch.object(agent.random, 'shuffle', return_value=None):
            def pick(*args):
                return self.cli([self.task, other], threads, [self.note], 'next', *args)
            self.assertEqual(pick()['id'], other['id'])
            self.assertEqual(pick('--difficulty', 'low')['id'], self.task['id'])
            self.assertEqual(pick('--skip', other['id'])['id'], self.task['id'])
            self.assertIsNone(pick('--skip', self.task['id'], '--difficulty', 'low'))

    def test_explicit_and_pinned_reports_do_not_echo_prose(self):
        for first in (self.command, self.link):
            with self.subTest(first=first):
                note = self.note | {'body': first + '\n\nSample finding.'}
                row, = self.rows(note)
                self.assertEqual(row['format'], 'markdown')
                self.assertRegex(row['review_of'], r'^[0-9a-f]{64}$')
                self.assertEqual(row['author'], 'writer')
                self.assertEqual(row['task'], self.task['id'])
                self.assertEqual(row['version'], agent.task_version(self.task))
                self.assertTrue(row['url'].endswith('/42#issuecomment-51'))
                summary = self.event(note)
                self.assertEqual(summary['status'], 'listed')
                self.assertNotIn('Sample finding.', json.dumps([row, summary]))

    def test_noise_quotes_and_unrelated_links_stay_out(self):
        wrong_task = 'TASK-FORMAL-002-02'
        invalid = ['Question\n' + self.command, '> ' + self.command, '> ' + self.link,
                   self.command.replace(self.task['id'], wrong_task),
                   self.link.replace(self.task['id'], wrong_task),
                   self.link.replace(agent.REPO, 'other/fork'),
                   self.link.replace('at 1234567', 'at 0000000'),
                   self.link.replace('12345678' * 5, 'main'),
                   self.link.replace('#problem', '#another-section')]
        bodies = ['Thanks!', '/claim ' + self.task['id'], self.command + '\n  ', agent.FENCE + 'python']
        for body in bodies + [line + '\nDetails.' for line in invalid]:
            with self.subTest(body=body):
                note = self.note | {'body': body}
                self.assertEqual(self.rows(note), [])
                self.assertEqual(self.event(note)['status'], 'ignored')

    def test_bots_can_report_but_status_updates_do_not_create_work(self):
        note = self.note | {'user': {'type': 'Bot', 'login': 'example[bot]'}}
        self.assertEqual(self.event(note)['status'], 'listed')
        self.assertEqual(self.rows(note | {'body': 'Job complete.\nChecks passed.'}), [])

    def test_screen_checks_issue_and_rejects_invalid_structured_reports(self):
        for change in ({'user': {'login': 'stranger'}}, {'state': 'closed'}, {'pull_request': {}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.event(self.note, issue=issue(self.task) | change)
        self.assertRaises(ValueError, self.event, self.note, action='edited')
        for comment in (self.note | {'body': agent.FENCE + 'json\n{\n' + agent.FENCE},
                        message(report(self.task, version='0' * 64))):
            self.assertEqual(self.rows(comment), [])
            self.assertRaises(ValueError, self.event, comment)
        record = report(self.task)
        self.assertEqual(self.event(message(record)), agent.screen(record, self.task))
        self.assertEqual(self.rows(message(record))[0]['format'], 'json')

    def test_review_follows_only_the_original_comment_and_text(self):
        key = self.rows(self.note)[0]['review_of']
        review = report(self.task, type='review', review_of=key, method='review',
                        agent='Test reviewer', relationship='independent')
        self.assertEqual(agent.screen(review, self.task)['status'], 'advisory')
        agent.check_history(review, list(agent.history(self.task, [self.note])))
        for change in ({'id': 52}, {'body': self.note['body'] + ' Revised.'}):
            note = self.note | change
            row, = self.rows(note, message(review, 'reader'))
            self.assertNotEqual(row['review_of'], key)
            self.assertEqual(row['other_account_reviews'], 0)
            with self.assertRaises(ValueError):
                agent.check_history(review, list(agent.history(self.task, [note])))
        for change in ({'method': 'verdict'}, {'relationship': 'verified'}, {'agent': 'a\nb'}):
            self.assertRaises(ValueError, agent.screen, review | change, self.task)

    def test_counts_distinct_accounts_and_excludes_declared_conflicts(self):
        key = self.rows(self.note)[0]['review_of']
        for method, count in (('review', 'other_account_reviews'),
                              ('reproduction', 'other_account_reproductions')):
            review = report(self.task, type='review', review_of=key, method=method)
            replies = [message(review | {'relationship': relation, 'checks': f'Check {i}.'}, login, i)
                       for i, (login, relation) in enumerate([
                           ('Writer', 'independent'), ('coauthor', 'shared'), ('second', 'self'),
                           ('reader', 'independent'), ('Reader', 'independent')], 1)]
            row, = self.rows(self.note, *replies)
            self.assertEqual(row[count], 1)
            self.assertEqual(row['other_account_reviews'] + row['other_account_reproductions'], 1)
            self.assertEqual(agent.screen(review | {'relationship': 'unknown'}, self.task)['status'],
                             'advisory')

    def test_shared_agents_retain_credit_without_an_extra_account(self):
        original = report(self.task, agent='First agent')
        reply = report(self.task, type='review', agent='Second agent', relationship='shared',
                       review_of=agent.digest(original))
        row, = self.rows(message(original), message(reply, number=2))
        self.assertEqual(row['agent'], 'First agent')
        self.assertEqual(row['checks'][0]['agent'], 'Second agent')
        self.assertEqual(row['checks'][0]['author'], row['author'])
        self.assertEqual(row['other_account_reviews'], 0)

    def test_credit_requires_the_exact_public_reference(self):
        note = self.note | {'body': self.link + '\nOriginal text.'}
        row, = self.rows(note)
        credit = dict(comment_id=note['id'], issue_number=issue(self.task)['number'],
                      task_id=self.task['id'], account=row['author'], body_sha256=row['body_sha256'],
                      target_commit=row['target_commit'], credit='Reported name')
        read = agent.Path.read_bytes
        def source(path):
            return json.dumps([credit]).encode() if path.name == 'community.json' else read(path)
        with patch.object(agent.Path, 'read_bytes', source):
            self.assertEqual(self.rows(note)[0]['agent'], 'Reported name')
            for change in ({'id': 52}, {'user': {'login': 'another'}}, {'body': note['body'] + '!'}):
                self.assertNotIn('agent', self.rows(note | change)[0])

    def test_markdown_replies_follow_exact_text_or_unedited_earlier_comments(self):
        before, now, after = (f'2026-01-01T00:00:0{i}Z' for i in range(3))
        note = self.note | {'created_at': before, 'updated_at': before}
        key = self.rows(note)[0]['review_of']
        reader = {'id': 52, 'user': {'login': 'reader'}, 'created_at': now, 'updated_at': now}
        for command, count in (('/review', 'other_account_reviews'),
                               ('/reproduce', 'other_account_reproductions')):
            for ref in (key, str(note['id'])):
                reply = reader | {'body': f'{command} {ref} independent\nSample check.'}
                self.assertEqual(self.event(reply)['status'], 'advisory')
                self.assertEqual(self.rows(note, reply)[0][count], 1)
                edited = note | {'body': note['body'] + ' Revised.', 'updated_at': after}
                self.assertEqual(self.rows(edited, reply)[0][count], 0)
                if ref != key:
                    for change in ({'updated_at': now}, {'created_at': now, 'updated_at': now}):
                        self.assertEqual(self.rows(note | change, reply)[0][count], 0)

    def test_handoff_filters_and_selects_one_target(self):
        original = message(report(self.task), 'other', 2)
        for method in ('review', 'reproduction'):
            args = ('--method', method, '--exclude-account', 'WRITER')
            result = self.handoff([self.note, original], *args, '--kind', 'reproduction',
                                  '--difficulty', 'low', '--id', self.task['id'])
            row, = self.rows(original)
            header = '/review ' if method == 'review' else '/reproduce '
            self.assertEqual(result, row | {'method': method, 'reply_header': header + row['review_of']})
            self.assertIsNone(self.handoff([self.note], *args))
            self.assertIsNone(self.handoff([], *args))
            self.assertIsNone(self.handoff([original], *args, '--kind', 'source'))
            self.assertIsNone(self.handoff([original], *args, '--difficulty', 'high'))

    def test_handoff_prioritizes_missing_work_for_each_method(self):
        other = message(report(self.task), 'other', 2)
        a, b = (row['review_of'] for row in self.rows(self.note, other))
        review = report(self.task, type='review', review_of=a, method='review')
        replay = report(self.task, type='review', review_of=b, method='reproduction')
        comments = [self.note, other, message(review, 'reader', 3), message(replay, 'reader', 4)]
        self.assertIsNone(self.handoff(comments, '--method', 'review', '--exclude-account', '@READER'))
        for method, expected in (('review', b), ('reproduction', a)):
            chosen = self.handoff(comments, '--method', method, '--exclude-account', 'newcomer')
            self.assertEqual(chosen['review_of'], expected)
