# Know Your Place — Phase 2 Development Plan

**Date:** December 16, 2026  
**Status:** Proposed roadmap; implementation requires owner-directed scope.  
**Companion documents:** [Game Design Document](GAME_DESIGN.md) · [README](../README.md) · [Agent guidelines](../AGENTS.md)

## 1. Phase 2 objective

Move from the first Corner Store experience toward a replayable neighborhood adventure that develops mathematical intuition. This phase should make the game feel more like a game, make place value visible and interactive, and provide varied challenges without manually authoring every question.

Build on the existing playable experience where it is available. The owner reports that the first Corner Store implementation was lightweight. At the time of writing, the default branch contains design documentation, not the playable implementation; inspect/import the actual prototype before making code estimates or choosing a framework.

**Guiding principle:** Know Your Place is a game that happens to teach mathematics. Understanding, confidence, and flexible reasoning matter more than speed or reward accumulation.

## 2. Visual upgrade — establish the neighborhood's identity

Retain the established original, cozy 16-bit Neighborhood Nostalgia art direction in the GDD.

- Give the Corner Store a recognizable exterior and warm, lived-in interior: shelves, counter, price tags, awning, and useful interactive objects.
- Introduce a compact neighborhood map with clear destinations and a consistent three-quarter top-down perspective. Use original art; do not recreate commercial game assets, maps or characters.
- Make the environment the primary view. Open math as a readable pop-up dialog over the game world rather than turning the scene into a worksheet.
- Add visible item selection, basket contents, prices, a quest objective, a simple progress indicator, and contextual interaction prompts only where useful.
- Keep the world pixelated, but let the educational interface use readable typography, generous spacing, high contrast, and large input targets.
- Use the GDD's parchment, ink, terracotta, greens, teal and restrained orange/gold accents. Start with one coherent store scene and a small original asset collection instead of a full sprite atlas.
- Provide clear hover/focus, selected, disabled and confirmation states. Pair visual effects with plain-language feedback.
- Separate terrain, paths, buildings, objects, characters, interaction zones, collision data and math UI. Preserve existing math logic when changing presentation.
- Where runtime permits, consider gentle animations: register opening, items entering a basket, a door transition, a happy merchant, or grouped blocks exchanging. Motion should be optional/nonessential.

**Completion gate:** a learner can start an activity, read quantities and the goal, interact, answer, retry, and return to the store without confusion; pixel assets never obscure math. Verify small-screen/readable layouts and keyboard/pointer support as applicable.

## 3. Procedural challenge engine — many questions, little overhead

Use deterministic, template-based procedural generation rather than requiring an AI API for every question. This supports replayability, local/offline execution, low usage and mathematically reliable answers. An AI-assisted authoring workflow may be considered later for draft templates only; it must not be the unverified runtime source of correct answers.

### Challenge model (proposed, not existing code)

| Field | Purpose |
| --- | --- |
| template_id and version | Stable identity and reproducibility |
| location and task | Everyday activity, e.g., buy snacks or make change |
| skill_id and prerequisites | Place-value or arithmetic learning objective |
| readiness_band and difficulty | Select constrained number ranges and complexity |
| parameter generator | Seeded selection of items, quantities, prices and other premises |
| validity rules | Reject impossible, ambiguous, out-of-scope or unsolvable combinations |
| question text | Render a concise prompt from the same concrete values |
| expected answer and units | Compute from generated values; normalize equivalent answer formats |
| hints and strategies | Derive appropriate explanations from those values |
| instance_id / signature | Identify the actual challenge for repetition tracking |

### Generation pipeline

1. Choose the current destination, skill and difficulty.
2. Choose a compatible challenge template and sample parameters with a seeded local random generator.
3. Enforce constraints (e.g., affordable purchase, realistic positive quantities, targeted regrouping, unambiguous units).
4. Calculate the expected answer independently of the display.
5. Generate a prompt, optional representations, progressive hints and worked solution from the same instance.
6. Reject recent duplicates using a canonical signature (template, normalized parameters and task). Normalize interchangeable operands where they describe the same problem.
7. Present the question and retain its instance across retries.
8. If the valid pool is exhausted or generation exceeds a bounded retry count, use a valid fallback or allow earlier problems to reappear deliberately as practice. Never loop indefinitely.

