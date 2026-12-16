# Know Your Place

*Big numbers. Little adventures.*

## Current Playable Build

Know Your Place is a **Python game** with a Tkinter interface. The current local prototype has an illustrated neighborhood and three playable destinations:

| Destination | What you can play |
| --- | --- |
| **Corner Store** | Combine two snack prices using base-ten decomposition and regrouping. Try an optional coin tray with pennies, nickels, dimes, and quarters. |
| **Grocery Run** | Compare prices per ounce, apply a 20% coupon to the eligible bag, and choose the better deal. |
| **The Kitchen** | Measure a recipe ingredient using cups, tablespoons, and teaspoons. Follow dimensional analysis and visible unit cancellation. |

Every activity includes optional hints, a visual aid, input guidance, supportive retry feedback, and an explanation. Other solution methods stay behind **See another way (optional)**. Each location preserves its own draft and progress during the session, so you can leave an errand and return to it.

### Phase One — Corner Store

![Phase One Corner Store activity showing two snack prices, answer controls, and an optional base-ten tens-and-ones visual aid](docs/screenshots/phase-one-corner-store.jpg)

The first playable Corner Store activity, shown in the current Python/Tkinter build with temporary artwork and the optional tens-and-ones aid open.

The current build is on **[`codex/first-playable`](https://github.com/rinnyssance/know-your-place/tree/codex/first-playable)**. Select that branch on GitHub to view the game files; it has not been merged into `main`.

## Run the Game

Requires **Python 3.12+ with Tkinter** and a graphical desktop. No extra pip packages, account, or network connection are required to play.

To get this branch and launch the game:

```shell
git clone --branch codex/first-playable https://github.com/rinnyssance/know-your-place.git
cd know-your-place
python game.py
```

If you already have a checkout, switch to `codex/first-playable` and pull its latest changes. On Windows, you can also double-click **Start Game.cmd** from the downloaded or cloned project folder.

| Control | Action |
| --- | --- |
| Pointer or Tab / Shift+Tab | Select a destination or move between controls |
| Enter / Space | Activate a button; Enter also checks the answer field |
| Escape | Close the activity, then return to the neighborhood |
| Page Up / Page Down, mouse wheel, or scrollbar | Read longer hints and visual aids |

There is no required response timer. Progress resets when you close the application. This is a local desktop prototype; **compatibility with Stanford's online Code in Place submission environment is not yet verified**. See [runtime notes](docs/RUNTIME.md).

## Check the Game

Run the arithmetic and interface checks from the project folder:

```shell
python -m unittest discover -s tests -v
```

The interface checks open temporary Tk windows and require a graphical desktop. The current build passed 25 tests covering money, coins, discounts, unit prices, exact volume conversions, input handling, navigation, and independent activity progress. See [runtime notes](docs/RUNTIME.md) for checks that can run without a display.

## About

Know Your Place is an educational adventure game designed to strengthen mathematical intuition, number sense, and mental math skills through everyday experiences.

Designed for elementary school students and learners of all ages, the game encourages players to explore mathematics in practical, familiar environments while discovering multiple ways to solve problems.

## Inspiration

Know Your Place was inspired by the realization that many people struggle with foundational mathematical concepts, particularly place value, despite regularly using mathematics in their everyday lives.

Seeing adults struggle to assist elementary school students with mathematics homework raised an important question: How can we make foundational mathematics more intuitive, accessible, and transferable across generations?

Know Your Place explores that question through interactive play.

## Educational Philosophy

- Mathematics is an everyday experience.
- Problems can have multiple valid solution strategies.
- Understanding is more valuable than memorization alone.
- Base-ten decomposition and regrouping lead the arithmetic instruction; other valid strategies are optional.
- Mistakes are opportunities for exploration and discovery.
- Mathematical confidence can be developed at any age.
- Learning should be engaging without sacrificing mathematical accuracy.

Know Your Place is a game that happens to teach mathematics, rather than a traditional mathematics lesson disguised as a game.

## Explore the Neighborhood

The current neighborhood connects three destinations through location buttons. The larger world below is the intended direction, with implemented activities distinguished from future ideas.

### Corner Store

**Playable:** total two snack prices, use coins or a tens-and-ones aid, and explore regrouping. Change-making, sharing food, and broader money activities remain planned.

### Around the Clock

**Planned:** elapsed time, schedules, numerical relationships, fractions, and circular visualizations.

### The Kitchen

**Playable:** convert 1/4 cup of lemon juice to teaspoons using U.S. customary kitchen measures, exact fractions, and dimensional analysis. Portioning and cooking-time activities remain planned.

### Grocery Run

**Playable:** compare an 8 oz bag of oats for $4.00 against a 16 oz bag for $6.00 with 20% off the larger bag. Choose a bag and enter its discounted unit price. Budgets, basket estimation, and additional comparisons remain planned.

### The Neighborhood

**Available now:** an illustrated overview, destination buttons, and separate session progress for each errand. Walking, route planning, and interconnected adventures remain planned.

## Learning Objectives

Initial development will focus on:

- Place value
- Number sense
- Mental arithmetic
- Number decomposition
- Regrouping
- Estimation
- Flexible problem-solving
- Mathematical reasoning

The approved Grocery and Kitchen activities also introduce percentages, unit rates, fractions, volume measurement, and dimensional analysis in their specific contexts. Broader coverage of these topics, along with geometry and data visualization, remains planned.

## Development Roadmap

### Phase 1 — Foundations

- Develop the core mathematical logic.
- Establish accessible gameplay mechanics.
- Introduce everyday mathematical challenges.
- Support multiple problem-solving strategies.
- Provide constructive feedback.

### Phase 2 — The Neighborhood

- Introduce interconnected locations.
- Develop progression and difficulty levels.
- Create multi-step adventures.
- Expand mathematical challenges.

### Phase 3 — World Building

- Introduce original artwork and interactive environments.
- Expand the neighborhood.
- Develop character interactions.
- Introduce additional mathematical concepts.

## Project Origins

Know Your Place originated as a final project for Stanford University's Code in Place program, with the potential to grow into a comprehensive mathematical adventure game.

## Artwork and Development

The prototype uses temporary shapes in the **Neighborhood Nostalgia** palette. Original scene illustrations can replace them without changing the math or progress logic. All four exports use **480 × 320 PNGs** and go in `assets/scenes/`:

- `neighborhood.png` — overview with all three buildings and connecting paths.
- `corner_store.png` — shop interior with shelves and counter.
- `grocery.png` — market interior with produce and two bags of oats.
- `kitchen.png` — warm kitchen with a worktop, measuring cup, and spoons.

Keep prices, buttons, equations, and answer fields out of the scene images; the game supplies live text and controls. See the [artwork brief](docs/ART_BRIEF.md) for composition, palette, editable layers, and export instructions.

The prototype implements M1/M2 and the approved Grocery and Kitchen portions of M3. Around the Clock, linked quests, a walkable world, animation, and further milestones require owner approval. The [Game Design Document](docs/GAME_DESIGN.md) is the central design reference.

## Project Files

| File | Purpose |
| --- | --- |
| `game.py` | Tkinter interface, navigation, controls, and visual aids |
| `activities.py` | Activity content, hints, explanations, and answer checks |
| `math_logic.py` | Arithmetic, exact fractions, conversions, and input parsing |
| `game_state.py` | Activity drafts, coins, hints, and session progress |
| `scenes.py` | Temporary illustrations and replaceable PNG loading |
| `tests/` | Mathematics, session, and interface checks |

Read [AGENTS.md](AGENTS.md), the [Game Design Document](docs/GAME_DESIGN.md), and [runtime notes](docs/RUNTIME.md) before extending the game.

---

© 2026 Rinnyssance. All rights reserved.
