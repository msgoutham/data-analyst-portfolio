import unittest
from pathlib import Path
from analysis import connect
ROOT=Path(__file__).resolve().parent
class AnalysisTests(unittest.TestCase):
    def test_data_and_metrics(self):
        with connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM orders').fetchone()[0],1200)
            self.assertEqual(db.execute('SELECT COUNT(DISTINCT order_id) FROM orders').fetchone()[0],1200)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM orders WHERE quantity <= 0 OR discount_pct NOT BETWEEN 0 AND 100 OR returned NOT IN (0,1)').fetchone()[0],0)
            sql=(ROOT/'queries/01_monthly.sql').read_text()
            actual=sum(r['net_revenue'] for r in db.execute(sql))
            expected=db.execute('SELECT SUM(quantity * unit_price_cents * (100-discount_pct) / 10000.0) FROM orders WHERE returned=0').fetchone()[0]
            self.assertLess(abs(actual-expected),0.07)
    def test_all_queries_execute(self):
        with connect() as db:
            for sql in sorted((ROOT/'queries').glob('*.sql')):
                with self.subTest(query=sql.name):
                    self.assertIsNotNone(db.execute(sql.read_text()).description)
if __name__=='__main__':
    unittest.main()
