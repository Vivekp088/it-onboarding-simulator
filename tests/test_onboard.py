import sqlite3
import unittest
from onboarding.workflow import open_db, create, record, status, CHECKS


class Readiness(unittest.TestCase):
    def setUp(self):
        self.db = open_db(':memory:')
        self.addCleanup(self.db.close)
        create(self.db, 'T1', 'A')

    def check(self, name, outcome='pass', note='verified'):
        record(self.db, 'T1', name, outcome, 'A', note)

    def ready(self):
        for name in CHECKS:
            self.check(name)

    def view(self):
        return status(self.db, 'T1')

    def test_pending(self):
        self.assertEqual(len(self.view()['blockers']), 6)

    def test_duplicate(self):
        self.assertRaises(sqlite3.IntegrityError, create, self.db, 'T1', 'B')

    def test_empty_id(self):
        self.assertRaises(ValueError, create, self.db, ' ', 'A')

    def test_empty_owner(self):
        self.assertRaises(ValueError, create, self.db, 'T2', '')

    def test_unknown(self):
        self.assertRaises(ValueError, status, self.db, 'T2')

    def test_bad_check(self):
        self.assertRaises(ValueError, self.check, 'custom')

    def test_bad_result(self):
        self.assertRaises(ValueError, self.check, 'approval', 'skip')

    def test_reason(self):
        self.assertRaises(ValueError, self.check, 'device', 'fail', ' ')

    def test_unfinished(self):
        self.assertRaises(ValueError, self.check, 'handoff', 'B')

    def test_regression(self):
        self.ready()
        self.check('mfa', 'fail', 'reset required')
        self.assertEqual(self.view()['blockers'], ['mfa'])
        self.assertRaises(ValueError, self.check, 'handoff', 'B')

    def test_recovery(self):
        self.check('device','fail','missing')
        self.ready()
        self.assertEqual(self.view()['events'][1]['note'], 'missing')
        self.assertFalse(self.view()['blockers'])

    def test_owner(self):
        self.ready()
        self.check('handoff', 'B')
        self.assertEqual(self.view()['recipient'], 'B')

    def test_closed(self):
        self.ready()
        self.check('handoff', 'B')
        self.assertRaises(ValueError, self.check, 'device')

    def test_empty_recipient(self):
        self.ready()
        self.assertRaises(ValueError, self.check, 'handoff', ' ')

    def test_isolated(self):
        self.ready()
        create(self.db, 'T2', 'B')
        self.assertEqual(len(status(self.db,'T2')['blockers']), 6)
