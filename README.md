# Know Your Place

*Big numbers. Little adventures.*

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
- Mistakes are opportunities for exploration and discovery.
- Mathematical confidence can be developed at any age.
- Learning should be engaging without sacrificing mathematical accuracy.

Know Your Place is a game that happens to teach mathematics, rather than a traditional mathematics lesson disguised as a game.

## Explore the Neighborhood

The planned game world features interconnected locations where players encounter mathematical challenges through everyday activities.

### Corner Store

Make purchases, calculate change, compare prices, share food, and manage money.

### Around the Clock

Explore elapsed time, schedules, timers, numerical relationships, fractions, and circular visualizations.

### The Kitchen

Prepare meals, measure ingredients, divide portions, manage cooking times, and explore quantities.

### Grocery Run

Shop within a budget, compare unit prices, estimate totals, and make purchasing decisions.

### The Neighborhood

Travel between locations, calculate walking times, organize daily activities, and complete interconnected adventures.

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

Future development may introduce increasingly complex concepts, including fractions, multiplication, division, measurement, ratios, geometry, and data visualization.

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

## Development Status

Three-location local playable prototype — December 2026.

The Corner Store now has one complete activity: combine two snack prices using base-ten decomposition and regrouping, request progressive hints or a tens-and-ones aid, retry, and return to the store or neighborhood. An optional coin tray uses ordinary U.S. pennies (1¢), nickels (5¢), dimes (10¢), and quarters (25¢), with add/remove/clear controls. Its total can be copied into the answer field before checking. Other valid strategies stay behind “See another way (optional)” after success. Cents and explicit dollar notation are supported. Answer drafts, coins, and completion are preserved during the current session.

Two more playable destinations are available from the illustrated neighborhood:

- **Grocery Run:** compare an 8 oz bag of oats for $4.00 with a 16 oz bag for $6.00, with 20% off the larger bag. Choose the better deal and enter its discounted price per ounce. Hints explain the coupon and unit price.
- **The Kitchen:** measure 1/4 cup of lemon juice using teaspoons. U.S. customary cup/tablespoon/teaspoon conversion factors, measuring tools, and visible unit cancellation explain dimensional analysis. Fractions are calculated exactly.

Each location has its own hints, visual aid, input validation, retry feedback, optional alternative explanation, and session progress. You can leave an unfinished activity, visit another building, and return to your draft. The scenes still use replaceable temporary drawings.

### Play locally

With Python 3.12+ and Tkinter installed, run:

```text
python game.py
```

On Windows, you can also double-click `Start Game.cmd`. Use the visible buttons or Tab/Shift+Tab to navigate, Enter/Space to activate buttons, Enter to check an answer, and Escape to close/back. No timer, account, installation of extra packages, or final artwork is required. Progress resets when you close the application.

Run checks with `python -m unittest discover -s tests -v` on a graphical desktop. See [runtime and code notes](docs/RUNTIME.md) for details and course compatibility limitations, and the [artwork brief](docs/ART_BRIEF.md) for the four replaceable scene illustrations.

The [Game Design Document](docs/GAME_DESIGN.md) is the central design reference. The prototype implements M1/M2 and the owner-approved Grocery and Kitchen portions of M3. Around the Clock, linked quests, custom pixel artwork, movement, and later milestones remain planned. Code in Place submission compatibility is still unverified.

---

© 2026 Rinnyssance. All rights reserved.
