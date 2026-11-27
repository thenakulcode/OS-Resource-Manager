import unittest
from os_sim.cpu import fcfs, sjf, priority_scheduling, round_robin
from os_sim.memory import first_fit, best_fit, worst_fit
from os_sim.disk import fcfs_disk, sstf
from os_sim.deadlock import bankers_safety

class TestOSAlgorithms(unittest.TestCase):
    def setUp(self):
        self.p=[{"pid":"P1","arrival":0,"burst":5,"priority":2},
                {"pid":"P2","arrival":1,"burst":3,"priority":1}]
    def test_fcfs_waiting(self): self.assertEqual(fcfs(self.p)["average_waiting"], 2.0)
    def test_sjf_completes(self): self.assertEqual(len(sjf(self.p)["process_metrics"]), 2)
    def test_priority_completes(self): self.assertEqual(len(priority_scheduling(self.p)["process_metrics"]), 2)
    def test_rr_completes(self): self.assertEqual(len(round_robin(self.p,2)["process_metrics"]), 2)
    def test_bad_quantum(self):
        with self.assertRaises(ValueError): round_robin(self.p,0)
    def test_first_fit(self): self.assertEqual(first_fit([100,500],[200])["allocation"],[1])
    def test_best_fit(self): self.assertEqual(best_fit([100,500,300],[250])["allocation"],[2])
    def test_worst_fit(self): self.assertEqual(worst_fit([100,500,300],[250])["allocation"],[1])
    def test_fcfs_disk(self): self.assertEqual(fcfs_disk([10,20],5)["total_head_movement"],15)
    def test_sstf(self): self.assertEqual(sstf([10,20],5)["service_order"],[10,20])
    def test_banker_safe(self):
        a=[[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]]
        m=[[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]
        self.assertTrue(bankers_safety(a,m,[3,3,2])["safe"])
if __name__ == "__main__": unittest.main()
