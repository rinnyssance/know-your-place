"""Three small authored activities. Context and mathematics stay outside Tk."""

from fractions import Fraction

from math_logic import (HINTS, STRATEGIES, cents_per_ounce, check_answer,
                        convert_volume, discounted_cents, parse_teaspoons, parse_unit_price)


SMALL_BAG_CENTS = 400
LARGE_BAG_CENTS = 600
COUPON_PERCENT = 20
SMALL_BAG_OUNCES = 8
LARGE_BAG_OUNCES = 16
LARGE_BAG_SALE_CENTS = discounted_cents(LARGE_BAG_CENTS, COUPON_PERCENT)
SMALL_BAG_RATE = cents_per_ounce(SMALL_BAG_CENTS, SMALL_BAG_OUNCES)
LARGE_BAG_RATE = cents_per_ounce(LARGE_BAG_SALE_CENTS, LARGE_BAG_OUNCES)
RECIPE_CUPS = Fraction(1, 4)
RECIPE_TEASPOONS = convert_volume(RECIPE_CUPS, "cup", "tsp")

# Small dictionaries keep the content easy to read and change. Each entry has
# the same presentation fields, but its own checked mathematics and feedback.
ACTIVITIES = {
    "corner_store": {
        "name": "Corner Store", "number": "01", "kicker": "AT THE COUNTER",
        "heading": "A little help goes a long way.",
        "story": "The shopkeeper is getting two snacks ready.\nCan you help find what they cost together?",
        "done_story": "Both snacks are ready, and the total is settled.\nRevisit your reasoning or head back outside.",
        "action": "Help at the counter →", "title": "Two snacks. One small favor.",
        "intro": "“Could you help me find the cost of these two snacks?”",
        "cards": (("Oat biscuit", "87¢"), ("Apple", "46¢")),
        "question": "How much do they cost altogether?", "input_label": "Total",
        "input_help": "Whole numbers mean cents. For dollars, start with $ (for example, $2.50).",
        "success_title": "Snacks sorted. Thank you!", "success_label": "133¢ = $1.33",
        "hints": HINTS, "strategies": STRATEGIES,
    },
    "grocery": {
        "name": "Grocery Run", "number": "02", "kicker": "AT THE MARKET",
        "heading": "Which bag is the better deal?",
        "story": "Two bags of oats, two prices, and a coupon.\nCompare what you pay for each ounce before choosing.",
        "done_story": "You found the lower price per ounce, coupon included.\nRevisit the comparison or choose another errand.",
        "action": "Compare the bags →", "title": "A good deal, ounce by ounce.",
        "intro": "Choose the bag with the lower price per ounce of net weight. The coupon applies only to the 16 oz bag.",
        "cards": (("8 oz bag of oats", "$4.00"), ("16 oz bag of oats", "$6.00 · 20% off")),
        "question": "Which bag is the better deal, and what is its price per ounce?",
        "input_label": "Price / oz",
        "input_help": "Enter cents per ounce (for example, 40), or dollars per ounce ($0.40/oz).",
        "success_title": "A better deal for the pantry.", "success_label": "16 oz bag · 30¢ per ounce",
        "hints": (
            "Compare the price of one ounce, not just the price of the whole bag. Apply the coupon before dividing the larger bag's price by its ounces.",
            "20% means 20 out of 100. Find 10% of $6.00, then double it to find the discount. Subtract that discount from $6.00.",
            "10% of 600 cents is 60 cents; 20% is 120 cents. The large bag costs 480 cents after the coupon. Divide each bag's price by its ounces.",
            "Worked comparison: 400 cents ÷ 8 oz = 50 cents/oz. (600 − 120) cents ÷ 16 oz = 30 cents/oz. The 16 oz bag has the lower unit price.",
        ),
        "strategies": (
            ("Apply the coupon, then compare", "10% of 600¢ is 60¢, so 20% is 120¢.\n600¢ − 120¢ = 480¢.\n8 oz bag: 400¢ ÷ 8 oz = 50¢/oz.\n16 oz bag: 480¢ ÷ 16 oz = 30¢/oz.\n30¢ per ounce is less than 50¢ per ounce.", (30,)),
            ("Optional: compare equal amounts", "Two 8 oz bags contain 16 oz and cost $8.00.\nThe 16 oz bag costs $4.80 with its coupon.\nFor the same 16 oz, $4.80 is the better price.", (30,)),
        ),
    },
    "kitchen": {
        "name": "The Kitchen", "number": "03", "kicker": "AT THE WORKTOP",
        "heading": "A recipe, a cup, and a spoon.",
        "story": "The dressing recipe needs 1/4 cup of lemon juice.\nYour available measuring spoon holds 1 teaspoon.",
        "done_story": "The lemon juice is measured and the dressing is ready.\nRevisit the unit conversion or head back outside.",
        "action": "Measure for the recipe →", "title": "The right amount, a different tool.",
        "intro": "How many level teaspoons equal 1/4 cup of lemon juice? Use U.S. customary kitchen measures.",
        "cards": (("Recipe amount", "1/4 cup"), ("Your measuring spoon", "1 teaspoon")),
        "question": "How many teaspoons of lemon juice do you need?", "input_label": "Teaspoons",
        "input_help": "Answer in teaspoons (tsp). Reference: 1 cup = 16 tbsp; 1 tbsp = 3 tsp.",
        "success_title": "Measured and ready to mix.", "success_label": "1/4 cup = 12 teaspoons",
        "hints": (
            "The amount of lemon juice stays the same; only its unit changes. Start with cups, pass through tablespoons, and finish in teaspoons.",
            "Use a conversion factor equal to 1: (16 tbsp / 1 cup). Put cup in the denominator so it cancels the cup in your starting amount.",
            "1/4 cup × (16 tbsp / 1 cup) = 4 tbsp. Now multiply by (3 tsp / 1 tbsp) so tablespoons cancel too.",
            "Worked conversion: 1/4 cup × (16 tbsp / 1 cup) × (3 tsp / 1 tbsp) = 12 tsp. Cups and tablespoons cancel; teaspoons remain.",
        ),
        "strategies": (
            ("Dimensional analysis: follow the units", "1/4 cup × (16 tbsp / 1 cup) × (3 tsp / 1 tbsp)\n= (1 × 16 × 3) / 4 tsp = 12 tsp.\nCup cancels cup; tbsp cancels tbsp. The remaining unit is tsp.\nEach conversion factor equals 1, so the amount stays the same.", (12,)),
            ("Optional: convert a full cup first", "1 cup × (16 tbsp / cup) × (3 tsp / tbsp) = 48 tsp.\nOne quarter of that amount is 48 ÷ 4 = 12 tsp.", (12,)),
        ),
    },
}


