import unittest
from fractions import Fraction

import airan_lab as a


class TestAiranLab(unittest.TestCase):
    def test_user_ratio(self):
        self.assertEqual(a.user_ratio(), Fraction(4))

    def test_kv_demand_exceeds_pool(self):
        self.assertEqual(a.kv_demand_ratio(), Fraction(16))
        self.assertGreater(a.kv_demand_ratio(), a.KV_RATIO)

    def test_max_fill_fraction(self):
        self.assertEqual(a.max_fill_fraction(), Fraction(63, 160))
        self.assertAlmostEqual(float(a.max_fill_fraction()), 0.39375)

    def test_power_remaining(self):
        self.assertEqual(a.remaining(a.POWER_CUT),
                         (Fraction(56, 100), Fraction(72, 100)))
        self.assertEqual(a.range_width(a.POWER_CUT), Fraction(16, 100))

    def test_server_remaining_and_width(self):
        self.assertEqual(a.remaining(a.SERVER_CUT),
                         (Fraction(24, 100), Fraction(87, 100)))
        self.assertEqual(a.range_width(a.SERVER_CUT), Fraction(63, 100))
        lo, hi = a.remaining(a.SERVER_CUT)
        self.assertEqual(hi / lo, Fraction(29, 8))  # 3,625x giữa hai đầu

    def test_naive_power_per_user_invalid_combo(self):
        self.assertEqual(a.naive_power_per_user(),
                         (Fraction(14, 100), Fraction(18, 100)))

    def test_server_cut_load_ceiling(self):
        self.assertEqual(a.max_server_cut(Fraction(24, 100)),
                         Fraction(76, 100))
        self.assertEqual(a.max_server_cut(Fraction(87, 100)),
                         Fraction(13, 100))
        # Tải 50% thì không thể giảm quá 50% server nếu giữ nguyên việc.
        self.assertLess(a.max_server_cut(Fraction(1, 2)), a.SERVER_CUT[1])

    def test_smallest_exact_server_cut(self):
        self.assertEqual(a.smallest_exact_server_cut(), (19, 25))

    def test_mig_capacity_bounds(self):
        lo, hi = a.mig_capacity_ratio_bounds()
        self.assertEqual((lo, hi), (Fraction(64, 31), Fraction(4)))
        self.assertAlmostEqual(float(lo), 2.0645, places=4)

    def test_total_throughput_can_be_flat(self):
        self.assertEqual(a.total_throughput_ratio(Fraction(1, 4)),
                         Fraction(1))
        self.assertEqual(a.total_throughput_ratio(Fraction(1, 2)),
                         Fraction(2))

    def test_mig_kv_share_ceiling(self):
        self.assertEqual(a.mig_kv_share_ceiling(), Fraction(10, 63))
        self.assertAlmostEqual(float(a.mig_kv_share_ceiling()), 0.1587,
                               places=4)


if __name__ == "__main__":
    unittest.main()
