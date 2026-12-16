"""Session progress, independent of scenes and artwork. Nothing is saved online."""

from dataclasses import dataclass, field

from math_logic import COINS
from activities import ACTIVITIES, check_activity_answer


@dataclass
class GameState:
    activity_id: str = "corner_store"
    location: str = "neighborhood"
    challenge_open: bool = False
    answer: str = ""
    hint_level: int = 0
    show_aid: bool = False
    show_coins: bool = False
    coin_counts: dict = field(default_factory=lambda: {value: 0 for value, name in COINS})
    completed: bool = False
    status: str = ""
    feedback: str = ""
    strategy: int = 0
    choice: str = ""

    @property
    def coin_total(self):
        return sum(value * count for value, count in self.coin_counts.items())

    def change_coin(self, value, change):
        if value not in self.coin_counts or change not in (-1, 1):
            raise ValueError("Choose a supported coin and add or remove one.")
        self.coin_counts[value] = max(0, self.coin_counts[value] + change)

    def clear_coins(self):
        for value in self.coin_counts:
            self.coin_counts[value] = 0

    def use_coin_total(self):
        # Preparing an answer is separate from checking it.
        self.answer = str(self.coin_total)
        self.status = ""
        self.feedback = ""

    def enter_store(self):
        self.location = "corner_store"

    def open_challenge(self):
        self.challenge_open = True

    def close_challenge(self):
        # Preserve the draft, hints, and completion when leaving and returning.
        self.challenge_open = False

    def go_back(self):
        if self.challenge_open:
            self.close_challenge()
        else:
            self.location = "neighborhood"

    def submit(self, text):
        if self.completed:
            return
        self.answer = text
        self.status, self.feedback = check_activity_answer(self.activity_id, text, self.choice)
        if self.status == "correct":
            self.completed = True

    def next_hint(self):
        self.hint_level = min(self.hint_level + 1, len(ACTIVITIES[self.activity_id]["hints"]))

    def next_strategy(self):
        self.strategy = (self.strategy + 1) % len(ACTIVITIES[self.activity_id]["strategies"])