Unique means substantively different practice, not changing the name of the snack while keeping identical arithmetic. A finite parameter space cannot guarantee infinite uniqueness. Mix number ranges, objectives, contexts, representations and problem structures; reserve deliberate repetition for review.

### Starter template families

| Location | Template | Constraints/example |
| --- | --- | --- |
| Corner Store | Add two prices | 87¢ + 46¢ = 133¢; include targeted exchanges |
| Corner Store | Make change | Pay 500¢ for a 375¢ purchase; change = 125¢ |
| Corner Store | Quantity and total | 3 items at 20¢ = 60¢; only when multiplication readiness is present |
| Corner Store | Missing price | Basket total 95¢; one item 40¢; other item 55¢ |
| Corner Store | Compare/estimate | Distinguish exact answer from an explicitly defined estimate |
| Clock (next candidate) | Elapsed time | 12:55 p.m. to 1:15 p.m. = 20 minutes |
| Kitchen (later) | Combine/share quantities | 24 crackers, 4 equal portions = 6 each, when division is appropriate |
| Grocery Run (later) | Budget and comparison | Select items within a budget; unit-rate extension requires readiness |

Keep currency internally as integer cents. For exact quantities use integers or exact fractions where appropriate. Template difficulty can vary through regrouping, missing operands, number magnitude, number of steps, format, or distractors, not just bigger numbers.

## 4. Learning progression — grade-informed, readiness-driven

Offer a starting skill band, not an age test. Adults and children may choose any band, practice earlier skills, and move up or down. Use grade ranges as suggested curriculum-planning labels, not verified standards alignment or a statement of a learner's grade placement.

| Suggested band | Place-value emphasis | Example adventure skills |
| --- | --- | --- |
| Foundations (K–1) | Counting, bundles of ten, tens and ones, composing/decomposing within 20, then two-digit numbers as ready | Count items, compare quantities, simple addition/subtraction |
| Developing (Grades 1–2) | Tens/ones to hundreds; crossing a ten, regrouping, expanded form | Add prices in whole cents, change, compare totals |
| Fluency (Grades 3–4) | Hundreds/thousands; multi-digit numbers, rounding and flexible computation | Multi-item baskets, equal groups, multiplication/division as ready, elapsed time |
| Extension (Grades 5–6) | Decimal place value, powers-of-ten relationships; earlier skills as needed | Dollar/cents notation, decimal operations, budgets, fractions and unit-rate extensions |

The owner should approve the final curriculum mapping. Before displaying formal grade/standards claims, check the relevant state or Common Core standards and document the mapping.

### Adaptive practice proposal

- Start with learner choice or a brief optional untimed placement activity.
- Track practice by skill and difficulty rather than age. Store progress locally/session-only where supported, not personal data.
- Use recent evidence from the same skill (including attempts, optional hints, and representations) to suggest the next challenge. Do not treat one correct answer or speed alone as mastery.
- Illustrative threshold: after 4 of the last 5 distinct eligible questions are correct on the first mathematical attempt, suggest trying a harder variant. After repeated difficulty, offer a simpler variant or visual support. Tune this during testing; never lock learners into a band based solely on this rule.
- Let the learner override difficulty and revisit earlier concepts. Hints remain available and never cost lives or progress.
- Introduce prerequisite checking before advancing into multi-step skills; keep mixed review intentional and visible.

## 5. Make place value the signature mechanic

The title should mean something in the game itself. Every relevant activity can open a **Place Value Workspace**, an optional tool for understanding a number rather than simply memorizing rules.

### Workspace design

