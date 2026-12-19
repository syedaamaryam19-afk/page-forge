import unittest
from banker import is_safe_state
from paging import fifo_paging, lru_paging, optimal_paging


class TestPageForge(unittest.TestCase):
    def test_paging_algorithms(self):
        ref = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
        self.assertEqual(fifo_paging(ref, 3)["page_faults"], 10)
        self.assertEqual(lru_paging(ref, 3)["page_faults"], 9)
        self.assertEqual(optimal_paging(ref, 3)["page_faults"], 7)

    def test_banker_safe_state(self):
        alloc = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
        max_n = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
        avail = [3, 3, 2]
        res = is_safe_state(alloc, max_n, avail)
        self.assertTrue(res["safe"])
        self.assertEqual(len(res["safe_sequence"]), 5)


if __name__ == "__main__":
    unittest.main()