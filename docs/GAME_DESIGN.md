# Know Your Place — Game Design Document

**Version:** 0.1 • **Date:** December 16, 2026  
**Creator and product owner:** Rinnyssance  
**Status:** Design specification with three playable local destinations; unapproved milestones remain planned
**Companion documents:** [README](../README.md) · [Agent guidelines](../AGENTS.md)

> Big numbers. Little adventures.

This document defines the intended experience, educational design, visual direction, game systems, and development sequence. It is not a claim that any of the proposed functionality is already implemented. The current coding task and AGENTS.md govern execution; this document does not authorize implementing the full roadmap.

**Implementation note — December 16, 2026:** M1 Corner Store behavior and M2 simple local presentation are implemented with Python/Tkinter and temporary shapes. The owner subsequently authorized two additional playable buildings: Grocery Run for unit-price comparison with a 20% coupon, and The Kitchen for measuring cups/spoons and dimensional analysis. These selected M3 contexts are implemented with independent session progress. Around the Clock, connected quests, movement, and M4–M6 remain unimplemented. Course submission compatibility remains open; Tkinter is a provisional local adapter. See [runtime notes](RUNTIME.md) and the [artwork brief](ART_BRIEF.md). Learner comprehension has not yet been evaluated.

## Update — December 23, 2026

The first playable branch was merged to main on December 16. The owner subsequently approved original art for Malik, Jade, Darnell, Tami and Lena; six location environments; a connected map; an expandable narrative; audio and constrained randomized math for grades 3–8. The existing root game still has three playable lessons. The [current phased integration roadmap](ROADMAP.md) and [world/curriculum design](WORLD_AND_CURRICULUM.md) extend this design, not a claim that the newer scope is implemented. The separately staged reference prototype and audio files may be integrated incrementally while preserving the first-playable lessons and educational principles. Where prior text says the newer scope was deferred, this is the subsequent owner-approved direction; implementation requires focused tasks, tests and review.

## 1. Product vision

Know Your Place is a cozy neighborhood adventure game that happens to teach mathematics. Players explore familiar places, make decisions, help residents, and accomplish everyday goals. Mathematics is the tool they use to navigate the world, not an interruption to it.

The project originated as a Stanford Code in Place final project. Its inspiration is a concern that many people, including adults helping children with homework, struggle to explain foundational concepts such as place value even when they can perform familiar procedures.

**Primary outcome:** help learners develop mental arithmetic, numerical intuition, and flexible reasoning. Place value provides the foundation, rather than defining the entire eventual curriculum.

**Audience:** elementary-school learners, adults rebuilding foundational skills, and anyone seeking greater mathematical confidence. Visual tone should be welcoming across ages, never infantilizing.

### Design pillars

- **Adventure first:** a player has a reason to calculate, such as buying groceries or getting dinner ready.
- **Understanding over memorization:** show the quantities and relationships behind an answer.
- **Multiple routes to a solution:** acknowledge equivalent methods and let learners compare them.
- **Mistakes are exploration:** offer feedback, optional hints, and retries without shame.
- **Transfer to everyday life:** combine skills across locations and situations.
- **Accessible, cozy play:** prioritize comprehension and agency over speed, punishment, or competitive pressure.

### Intended player experience

Curiosity → an attainable goal → reasoning → useful feedback → confidence → another adventure.

No validated learning-outcome claims should be made until the game has been evaluated. A correct answer alone is not evidence of mastery or mental computation.

## 2. Core gameplay

### Main loop

1. Explore the neighborhood or choose a destination from the prototype menu.
2. Approach a location or interact with a resident, sign, or object.
3. Receive a short, contextual goal.
4. Open a math challenge as a dialog over the location.
5. Attempt the challenge, optionally using a visual aid or hint.
6. Receive feedback; retry or examine an alternative strategy.
7. Resolve the task and return to the location or neighborhood.
8. Choose another activity.

The math panel is a temporary interaction rather than an unrelated full-screen worksheet. A player can leave an unfinished activity without being penalized and return to it.

### Interaction and movement

