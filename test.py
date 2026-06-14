# 1. Kiểm thử hàm calc_actual_withdrawal().
#
# 2. Test Case 1:
#    Input: 100
#    Expected: 90.0
#
# 3. Test Case 2:
#    Input: -100
#    Expected: ValueError
#
# 4. Sử dụng unittest.

import unittest

from bai4 import calc_actual_withdrawal


class TestFantasyLeague(unittest.TestCase):

    def test_withdraw_100_tokens(self):
        result = calc_actual_withdrawal(100)
        self.assertEqual(result, 90.0)

    def test_negative_withdraw_amount(self):
        with self.assertRaises(ValueError):
            calc_actual_withdrawal(-100)


if __name__ == "__main__":
    unittest.main()