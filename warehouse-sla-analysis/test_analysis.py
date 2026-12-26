import unittest
from pathlib import Path
from analysis import connect
ROOT=Path(__file__).resolve().parent
class AnalysisTests(unittest.TestCase):
    def test_data_and_metrics(self):
        with connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM shipments').fetchone()[0],1500)
            self.assertEqual(db.execute('SELECT COUNT(DISTINCT shipment_id) FROM shipments').fetchone()[0],1500)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM shipments WHERE dispatch_hours < 0 OR sla_hours <= 0').fetchone()[0],0)
            rows=db.execute((ROOT/'queries/01_warehouse.sql').read_text()).fetchall()
            ontime=db.execute('SELECT COUNT(*) FROM shipments WHERE dispatch_hours <= sla_hours').fetchone()[0]
            self.assertEqual(sum(r['on_time'] for r in rows),ontime)
            late=db.execute((ROOT/'queries/03_breaches.sql').read_text()).fetchall()
            self.assertEqual(sum(r['breaches'] for r in late)+ontime,1500)
    def test_all_queries_execute(self):
        with connect() as db:
            for sql in sorted((ROOT/'queries').glob('*.sql')):
                with self.subTest(query=sql.name):
                    self.assertIsNotNone(db.execute(sql.read_text()).description)
if __name__=='__main__':
    unittest.main()
