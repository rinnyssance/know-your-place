"""Independent expected values for unit prices, coupons and recipe conversions."""

from fractions import Fraction
import unittest

from activities import (ACTIVITIES, LARGE_BAG_RATE, LARGE_BAG_SALE_CENTS,
                        RECIPE_TEASPOONS, SMALL_BAG_RATE, check_activity_answer)
from game_state import GameState
from math_logic import (cents_per_ounce, convert_volume, discounted_cents,
                        parse_teaspoons, parse_unit_price)


class GroceryTests(unittest.TestCase):
    def test_coupon_and_unit_price(self):
        self.assertEqual(LARGE_BAG_SALE_CENTS, 480)
        self.assertEqual(SMALL_BAG_RATE, 50)
        self.assertEqual(LARGE_BAG_RATE, 30)
        self.assertLess(LARGE_BAG_RATE, SMALL_BAG_RATE)
        self.assertEqual(discounted_cents(600, 0), 600)
        self.assertEqual(discounted_cents(600, 100), 0)
        # Exactness is retained, without inventing a retail rounding policy.
        self.assertEqual(discounted_cents(499, 20), Fraction(1996, 5))
        self.assertEqual(cents_per_ounce(600, 16), Fraction(75, 2))
        with self.assertRaises(ValueError):
            cents_per_ounce(400, 0)
        with self.assertRaises(ValueError):
            discounted_cents(400, 101)

    def test_prices_accept_explicit_units(self):
        for text in ("30", "30¢/oz", "30 cents per ounce", "$0.30/oz", "$0.30 per ounce", "30 cents/ounces"):
            with self.subTest(text=text):
                self.assertEqual(parse_unit_price(text), 30)
                self.assertEqual(check_activity_answer("grocery", text, "large")[0], "correct")

    def test_comparison_needs_correct_bag_and_rate(self):
        self.assertEqual(check_activity_answer("grocery", "30")[0], "format")
        self.assertEqual(check_activity_answer("grocery", "50", "small")[0], "retry")
        self.assertEqual(check_activity_answer("grocery", "30", "small")[0], "retry")
        self.assertEqual(check_activity_answer("grocery", "480", "large")[0], "retry")
        for text in ("", "0.30/oz", "$0.3x", "30%", "30 grams", "-30"):
            with self.subTest(text=text):
                self.assertEqual(check_activity_answer("grocery", text, "large")[0], "format")


class KitchenTests(unittest.TestCase):
    def test_known_us_kitchen_equivalents(self):
        for amount, source, target, expected in (
            (1, "cup", "tbsp", 16), (1, "tbsp", "tsp", 3),
            (Fraction(1, 4), "cup", "tbsp", 4), (Fraction(1, 4), "cup", "tsp", 12),
            (Fraction(1, 3), "cup", "tsp", 16), (48, "tsp", "cup", 1),
            (0, "cup", "tsp", 0),
        ):
            with self.subTest(amount=amount, source=source, target=target):
                self.assertEqual(convert_volume(amount, source, target), expected)
        self.assertEqual(RECIPE_TEASPOONS, 12)
        for source in ("cup", "tbsp", "tsp"):
            converted = convert_volume(Fraction(7, 3), source, "tsp")
            self.assertEqual(convert_volume(converted, "tsp", source), Fraction(7, 3))
        with self.assertRaises(ValueError):
            convert_volume(1, "grams", "tsp")

    def test_equivalent_teaspoon_answers(self):
        for text in ("12", "12 tsp", "12 teaspoons", "12.0", "24/2 tsp", " 12 TSP. "):
            with self.subTest(text=text):
                self.assertEqual(parse_teaspoons(text), 12)
                self.assertEqual(check_activity_answer("kitchen", text)[0], "correct")

    def test_wrong_unit_and_partial_conversion_feedback(self):
        self.assertIn("tablespoons", check_activity_answer("kitchen", "4")[1])
        self.assertEqual(check_activity_answer("kitchen", "0")[0], "retry")
        self.assertEqual(check_activity_answer("kitchen", "48")[0], "retry")
        for text in ("", "4 tbsp", "1/4 cup", "$12", "1/0", "-12", "NaN", "1"*5000):
            with self.subTest(text=text[:20]):
                self.assertEqual(check_activity_answer("kitchen", text)[0], "format")

    def test_each_activity_has_bounded_hints_and_optional_strategies(self):
        for key in ACTIVITIES:
            state = GameState(activity_id=key)
            for _ in range(10):
                state.next_hint()
            self.assertEqual(state.hint_level, len(ACTIVITIES[key]["hints"]))
            for _ in ACTIVITIES[key]["strategies"]:
                state.next_strategy()
            self.assertEqual(state.strategy, 0)


if __name__ == "__main__":
    unittest.main()