| Interaction | Intended behavior |
| --- | --- |
| Explore | Navigate connected paths; initial prototype may use location buttons instead. |
| Enter | Activate a marked doorway or select a destination. |
| Interact | Use an action control near a resident, counter, shelf, clock, or stove. |
| Answer | Use numeric entry or task-specific controls (e.g., quantity selection or grouping). |
| Hint | Reveal a useful next step without giving away the answer immediately. |
| Check | Validate the response and explain the relevant relationship. |
| Try again | Retain context and allow another attempt. |
| Continue | Close the panel and restore control to the player. |
| Exit / back | Return safely without losing unrelated progress. |

Proposed keyboard controls for a later walkable version: arrows or WASD to move, Enter or E to interact, Escape to close/back. Provide visible controls and pointer alternatives where the platform permits. Do not require movement controls in the first simplified prototype. Pause movement while a modal is active; ordinary simulated time should not advance while a learner is reasoning unless a particular activity explicitly calls for it.

### Progression

Start with approachable values and progressively vary the quantities, representations, and complexity. Optional later progression can track completed adventures, strategies explored, and locations visited. Avoid mandatory countdowns, lost lives, streak pressure, or penalties for mistakes. If scores or rewards are introduced, reward exploration and completion rather than response speed alone.

Possible future modes (not committed requirements): **Explore** for untimed experimentation and **Adventure** for connected goals.

## 3. Neighborhood and activity design

Locations are contexts, not rigid mathematical subject silos. Corner Store, Grocery Run, and The Kitchen each have one playable activity. Around the Clock and the broader activities below remain planned. The neighborhood currently connects destinations through native buttons rather than movement.

| Destination | Visual identity | Example activities | Learning focus |
| --- | --- | --- | --- |
| Corner Store | Small brick storefront, awning, counter, shelves | Pay, make change, combine purchases, distribute snacks | Place value, addition, subtraction, regrouping, sharing |
| Around the Clock | Clock plaza or clock shop, prominent clock, benches | Plan an errand, read a clock, determine elapsed time | Number grouping, time, fractions of a circle, scheduling |
| The Kitchen | Warm home interior, stove, worktop, ingredients | Set a cooking timer, portion a meal, count ingredients | Number decomposition, quantities, time, later measurement |
| Grocery Run | Larger market, produce crates, labeled shelves | Estimate a basket total, stay within budget, compare package sizes | Mental arithmetic, estimation, later unit rates |
| Neighborhood | Homes, paths, crosswalks, trees, signs | Calculate walking time, plan a route, sequence errands | Elapsed time, distance, addition, planning |

The clock location is also a bridge to data visualization: 15 minutes is one quarter of the minute hand's 60-minute revolution, and 30 minutes is one half. A pie chart partitions a whole according to proportions of a dataset; it is not automatically the same representation as a clock. When using a circular daily schedule, label its whole as 24 hours rather than implying a standard 12-hour face represents a full day.

### Proposed world layout

An original, compact contemporary neighborhood with connected paths and readable landmarks. The arrangement below is a design sketch, not final map geometry or a reference-game map.

```text
+------------------------------------------------------+
|  Residential homes        Clock plaza                |
|        |                       |                     |
|    The Kitchen ---- Neighborhood green ---- Grocery  |
|        |                       |             Run     |
|   Walking path -------- Corner Store ---------+      |
|        |                                             |
|  Start / home       Space for future expansion       |
+------------------------------------------------------+
```

Every destination should have an obvious entrance, a reachable path, and a distinctive silhouette/color accent. Do not rely on color alone to identify locations.

### Connected adventure (later milestone)

A resident asks the player to prepare dinner by 6:00 p.m. The player has $20.00, buys ingredients for $6.75 and $8.40, walks home for 12 minutes, and cooks for 30 minutes. The activity can ask for the combined cost ($15.15), remaining budget ($4.85), and latest departure from the market (5:18 p.m., assuming walking and cooking are consecutive with no other delays).

This illustrates how several skills can serve the same narrative. Such multi-location adventures are optional until each underlying interaction works reliably.

## 4. Educational system

