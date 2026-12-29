import unittest
import study


class StudyTests(unittest.TestCase):
    def test_report(self):
        import report
        rows = study.analyze()
        report.validate(rows)
        self.assertGreater(len(rows), 0)

    def test_counts(self):
        for row in study.analyze():
            self.assertEqual(sum(row[1:4]),row[4])