def check_activity_answer(activity_id, text, choice=""):
    if activity_id == "corner_store":
        return check_answer(text)
    try:
        amount = parse_unit_price(text) if activity_id == "grocery" else parse_teaspoons(text)
    except ValueError as error:
        return "format", str(error)
    if activity_id == "grocery":
        if choice not in ("small", "large"):
            return "format", "Choose a bag as well as entering its price per ounce."
        if choice == "large" and amount == LARGE_BAG_RATE:
            return "correct", "The 16 oz bag costs $4.80 after its coupon: 30¢ per ounce, compared with 50¢ per ounce for the 8 oz bag."
        if choice == "small":
            return "retry", "Compare both prices per ounce after the coupon. The bag with the smaller total price does not always have the lower unit price."
        return "retry", "Check the coupon first, then divide the discounted price by 16 ounces. Your answer should be the price for one ounce."
    if activity_id == "kitchen":
        if amount == RECIPE_TEASPOONS:
            return "correct", "12 level teaspoons give the same volume as 1/4 cup. The measuring tool changed; the amount of lemon juice stayed the same."
        if amount == 4:
            return "retry", "4 is the number of tablespoons in 1/4 cup. Each tablespoon holds 3 teaspoons. Convert once more so the answer is in teaspoons."
        return "retry", "Follow the units: cups → tablespoons → teaspoons. Put the unit you want to cancel on the bottom of each conversion factor."
    raise ValueError("Unknown activity.")