**Owner-approved instructional emphasis — December 16, 2026:** Teach base-ten decomposition and regrouping first. Main hints and the initial success explanation use hundreds, tens, and ones, with exchanges that conserve quantity. Other valid strategies remain optional behind “See another way” after success. Separately, the Corner Store includes an optional ordinary U.S. coin tray with pennies (1¢), nickels (5¢), dimes (10¢), quarters (25¢), and add/remove/clear controls. Coin denominations are not restricted to powers of ten. Using the tray total prepares an answer; the player still chooses when to check it.

**Approved activity extensions:** Grocery Run compares net-weight unit prices after applying a coupon to the designated package: 8 oz for $4.00 versus 16 oz for $6.00 with 20% off. The learner selects the better deal and supplies its price per ounce (30¢/oz versus 50¢/oz). The Kitchen uses 1/4 cup of lemon juice and a teaspoon measure, with exact U.S. customary conversion factors and explicit unit cancellation: 1/4 cup × (16 tbsp / cup) × (3 tsp / tbsp) = 12 tsp. These are authored single activities; no generated curriculum or real shopping transactions are involved. Kitchen volume measures and grocery net-weight ounces are distinct quantities. Each activity has its own main explanation and optional alternative; base-ten arithmetic remains the Corner Store foundation and informs the grocery percentage hints.

### Initial curriculum

| Skill | Observable practice |
| --- | --- |
| Place value | Explain that 234 = 200 + 30 + 4; identify digit values. |
| Decomposition and recomposition | Split quantities into useful groups, then combine them. |
| Regrouping | Exchange 10 ones for 1 ten or 10 tens for 1 hundred without changing value. |
| Mental addition and subtraction | Use place value, counting on, or flexible strategies. |
| Making friendly numbers | Bridge to multiples of ten or one hundred. |
| Compensation | Make a calculation easier and correct for the adjustment. |
| Estimation | Predict a reasonable total or range, distinguishing estimates from exact amounts. |
| Reasonableness | Check magnitude, units, and the relationship between a result and the question. |

Fractions, multiplication, division, measurement, ratios, unit prices, geometry, and data visualization are natural future expansions. Introduce them when foundational skills and implementation readiness justify doing so; do not claim that they are part of a finished curriculum.

### Example: one problem, three approaches

A customer buys two snacks priced at 87¢ and 46¢. What is the combined cost?

| Strategy | Reasoning |
| --- | --- |
| Decompose | 80 + 40 + 7 + 6 = 120 + 13 = 133¢ |
| Compensate | 90 + 46 − 3 = 133¢ |
| Make a friendly number | 87 + 13 = 100; 46 − 13 = 33; 100 + 33 = 133¢ |

All three produce the same total: 133¢, or $1.33. Let the player submit the correct amount without forcing a specific mental technique. Offer strategy comparison afterward and allow the learner to explore another method.

### Scaffolding and feedback

Use a progressive hint ladder:

- Rephrase the goal and restate the relevant quantities.
- Offer a representation, such as base-ten blocks, a number line, coins, or a clock.
- Suggest a useful first step, such as making 90 from 87.
- Demonstrate a worked strategy if more support is requested.

Example for an answer of 123¢: “You're close. Try adding the ones separately: 7 + 6 makes 13. What can you do with that extra ten?” Feedback should respond to known features of the answer, not assert an unobserved reasoning process. A correct answer can receive a concise explanation and an optional “See another way” action.

Where practical, allow aids to be hidden or shown. Reduce scaffolding by player choice or demonstrated readiness, not by age, and without turning speed into a requirement.

### Mathematical validation

- Use integer cents for money or another exact representation. Clearly label units.
- Normalize equivalent valid answers (e.g., 133¢ versus $1.33 when both formats are accepted); never assume 133 means dollars.
- Represent elapsed time consistently; verify hour, noon, midnight, and day crossings.
- Use exact fractions and explicitly defined tolerances for estimation or measurement.
- Distinguish grouping by tens from clock base-60 time relationships.
- Ensure generated questions are achievable, sufficiently specified, and checked independently of the UI.
- Avoid requiring a specific response format when another valid representation has the same meaning, unless the format is itself the learning objective.

## 5. Gameplay storyboard

This is the textual production storyboard for the first complete interaction. The earlier concept-art board, “Know Your Place: Math Adventure Board,” is a visual reference; it is not a production tileset. The sequence can be implemented using placeholders before final art is created.

