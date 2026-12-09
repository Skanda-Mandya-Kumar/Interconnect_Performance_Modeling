import unittest
from topology import mesh,shortest,xy
from credits import Credits
from arbitration import RoundRobin
class Test(unittest.TestCase):
    def test_route(self):self.assertEqual(len(shortest(mesh(3,3),(0,0),(2,2))),5);self.assertEqual(len(xy((0,0),(2,2))),5)
    def test_credit(self):
        c=Credits(1);self.assertTrue(c.acquire());self.assertFalse(c.acquire());c.release();self.assertEqual(c.available,1)
    def test_rr(self):
        a=RoundRobin([2,1]);self.assertEqual([a.select({0,1}) for _ in range(3)],[0,0,1])
if __name__=="__main__":unittest.main()
