import unittest
from bom_check import compare

class TestCompare(unittest.TestCase):
    def test_sample(self):
        rd = {"MB": ("board", 1, "A02"), "RAM": ("memory", 8, "A01"), "PSU": ("power", 2, "B02")}
        erp = {"PSU": ("power", 2, "B01"), "MB": ("board", 1, "A02"), "RAM": ("memory", 4, "A01")}
        self.assertEqual({r[0]: r[-1] for r in compare(rd, erp)}, {"MB":"一致", "RAM":"數量異常", "PSU":"版本異常"})
    def test_missing_and_combined(self):
        rd = {"A": ("a", 1, "1"), "B": ("b", 1, "1")}
        erp = {"A": ("a", 2, "2"), "C": ("c", 1, "1")}
        self.assertEqual({r[0]: r[-1] for r in compare(rd, erp)}, {"A":"數量異常、版本異常","B":"僅 RD 有料號","C":"僅 ERP 有料號"})

if __name__ == "__main__":
    unittest.main()
