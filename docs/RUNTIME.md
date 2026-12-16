# Prototype runtime

## Verified local target

This first playable build uses **Python 3.12 and Tkinter/Tk 8.6**, verified on the owner's Windows computer. There are no pip dependencies, network calls, or external assets. Run `python game.py` (or double-click `Start Game.cmd` on Windows).

Python installations on some systems do not include Tk. Check with `python -m tkinter`; a test window should open. A graphical desktop is required. The game uses installed Georgia and Segoe UI fonts with system font fallback; it does not distribute font files.

## Course compatibility remains open

The exact Code in Place course edition, online runtime, permitted libraries, and submission requirements have not been supplied. This is a **local desktop prototype, not a verified online-course submission**. Tkinter is a provisional presentation adapter, not the final rendering-framework decision.

[Stanford's CS106A graphics reference](https://web.stanford.edu/class/archive/cs/cs106a/cs106a.1238/references/graphics/) describes a course graphics wrapper around Tk. That establishes a related graphics approach, but does not establish compatibility with the owner's current Code in Place environment. Check the actual course instructions before submission or committing to its final renderer.

`math_logic.py` contains pure money parsing, coupon/unit-price calculations, and exact volume conversion. `activities.py` holds authored activities and feedback. `game_state.py` tracks each activity session without importing Tk. A future course-specific interface can reuse those modules without depending on `game.py` or `scenes.py`.

## Code tour

- `math_logic.py`: 87¢ + 46¢ arithmetic, money/unit parsing, exact coupon and net-weight unit-price calculations, and U.S. customary volume conversions. Money starts as integer cents; `Fraction` preserves exact intermediate values. The grocery scenario has a whole-cent discounted price, so no retail fractional-cent rounding policy is needed. Money entries use cents or explicit `$` notation.
- `activities.py`: three authored activities, card text, context, hints, strategies, correct-answer checks, and constructive feedback. Grocery completion requires both the correct bag and its unit price. Kitchen accepts equivalent numeric teaspoon amounts (including exact fractions); cup/tablespoon entries receive guidance to convert to the requested target unit.
- `game_state.py`: current location, answer draft, hint step, feedback, completion, alternative strategy, and coin counts. Pennies, nickels, dimes, and quarters are counted using exact integer cents independently of the interface. All progress lasts only for the current process.
- `scenes.py`: independent illustration layer, optional PNG loading, original temporary vector shapes. No movement, collisions, or image-based gameplay detection.
- `game.py`: neighborhood destination buttons, one `GameState` session per location, native input and bag choices, a scrollable challenge overlay, keyboard focus, context-specific visual aids, and safe return navigation. “Use this amount” prepares a Corner Store coin answer; “Check answer” validates it. Drawings are temporary shapes, not final image assets.

Base-ten decomposition and regrouping are the main instructional route. Hints progress from restating the goal to a worked base-ten example, only when requested. Correct answers show the base-ten explanation first; the transfer/friendly-number and compensation strategies remain available only through “See another way (optional)”. A correct answer is not treated as evidence of learning or mastery. Testing learner comprehension remains a separate future activity.

That base-ten emphasis governs Corner Store arithmetic and the grocery coupon hints. The Kitchen's main explanation is dimensional analysis, as requested by the owner. It uses volume units only, without converting ingredient volume to weight. Its reference factors (1 cup = 16 tablespoons; 1 tablespoon = 3 teaspoons) were checked against the [USDA measurement conversion table](https://www.ars.usda.gov/northeast-area/beltsville-md-bhnrc/beltsville-human-nutrition-research-center/methods-and-application-of-food-composition-laboratory/mafcl-site-pages/measurement-conversion-tables).

## Checks

Run all checks on a graphical desktop:

```text
python -m unittest discover -s tests -v
```

For arithmetic/session tests without a display:

```text
python -m unittest discover -s tests -p test_math_logic.py -v
python -m unittest discover -s tests -p test_activities.py -v
```

Interface checks create and destroy real Tk windows. Manually check Tab/Shift+Tab, Enter, Space, Escape, scrolling long hints with the scrollbar or Page Up/Page Down, leaving/reopening drafts in different locations, bag selection, returning after completion, and the minimum 960 × 780 window size. Unit tests cover discounts, unit rates, exact fraction conversions, unit/format mistakes, and supported equivalent answers. No future time, generated-challenge, movement, or linked-quest features are implemented or claimed as tested.