| Panel | Shot / scene | Player action | Visible information and system response |
| --- | --- | --- | --- |
| 1. Arrive | Wide view of the lush neighborhood, with shops and paths | Start the adventure | Neighborhood name and reachable destinations; minimal HUD |
| 2. Approach | View near a warm brick corner store with striped awning | Walk toward the entrance or select Corner Store | Doorway interaction prompt; clear route |
| 3. Enter | Top-down shop interior with shelves and counter | Enter and approach the shopkeeper or counter | Location title; interact prompt |
| 4. Receive goal | Small dialog over the interior | Agree to help calculate two snack prices | “These cost 87¢ and 46¢. How much altogether?” |
| 5. Work it out | Parchment challenge panel; interior remains visible behind it | Enter a total, optionally open a place-value aid | Clearly labeled cost, answer control, hint/check actions |
| 6. Explore | Same panel with a responsive hint area | Request a hint or retry | Number-line or regrouping explanation; no lost lives |
| 7. Resolve | Success state in the panel, same scene | Submit 133¢; optionally compare strategies | Confirm $1.33; show a valid calculation; offer alternate method |
| 8. Continue | Back to the store, then neighborhood | Close the panel and leave or choose a new activity | Completion feedback and restored navigation |

### Proposed challenge panel wireframe

```text
+------------------------------------------------+
| CORNER STORE                               [x] |
| Help the shopkeeper                            |
|                                                |
|   Snack A: 87¢          Snack B: 46¢           |
|   How much do they cost altogether?            |
|                                                |
|   Total: [              ] cents                |
|                                                |
|   [Show a hint]               [Check answer]   |
|                                                |
|   Feedback / optional visual aid               |
+------------------------------------------------+
```

On success, replace the feedback area with a short explanation and “See another way” / “Continue” actions. Maintain readable numerals and clear focus indicators. The background does not contain answer-critical information unless the same information is available in the panel.

## 6. Art direction — Neighborhood Nostalgia

### Visual target

A richly detailed 16-bit-inspired, top-down three-quarter-view RPG environment: cozy contemporary storefronts, textured roofs, green public spaces, warm dirt or stone paths, lush trees, and interiors that feel inhabited. The atmosphere is nostalgic and welcoming without being overly childish.

The fourth visual reference provided by the owner is the strongest stylistic direction: prioritize its low-rise neighborhood scale, vegetation, building detail, and walkable composition. These references establish an aesthetic, not assets to trace, extract, or reproduce. Create distinct buildings, geography, character designs, and decorative motifs.

- Use a consistent perspective and pixel density throughout the world.
- Favor legible silhouettes and intentional clusters of pixels over noisy detail.
- Use darker foliage and roof shades to suggest depth; choose a consistent highlight direction (proposed upper-left).
- Design landmarks with unique signage, rooflines, and props.
- Retain a clear walkable path between locations, even in detailed scenes.
- Keep every interior consistent with the exterior's identity and perspective.
- Use original, diverse characters and settings suitable for learners of all ages.
- Use warm parchment panels and subtle pixel borders; ordinary readable typography may be used for math and labels.

### Neighborhood Nostalgia palette

The following palette is the established proposal from the art-direction conversation. Hex values are authored design choices, not sampled measurements of reference images. Additional shades may be derived consistently after visual review.