- Show a labeled hundreds / tens / ones chart (expand to thousands or decimal places only when relevant).
- Highlight a selected digit and show its contribution to the whole: in 234, the 3 represents 30, not 3.
- Display base-ten blocks or grouped objects. A learner can make or break a group: 10 ones ↔ 1 ten, 10 tens ↔ 1 hundred. Provide a non-drag interaction alternative.
- Display the numeral and expanded form (234 = 200 + 30 + 4) in sync with the manipulatives.
- Show a number line or friendly-number strategy when it is helpful. Use coins and price tags to connect place value to everyday purchases without conflating coin denominations with digits.
- Represent zero correctly, e.g., 205 = 200 + 0 + 5. Keep the total invariant when regrouping.
- Offer an optional worked explanation after solving; reward exploration of different methods without forcing one solution path.

### Example encounter: the register

The merchant needs the total of two snacks, 87¢ and 46¢. Players can:

1. Enter an answer mentally.
2. Open the workspace and combine 8 tens + 4 tens and 7 ones + 6 ones.
3. Exchange 10 of the 13 ones for a ten, then exchange 10 tens for a hundred: 1 hundred, 3 tens, 3 ones = 133¢.
4. Compare alternatives: 90 + 46 − 3 or 87 + 13 + 33.
5. Continue when the receipt shows 133¢ ($1.33).

When a learner enters an incorrect amount, invite them to check an appropriate relationship or reveal a scaffold; do not claim to know their reasoning unless their interactions demonstrate it.

**Completion gate:** regrouping preserves the quantity, the chart and number remain synchronized, zero is handled correctly, and tool-free answers are accepted.

## 6. Scratch paper, calculator and toolkit progression

Make tools purposeful and available without making assistance feel like a penalty.

| Tool | Educational role | Proposed availability |
| --- | --- | --- |
| Scratchpad | Free space for thoughts, equations and drawings | Available from the first challenge; optional neighborhood notebook presentation |
| Place-value chart / blocks | Visualize composition and regrouping | Available immediately on relevant challenges |
| Number line | Show jumps, compensation and elapsed intervals | Available when suitable for the task |
| Calculator | Check calculations or support multi-step real-world planning | Introduce as a story reward after completing a short introductory set (e.g., five distinct Corner Store tasks), with a freely accessible override; available from the start in accessibility/support mode |

The scratchpad and manipulatives are core learning aids and must not be locked behind perfect answers. Any calculator unlock is a proposed narrative milestone, not a restriction on accessibility. Calculator use should not invalidate a quest. Optional mental-math practice can invite a first attempt before calculation and use the calculator afterward to verify. Distinguish assisted and independent practice in local skill feedback if helpful, without ranking players or punishing assistance.

Keep the first scratchpad simple (text or drawing canvas, erase and clear controls) and local. Do not build a full symbolic calculator or require external APIs. Calculator behavior, keyboard input and safe arithmetic evaluation must be tested; never execute arbitrary input as code.

## 7. Gameplay and rewards — make math consequential

### Recommended core loop

Choose an errand → receive a meaningful goal → work with objects/quantities → reason and interact → review or retry → complete quest → receive a visible neighborhood change or progress reward → choose the next errand.

Proposed gamification:

- **Quest journal:** short errands with a goal and completion feedback; individual questions are steps in a story rather than disconnected quiz screens.
- **Neighborhood progression:** completing a short sample of distinct introductory tasks opens the next destination or brings new activities to the store. Allow optional practice and accessible bypasses where needed.
- **Shop interactions:** take an order, select items, pay, make change, compare alternatives; let the correct result change the basket, register or receipt.
- **Collectibles:** stickers, recipe cards, neighborhood landmarks or cosmetic decorations earned for completing adventures and exploring representations, not for beating a timer.
- **NPC milestones:** help merchants/residents, with short dialogue acknowledging what was accomplished.
- **Skill map:** show skills explored/practiced and suggest new adventures. Do not claim mastery from completion counts.
- **Connected adventures:** after the standalone locations work, buy ingredients, walk home, and cook by a target time. The time is part of the math problem, not a compulsory real-world countdown.

