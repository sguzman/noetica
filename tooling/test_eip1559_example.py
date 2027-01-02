"""Bounded EIP-1559 type-2 fee arithmetic examples, not a transaction validator."""
import unittest

GWEI = 10**9
ETH = 10**18


def fee_breakdown(base, max_fee, max_priority, gas_limit, gas_used):
    """Return effective price, burned base fee and priority payment in wei."""
    if any(type(n) is not int or n < 0 for n in
           (base, max_fee, max_priority, gas_limit, gas_used)):
        raise ValueError("nonnegative integer inputs required")
    if max_priority > max_fee or max_fee < base or gas_used > gas_limit:
        raise ValueError("inconsistent fee or gas bounds")
    priority = min(max_priority, max_fee - base)
    return (base + priority, gas_used * base, gas_used * priority)


class FeeExampleTests(unittest.TestCase):
    def test_capped_priority(self):
        price, burn, tip = fee_breakdown(30 * GWEI, 32 * GWEI, 3 * GWEI, 30000, 21000)
        self.assertEqual(price, 32 * GWEI)
        self.assertEqual(burn, 630000 * GWEI)
        self.assertEqual(tip, 42000 * GWEI)
        self.assertEqual(burn + tip, 672000 * GWEI)
        self.assertEqual(burn + tip, 672 * ETH // 1000000)

    def test_uncapped_priority(self):
        self.assertEqual(fee_breakdown(30, 40, 3, 10, 2), (33, 60, 6))

    def test_zero_tip_at_base(self):
        self.assertEqual(fee_breakdown(30, 30, 3, 10, 2), (30, 60, 0))

    def test_reject_under_base(self):
        with self.assertRaises(ValueError):
            fee_breakdown(30, 29, 3, 10, 2)

    def test_reject_inconsistent_bounds(self):
        for args in [(30, 32, 33, 10, 2), (30, 32, 3, 10, 11),
                     (30, 32, 3, -1, 0), (30, 32, 3, 10, 1.5)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                fee_breakdown(*args)


if __name__ == "__main__":
    unittest.main()