| Group | Color | Hex | Intended use |
| --- | --- | --- | --- |
| Landscape | Forest | #24563B | Deep foliage, tree shadows |
| Landscape | Leaf | #478C45 | Main tree and shrub tones |
| Landscape | Meadow | #78B64B | Grass and open areas |
| Landscape | Sunlit grass | #B1CF68 | Grass highlights |
| Landscape | Earth | #856344 | Dirt and shadow edges |
| Landscape | Footpath | #BD9866 | Paths and warm ground |
| Landscape | Sandstone | #D9BF91 | Pale paving |
| Landscape | Water | #438DAD | Water features |
| Architecture | Terracotta | #B74732 | Roofs, storefront accents |
| Architecture | Roof shadow | #78302B | Roof depth and shadows |
| Architecture | Slate blue | #28657D | Alternate roofs and signs |
| Architecture | Deep teal | #194454 | Shaded trim |
| Architecture | Golden oak | #AD7848 | Wood, counters, fixtures |
| Architecture | Dark timber | #563B30 | Beams and outlines |
| Architecture | Cream brick | #E4D6B5 | Walls |
| Architecture | Stone | #92958C | Foundation and paving |
| Interface | Parchment | #FFF1D5 | Main panel background |
| Interface | Ink | #292D30 | Main text and numerals |
| Interface | Quest gold | #E8B54B | Goal highlights and rewards |
| Interface | Accent orange | #D98040 | Primary action accents |
| Interface | Success | #398459 | Positive feedback icon/accent |
| Interface | Hint blue | #527EAC | Help and hint icon/accent |
| Interface | Berry | #AC5261 | Attention or retry accent |
| Interface | Panel border | #594638 | Panel outlines and separators |

Use Ink on Parchment for essential UI text. Do not assume accent colors are legible text on every background; test contrast (target at least 4.5:1 for normal UI text and 3:1 for large text or meaningful graphical controls). Pair status colors with symbols and plain-language labels. Use orange and gold sparingly so interactable elements stand out without making the environment feel oversaturated.

### Proposed pixel specifications

| Item | Starting specification |
| --- | --- |
| Terrain tile | 16 × 16 logical pixels |
| Character frame | 32 × 32 logical pixels; transparent background |
| Building/prop dimensions | Multiples of the base grid where helpful; variable height |
| Test reference viewport | 480 × 320 logical pixels (3:2), scaled or letterboxed |
| Display scaling | Integer nearest-neighbor where feasible: no blurred pixel edges |
| UI | Responsive and independently legible; do not require text to match the world's pixel grid |

These are suggested defaults, not implementation commitments. Verify target runtime support and test the relative scale of characters, buildings, and scenery before commissioning a complete set of artwork.

## 7. Rendering layers and world data

The neighborhood must not depend on a single flattened background to convey collisions, entrances, or interactive state. A temporary painted mockup or static scene is acceptable for the prototype, provided interactions stay separate.

| Order, back to front | Visible layer | Responsibility |
| --- | --- | --- |
| 1 | Base terrain | Grass, ground, water, floor tiles |
| 2 | Paths and roads | Walkable route art, paving and transitions |
| 3 | Low decorations | Flowers, small rocks, ground props and shadows |
| 4 | Buildings and objects | Walls, doors, counters, signs, props |
| 5 | Characters | Player and residents; movable or interactive sprites |
| 6 | Interface | HUD, prompts, dialogs, challenge overlays |

For a richer map, split tall props, roofs, tree canopies, and other foreground overhangs into a separate occlusion sublayer rendered above characters where appropriate. Sort overlapping characters and world objects by their ground-contact Y coordinate when needed. Keep overlay UI above all world layers.

### Nonvisual data

- Collision or walkability masks: block walls, solid props, water, and inaccessible tiles.
- Entrance/exit triggers: map a door to a destination and spawn point.
- Interaction zones: link a resident or object to the correct activity.
- Event triggers and state: determine when challenges are available or complete.
- Navigation/spawn markers: define safe entry points and return positions.
- Optional future camera bounds: constrain scrolling without changing world coordinates.

Coordinate and state data should be independent of the image files. The same activity can therefore be opened from a location menu, a placeholder scene, or an eventual fully rendered map.

## 8. Asset production plan

Create the smallest coherent set first. All images used as production assets should be original or appropriately licensed and attributed. Avoid copying a specific commercial game's artwork or character designs.

| Collection | Prototype need | Expanded art requirements |
| --- | --- | --- |
| Exterior terrain | Flat ground and path shapes | Grass variants, path transitions, dirt, stone, water edges |
| Architecture | One identifiable shop and doorway | Modular walls, roof pieces, windows, signs, awnings, homes |
| Nature | Simple trees/bushes or markers | Multi-tile trees, shrubs, flower beds, rocks, shadows |
| Props | Counter and two snack items | Benches, mailboxes, lamps, bins, baskets, produce crates |
| Interiors | One simple store scene | Floors, wallpaper, shelves, counters, kitchen fixtures |
| Characters | Optional player/merchant placeholder | Original directional idle/walk sprites, varied resident designs |
| Store objects | Two price-tagged items | Food, coin imagery, register, shopping baskets |
| Math aids | Number labels, optional blocks/number line | Base-ten blocks, clocks, circular charts, measurement tools |
| Interface | Dialog frame, answer field, controls | Panel borders, focus states, icons, readable type |
| Audio | None required | Original/licensed ambient music and gentle optional effects |

