import io
import unittest
from onboarding.workflow import CHECKS, create, export_staff, open_db, record


class StaffExport(unittest.TestCase):
    def setUp(self):
        self.db = open_db(":memory:")
        self.addCleanup(self.db.close)
        create(self.db, "T1", "A")
        for item in CHECKS:
            record(self.db, "T1", item, "pass", "A", "Reviewed")

    def test_pending_handoff(self):
        with self.assertRaises(ValueError):
            export_staff(self.db, "T1", "S1", "support", io.StringIO())

    def test_minimal_export(self):
        record(self.db, "T1", "handoff", "B", "A", "Internal notes")
        out = io.StringIO()
        export_staff(self.db, "T1", "S1", "support", out)
        self.assertEqual(out.getvalue(), "id,role\nS1,support\n")
        for name, role in [("=1", "support"), ("S1", "admin")]:
            with self.assertRaises(ValueError):
                export_staff(self.db, "T1", name, role, io.StringIO())
