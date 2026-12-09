import unittest
from trace import Transaction
from config import Config
from replay import replay
from packets import wire_bytes
class Test(unittest.TestCase):
    def test_single(self):
        t=Transaction(0,0,"cpu","mem","read",64,0,0,10,100)
        self.assertEqual(wire_bytes(t),(16,80))
        self.assertEqual(replay([t],Config())["p99_ns"],26)
    def test_order(self):
        ts=[Transaction(0,i,"cpu","mem","read",64,0,0,10,100) for i in range(3)]
        r=replay(ts,Config(ordering="per_id"));self.assertEqual(list(r["completion"].values()),[26,52,78])
if __name__=="__main__":unittest.main()
