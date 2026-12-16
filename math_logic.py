"""Corner Store arithmetic. This module does not depend on a graphics library."""

from dataclasses import dataclass
from fractions import Fraction
import re


@dataclass(frozen=True)
class Snack:
    name: str
    cents: int


SNACKS = (Snack("Oat biscuit", 87), Snack("Apple", 46))
TOTAL_CENTS = sum(snack.cents for snack in SNACKS)
COINS = ((1, "Penny"), (5, "Nickel"), (10, "Dime"), (25, "Quarter"))

# Each expression describes a different route to the same total.
STRATEGIES = (
    ("Base ten: combine and regroup", "8 tens + 4 tens = 12 tens; 7 ones + 6 ones = 13 ones.\nExchange 10 ones for 1 ten: 13 tens and 3 ones.\nExchange 10 tens for 1 hundred: 1 hundred, 3 tens, 3 ones = 133 cents.",
     (80, 40, 7, 6)),
    ("Optional: make a friendly number", "Move 13 from 46 to 87 to make 100.\n46 − 13 = 33, so 100 + 33 = 133 cents.",
     (100, 33)),
    ("Optional: round, then adjust", "87 is 3 less than 90.\n90 + 46 = 136; subtract the extra 3: 133 cents.",
     (90, 46, -3)),
)

HINTS = (
    "You are finding the cost of both snacks together. Try combining 87 cents and 46 cents.",
    "Picture 87 as 8 tens and 7 ones, and 46 as 4 tens and 6 ones. Combine the tens, then the ones.",
    "7 + 6 makes 13 ones. Exchange 10 of those ones for 1 ten. How many tens and ones do you have now?",
    "Worked example: 12 tens and 13 ones become 13 tens and 3 ones. Regroup 10 tens as 1 hundred: 1 hundred, 3 tens, 3 ones = 133 cents ($1.33).",
)


def format_money(cents):
    """Display exact integer cents without floating-point arithmetic."""
    return f"${cents // 100}.{cents % 100:02d}"


def parse_money(text):
    """Bare whole numbers mean cents; dollar amounts require a leading $.

    Accept 133, 133¢, 133 cents, $1.33 and $1.3. Reject ambiguous bare
    decimals, negative prices, fractions of a cent, and mixed unit notation.
    Limit input length before integer conversion for predictable feedback.
    """
    value = text.strip().lower()
    if not value:
        raise ValueError("Enter a total first: a whole number of cents, or a dollar amount starting with $.")
    if len(value) > 32:
        raise ValueError("That entry is too long. Try a whole number of cents or a dollar amount starting with $.")
    dollars = re.fullmatch(r"\$\s*([0-9]{1,8})(?:\.([0-9]{1,2}))?", value)
    if dollars:
        whole, fraction = dollars.groups()
        return int(whole) * 100 + int((fraction or "").ljust(2, "0"))
    cents = re.fullmatch(r"([0-9]{1,10})\s*(?:¢|cents?|c)?", value)
    if cents:
        return int(cents.group(1))
    raise ValueError("Use whole cents (such as 150 or 150¢), or dollars with $ (such as $1.50). No fractions of a cent.")


def check_answer(text):
    """Return a status and feedback; formatting is distinct from arithmetic."""
    try:
        amount = parse_money(text)
    except ValueError as error:
        return "format", str(error)
    if amount == TOTAL_CENTS:
        return "correct", "That's the total! Both snacks cost 133 cents, or $1.33. Thanks for helping at the counter."
    if amount == 123:
        return "retry", "Try adding the ones separately: 7 + 6 makes 13. How can you exchange 10 ones for a ten?"
    if amount < TOTAL_CENTS:
        return "retry", "That amount is below the total. Try combining the tens and ones separately, then bring them together."
    return "retry", "That amount is above the total. Try checking the tens and ones separately, or use a hint."


def discounted_cents(cents, percent):
    """Exact exercise arithmetic. The catalog uses whole-cent discounted prices."""
    if cents < 0 or not 0 <= percent <= 100:
        raise ValueError("Use a nonnegative price and a discount from 0 to 100 percent.")
    return Fraction(cents) * Fraction(100 - percent, 100)


def cents_per_ounce(cents, ounces):
    if ounces <= 0:
        raise ValueError("Package weight must be positive.")
    return Fraction(cents) / Fraction(ounces)


def convert_volume(amount, from_unit, to_unit):
    """U.S. customary kitchen volumes; the shared base unit is a teaspoon."""
    teaspoons = {"cup": 48, "tbsp": 3, "tsp": 1}
    if from_unit not in teaspoons or to_unit not in teaspoons or amount < 0:
        raise ValueError("Use a nonnegative volume in cups, tablespoons, or teaspoons.")
    return Fraction(amount) * teaspoons[from_unit] / teaspoons[to_unit]


def parse_teaspoons(text):
    value = text.strip().lower()
    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+|/[0-9]+)?)\s*(?:tsp\.?|teaspoons?)?", value)
    if len(value) <= 32 and match:
        try:
            return Fraction(match.group(1))
        except (ValueError, ZeroDivisionError):
            pass
    raise ValueError("Enter the amount in teaspoons, such as 9, 9 tsp, or 9 teaspoons. Convert other units first.")


def parse_unit_price(text):
    value = text.strip().lower()
    # Bare whole numbers mean cents per ounce, matching the visible input label.
    value = re.sub(r"\s*(?:/\s*(?:oz|ounces?)|per\s+(?:oz|ounces?))\.?$", "", value)
    return parse_money(value)
