import unittest

from math_logic import HINTS, SNACKS, STRATEGIES, TOTAL_CENTS, check_answer, format_money, parse_money
from game_state import GameState


class MoneyTests(unittest.TestCase):
    def test_equivalent_notations(self):
        for text in ("133", "133¢", "133 cents", "133 cent", "133c", "$1.33", " $ 1.33 ", "00133"):
            with self.subTest(text=text):
                self.assertEqual(parse_money(text), 133)
                self.assertEqual(check_answer(text)[0], "correct")

    def test_units_are_explicit(self):
        self.assertEqual(parse_money("133"), 133)
        self.assertEqual(parse_money("$133"), 13300)
        self.assertEqual(parse_money("$1.3"), 130)
        self.assertEqual(parse_money("$1"), 100)

    def test_zero_and_place_boundaries(self):
        for amount in (0, 1, 9, 10, 99, 100, 133, 234, 999, 1000):
            with self.subTest(amount=amount):
                self.assertEqual(parse_money(format_money(amount)), amount)
        self.assertEqual(parse_money("$0.00"), 0)
        self.assertEqual(check_answer("0")[0], "retry")

    def test_malformed_input_is_not_a_math_mistake(self):
        for text in ("", "  ", "apple", "1.33", "-133", "$1.333", "133.0¢", "$1.33¢",
                     "1,33", "1e2", "NaN", "∞", "1/3", "1"*5000, "１２３"):
            with self.subTest(text=text[:20]):
                self.assertEqual(check_answer(text)[0], "format")

    def test_incorrect_and_regrouping_feedback(self):
        for text in ("123", "132", "134", "$133"):
            with self.subTest(text=text):
                self.assertEqual(check_answer(text)[0], "retry")
        self.assertIn("10 ones", check_answer("123")[1])

    def test_strategies_conserve_value(self):
        self.assertEqual([snack.cents for snack in SNACKS], [87, 46])
        self.assertEqual(TOTAL_CENTS, 133)
        for name, explanation, terms in STRATEGIES:
            with self.subTest(strategy=name):
                self.assertEqual(sum(terms), 133)
                self.assertIn("133", explanation)
        self.assertTrue(STRATEGIES[0][0].startswith("Base ten"))
        self.assertIn("Exchange 10 ones", STRATEGIES[0][1])
        self.assertIn("Exchange 10 tens", STRATEGIES[0][1])
        self.assertEqual(12*10+13, 13*10+3)
        self.assertEqual(13*10+3, 100+3*10+3)
        self.assertEqual(90-87, 3)
        self.assertEqual(7+6, 10+3)


class SessionTests(unittest.TestCase):
    def test_coin_values_and_equivalent_combinations(self):
        first = GameState()
        second = GameState()
        first.change_coin(25, 1)
        for _ in range(2):
            second.change_coin(10, 1)
        second.change_coin(5, 1)
        self.assertEqual(first.coin_total, 25)
        self.assertEqual(first.coin_total, second.coin_total)
        self.assertEqual(first.coin_counts[10], 0)
        first.change_coin(25, -1)
        first.change_coin(25, -1)
        self.assertEqual(first.coin_total, 0)

    def test_coin_total_is_a_draft_not_automatic_completion(self):
        state = GameState()
        for value, count in ((25, 4), (10, 3), (1, 3)):
            for _ in range(count):
                state.change_coin(value, 1)
        self.assertEqual(state.coin_total, 133)
        state.use_coin_total()
        self.assertEqual(state.answer, "133")
        self.assertFalse(state.completed)
        state.submit(state.answer)
        self.assertTrue(state.completed)
        state.clear_coins()
        self.assertEqual(state.coin_total, 0)
        self.assertEqual(state.answer, "133")

    def test_coin_tray_survives_exit_and_does_not_overwrite_typed_answers(self):
        state = GameState()
        state.answer = "$1.33"
        state.show_coins = True
        state.change_coin(10, 1)
        state.open_challenge()
        state.go_back()
        state.open_challenge()
        self.assertEqual(state.coin_total, 10)
        self.assertEqual(state.answer, "$1.33")
        self.assertTrue(state.show_coins)
        with self.assertRaises(ValueError):
            state.change_coin(3, 1)

    def test_cancel_and_resume_preserves_context(self):
        state = GameState()
        state.enter_store()
        state.open_challenge()
        state.submit("123")
        state.next_hint()
        state.show_aid = True
        state.go_back()
        self.assertFalse(state.challenge_open)
        self.assertEqual(state.location, "corner_store")
        state.go_back()
        self.assertEqual(state.location, "neighborhood")
        state.enter_store()
        state.open_challenge()
        self.assertEqual(state.answer, "123")
        self.assertEqual(state.hint_level, 1)
        self.assertTrue(state.show_aid)
        state.submit("$1.33")
        self.assertTrue(state.completed)

    def test_format_retry_success_and_completion_survive_navigation(self):
        state = GameState()
        state.submit("")
        self.assertEqual(state.status, "format")
        self.assertFalse(state.completed)
        state.submit("132")
        self.assertFalse(state.completed)
        state.submit("133")
        state.go_back()
        self.assertTrue(state.completed)
        state.submit("0")
        self.assertEqual(state.status, "correct")

    def test_hints_stop_and_strategies_cycle(self):
        state = GameState()
        for _ in range(20):
            state.next_hint()
        self.assertEqual(state.hint_level, len(HINTS))
        for expected in (1, 2, 0):
            state.next_strategy()
            self.assertEqual(state.strategy, expected)


if __name__ == "__main__":
    unittest.main()