### Asset handoff conventions (proposed)

- Export transparent PNG sprite sheets and tiles where appropriate, using the agreed grid and no smoothing.
- Keep editable originals and final exports distinct; include origin, license/permission, dimensions, and version in an asset manifest.
- Use stable descriptive names (e.g., `terrain_grass_01.png`, `shop_corner_exterior.png`).
- Include sprite frame sizes/order and anchor points. Characters and tall props should align at their ground-contact position.
- Keep collision geometry and interactive zones separate from texture exports.
- Do not add a large asset set, external art dependencies, sound, or fonts until the relevant scope is authorized.

Possible future directories: `assets/concept-art/`, `assets/tilesets/`, `assets/characters/`, `assets/interiors/`, `assets/objects/`, `assets/ui/`. They are proposals, not a record of files that exist.

## 9. Systems and implementation guidance

Python is the initial direction for Code in Place. Confirm the actual course runtime, allowed libraries, graphics/input support, and submission requirements before selecting a rendering framework. Do not bind game logic to an unverified dependency.

| Responsibility | Interface boundary / data |
| --- | --- |
| Math engine | Pure calculations, equivalent-answer validation, units, strategy explanations |
| Challenge catalog | Stable activity ID, learning objective, context, premises, answer type, hint sequence, strategy examples |
| Challenge instance | Concrete generated values, expected result, acceptable formats, attempt/feedback state |
| Game state | Current location, active activity, completions, selected aids, optional return position |
| World/presentation | Scenes, input and movement if supported, rendering, collision, prompts |
| Feedback UI | Show challenge, validate inputs, present hints/explanations, permit retry and continue |

A simple data structure and a few well-named functions may provide these boundaries in the first version. Do not create elaborate engines or abstractions merely to match this table.

### Scene / challenge state flow

```text
Neighborhood / location menu
       |
       v
Location interior or activity scene
       |
       v
Challenge open --> Hint requested --> Challenge open
       |
       +--> Invalid / incorrect --> Feedback / retry
       |
       +--> Correct --> Explanation / alternate strategy
       |                        |
       |                        v
       +--> Cancel ----------> Return to location
                                |
                                v
                             Neighborhood
```

UI input errors (blank, non-numeric, unsupported format) should be distinct from mathematical mistakes. The player should never lose unrelated progress due to a formatting error.

Local/session-only progress is sufficient initially. No accounts, database, analytics, network calls, monetization, or external personal-data collection are necessary for the first release. Change this only with explicit owner approval.

## 10. Accessibility and learner experience

- Maintain strong contrast and readable sizing; use clear language, not tiny decorative pixel fonts for equations.
- Support keyboard and pointer interaction where the runtime permits. Provide visible focus and clear modal dismissal.
- Do not rely on color, sound, or animation alone for important information.
- Avoid flashing effects and excessive motion; allow ample time and no compulsory response countdown.
- Use worded feedback for success and retries; provide optional explanations in digestible steps.
- Make navigation and hints discoverable without crowding the screen.
- Avoid age-based assumptions, ridicule, or labels such as “bad at math.”
- Do not collect children's or other learners' personal information. Any optional research evaluation or data collection requires separate approval and appropriate review.

## 11. Initial development scope and milestones

This is a proposed sequence for owner-approved work, not authorization to implement features now.

