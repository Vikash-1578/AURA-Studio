import tempfile
import unittest
from pathlib import Path
import studio_console as studio


class Console(unittest.TestCase):
    def test_departments(self):
        rows=studio.evidence()
        self.assertEqual(len(rows),19)
        self.assertFalse(any("unregistered" in values.values() for values in rows.values()))


class Economics(unittest.TestCase):
    def test_benchmark(self):
        import production_benchmark
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"reviews.csv"
            p.write_text("case_id,department,result,evidence\na,Voice,pass,review-a\nb,Voice,pending,\n")
            row=production_benchmark.summarize(p)["Voice"]
            self.assertEqual((row["reviewed"],row["pending"],row["pass_pct"]),(1,1,100))
            self.assertLess(row["lower_95_pct"],25)

    def test_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"results.csv"
            p.write_text("video,views,impressions,clicks,watch_minutes,length_seconds,revenue_inr,cost_inr\na,100,1000,50,25,30,120,40\nb,0,0,0,0,30,0,20\n")
            report=studio.business(p)
            self.assertEqual(report["total_profit_inr"],60)
            first,second=report["videos"]
            self.assertEqual((first["ctr_pct"],first["average_view_pct"],first["rpm_inr"]),(5,50,1200))
            self.assertIsNone(second["rpm_inr"])
