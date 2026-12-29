import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import reproduce as r
class Phase13Checks(unittest.TestCase):
    def test_primary_reference(self):
        self.assertAlmostEqual(r.reconstruct()["risk_difference"],.12,places=12)
        self.assertAlmostEqual(r.reconstruct()["risk_ratio"],1.5,places=12)
    def test_counts(self):
        x=r.load("clean_patients.csv")
        self.assertEqual(len(x),240)
        self.assertEqual(r.audit(x)["missing_outcome"],12)
        self.assertEqual(r.audit(x)["unique_ids"],240)
    def test_corruption(self):
        self.assertEqual(r.audit(r.load("corrupted_patients.csv"))["invalid_arm"],["P0028"])
    def test_visits(self):
        self.assertEqual(len(r.load("visits.csv")),481)
    def test_risk_bounds(self):
        a=r.estimate(r.load("clean_patients.csv"))
        self.assertTrue(-1<=a["risk_difference"]<=1)
if __name__=="__main__":unittest.main()