Avoid losing lives, punitive streaks, spending real money, compulsory leaderboards, or rewards exclusively for speed. Encourage retry, support and curiosity. Rewards should never make essential educational content inaccessible.

## 8. Implementation sequence and scope

Implement in small, independently testable slices; retain the lightweight character of the initial prototype. The actual framework, architecture and code locations must be confirmed from the playable prototype.

| Order | Milestone | Deliverable and gate |
| --- | --- | --- |
| P2.0 | Prototype audit | Locate working Corner Store code; inventory runtime, current question handling, state, assets and dependencies; run baseline checks |
| P2.1 | Challenge generation | A small validated catalog of Corner Store templates; seeded reproducibility, duplicate avoidance, correct hints and answer validation |
| P2.2 | Place-value workspace | Interactive chart/blocks, expanded form and at least two alternative solution paths in the store |
| P2.3 | Visual polish | One original 16-bit store scene and math overlay; clear interaction states, readable UI and reliable return navigation |
| P2.4 | Readiness and toolkit | Selectable skill bands, simple local progression, optional scratchpad and calculator introduction with accessibility override |
| P2.5 | Adventure loop | Quest journal, visible completion feedback, one repeatable errand chain and nonpunitive rewards |
| P2.6 | Neighborhood expansion | Add one new destination (recommend Around the Clock first), then Kitchen and Grocery Run individually as owner approves |
| P2.7 | Connected quest and polish | One multi-location adventure, tested transitions, curriculum review and usability checks |

P2.1–P2.3 are the recommended minimum next release. P2.4–P2.7 can be staggered to avoid overbuilding. Visual experimentation may happen in parallel with math logic once authorized, but do not block playable mechanics on artwork.

**Deferred:** complete town art and animations, online services/accounts, AI-generated runtime questions, network analytics, advanced adaptive ML, competitive multiplayer, full K–12 curriculum, formal educational efficacy claims, and monetization. These require separate approval.

## 9. Acceptance checklist

- [ ] Audit and document the actual prototype before changing implementation.
- [ ] Generate reproducible, valid instances for each implemented template across many seeds; verify bounds, units, expected result and explanations.
- [ ] Avoid accidental recent repeats; test small/exhausted pools and intentional review.
- [ ] Check zero, place-value boundaries (9→10, 99→100), regrouping across columns, equivalent formats, blank/malformed input, negative or impossible change, and dollar/cents conversion.
- [ ] Verify each displayed alternative strategy independently against the expected answer.
- [ ] Confirm chart/block exchanges preserve value and support keyboard-compatible alternatives where possible.
- [ ] Check learner-selected bands and progression; make hint, retry, tool choice and accessibility overrides behave as intended.
- [ ] Test scratchpad and calculator without arbitrary code execution or loss of unrelated progress.
- [ ] Check map/store interaction, scene transitions, modal dismissal, focus, cancellation and retry.
- [ ] Inspect readable math UI at supported display sizes, including long prompts and larger values.
- [ ] Ensure original/licensed assets are tracked, no personal-data collection is introduced, and no speed pressure is mandatory.
- [ ] Clearly distinguish planned functionality, completed implementation and verified behavior in documentation.

## 10. Open decisions

- Which runtime and graphics approach does the existing Corner Store prototype use?
- Which visual assets should be produced first beyond the store?
- Which readiness bands and curriculum standards should the first public release cover?
- Does the five-challenge calculator introduction suit the owner, or should it be available at all times?
- Which collectibles and next-destination progression feel natural to the world?
- Should session progress persist on the local device, subject to owner approval?

These decisions, thresholds and milestone ordering are recommendations, not finalized product requirements. Review them with the owner before implementation. Do not modify game code merely because this plan exists.

---

© 2026 Rinnyssance. All rights reserved.