| Milestone | Scope | Completion gate |
| --- | --- | --- |
| M0 — Design | README, AGENTS.md, GDD; confirm supported runtime | Direction and constraints documented |
| M1 — Math first | One Corner Store challenge with integer cents, correct-answer logic, hint/retry, alternate strategies, exit | One complete, tested loop; learner can explain the arithmetic |
| M2 — Simple presentation | Menu or simple location scene, readable math pop-up, return navigation | Fully playable without custom pixel art |
| M3 — Additional contexts | Add selected Clock, Kitchen and Grocery activities incrementally | Each new activity has checked calculations and complete feedback |
| M4 — Pixel-art proof | One original exterior/interior and interaction flow, with placeholders elsewhere | Verify asset proportions, rendering, entrances, overlap and readability |
| M5 — Neighborhood | Layered map, movement, collisions, interiors, more linked quests | Safe navigation and complete interconnected adventure |
| M6 — Expansion | Broader curriculum, richer characters/art, optional progression | Prior milestones stable; owner approves expanded scope |

M1 and M2 can be combined if the course environment supports a simple interactive canvas. M4 may begin earlier if the owner prioritizes experimenting with art; graphics must not block working educational logic.

**Explicitly deferred:** a fully explorable map, complete sprite atlas, complex animation, audio, online multiplayer, account systems, advanced adaptive algorithms, full curriculum, and production deployment. No development should begin solely because a feature is described in this document.

### Minimum playable slice acceptance criteria

- Player can start one contextual challenge, understand its goal, and exit.
- Correct, incorrect, blank and unsupported input behave predictably.
- Correct answers and accepted equivalent formats are validated by tested logic.
- At least one optional hint and one alternative strategy are mathematically correct.
- Incorrect attempts receive supportive, useful feedback and permit retry.
- Completion returns the player to the originating location/menu.
- No required response timer, no personal information, no final artwork dependency.
- Owner can explain the calculation and code structure.

## 12. Quality assurance and evaluation

### Representative test cases

| Case | Expected behavior |
| --- | --- |
| 87¢ + 46¢ | 133¢, or $1.33 when dollar notation is accepted |
| 99 + 1 | 100; correct regrouping |
| 234 expanded form | 200 + 30 + 4 |
| 230 + 4 | 234, including a zero in the ones digit of 230 |
| 100¢ − 100¢ | 0¢; zero is valid |
| 12:55 to 1:15 on the same afternoon | 20 minutes |
| 11:50 p.m. to 12:10 a.m. next day | 20 minutes |
| 15 minutes of a minute-hand revolution | 1/4 of the full circle |
| $4 for 8 oz vs. $6 for 16 oz | $0.50/oz vs. $0.375/oz; second option lower |
| Blank or malformed answer | Formatting guidance; no incorrect-math judgment |
| Cancel mid-challenge | Restore navigation safely; no unrelated state loss |
| Retry after incorrect input | Same contextual challenge remains usable |

The unit-price and time tests apply when those features are implemented. Tests listed here are proposed cases, not test results. Add deterministic tests for generated values, normalization, boundaries, and every implemented strategy. Manually inspect gameplay, math overlays, input focus, and feedback at supported display sizes.

### Learning evaluation (future)

Assess whether players can explain more than one valid strategy, recognize place-value relationships, estimate reasonable quantities, and transfer reasoning to novel everyday tasks. Compare comparable pre/post activities or observe strategy choice with informed consent if a formal study is pursued. Do not present anecdotal enjoyment, completion counts, or speed as proof of educational efficacy. Avoid collecting participant data in the prototype.

## 13. Open design decisions

The owner should approve these before they become implementation requirements:

- Course runtime compatibility and final rendering framework.
- Which activity beyond the first Corner Store slice is next.
- Exact map geometry, final scene dimensions, sprite scale, character identity, and character customization.
- Whether optional Explore and Adventure modes or any reward system are needed.
- How and whether to persist progression.
- Which later mathematical topics and assessment methods enter the curriculum.
- Original artwork production workflow and ownership/permissions for any external assets.

## 14. Ownership and document maintenance

Rinnyssance retains the project's stated rights. Do not add open-source licensing language or third-party assets without owner authorization and permission review. Follow the existing AGENTS.md instructions and document relevant asset attribution.

Update this GDD as decisions are approved and distinguish proposals from verified implementation. Read it with README.md and AGENTS.md before planning a new milestone. A change to this document does not itself authorize code changes.

---

© 2026 Rinnyssance. All rights reserved.

