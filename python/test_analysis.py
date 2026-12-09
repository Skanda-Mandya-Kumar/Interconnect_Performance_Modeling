import unittest
from trace import Transaction
from analyze import characterize
from metrics import bdp_outstanding
from specification import specification
class Test(unittest.TestCase):
    def test_direction(self):
        t=Transaction(0,0,"a","b","read",64,0,0,0,0)
        r=characterize([t],10,10)
        self.assertEqual(r["directions"]["a->b"]["average_GBps"],1.6)
        self.assertEqual(r["directions"]["b->a"]["average_GBps"],8)
    def test_bdp(self):self.assertEqual(bdp_outstanding(64,100,64),100)
    def test_infeasible(self):self.assertIsNone(specification([],[],{})["recommended"])
if __name__=="__main__":unittest.main()
