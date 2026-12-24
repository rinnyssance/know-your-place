# AGENTS.md — Know Your Place

## Project identity

Know Your Place is a game that happens to teach mathematics. It is an original Rinnyssance project that originated as a Stanford Code in Place final project.

Its purpose is to develop mental arithmetic, mathematical intuition, number sense, and flexible problem-solving through everyday adventures. Place value is the starting point, not the limit of the curriculum.

Audience: elementary school students and learners of all ages, including adults rebuilding foundational mathematical skills.

## Current status and scope

- A local Python prototype implements M1/M2 and owner-approved Grocery and Kitchen activities from M3 as of December 2026; see docs/RUNTIME.md. Course submission compatibility remains unverified. Other M3 contexts and M4–M6 remain pending approval.
- The README distinguishes implemented functionality from the intended roadmap. Read docs/GAME_DESIGN.md as the central design reference before planning or implementing a milestone.
- The first implementation should prioritize working game mechanics over artwork.
- Do not implement features merely because they appear in the roadmap. Follow the owner's current task and approved scope.
- Do not assume a specific graphics framework, deployment platform, or final technology stack. Python is the initial direction for Code in Place; verify course runtime constraints before selecting libraries.
- Do not introduce pixel art, sprite sheets, animated characters, databases, authentication, paid services, or unnecessary dependencies in the initial prototype unless requested.
- The owner should be able to understand, explain, and modify the code. Prefer beginner-friendly solutions and explain nontrivial decisions.

## Educational principles

1. Teach through meaningful everyday activities rather than disconnected worksheets.
2. Support multiple mathematically valid approaches to the same problem.
3. Explain why a strategy works, not just whether an answer is correct.
4. Treat mistakes as opportunities for discovery. Offer actionable hints, alternative representations, and opportunities to retry.
5. Build understanding and confidence before emphasizing speed. Do not make timed arithmetic or speed-based scoring mandatory.
6. Use visual and concrete representations as optional scaffolding; gradually reduce assistance as learners gain fluency.
7. Avoid language that shames, infantilizes, or makes assumptions about learners based on age.
8. Maintain mathematical accuracy. Do not present a single method as universally superior.
9. Distinguish estimation tasks from exact-answer tasks. Accept valid equivalent representations when appropriate.
10. Do not claim demonstrated learning outcomes without evaluation.

## Initial learning goals

- Place value and expanded form
- Number sense and numerical relationships
- Mental addition and subtraction
- Decomposition and recomposition
- Regrouping and exchanging equivalent quantities
- Making friendly numbers and compensation
- Estimation and checking reasonableness
- Flexible reasoning and choosing efficient strategies

Example: 87 + 46 can be solved by decomposing into tens and ones, adding 90 and compensating by subtracting 3, or making 100 by transferring 13 from 46. Each strategy should preserve the original mathematical value.

Future curriculum may include fractions, multiplication, division, measurement, ratios, unit rates, geometry, and data visualization. These are planned expansions, not mandatory initial features.

## Game world

Locations are interconnected contexts, not rigid subject silos.

| Location | Possible activities |
| --- | --- |
| Corner Store | Purchases, change, comparing prices, sharing food, quantities |
| Around the Clock | Elapsed time, timers, scheduling, fractions of a circle, angles, pie-chart connections |
| The Kitchen | Portions, cooking durations, measuring ingredients, recipe quantities |
| Grocery Run | Budgeting, estimation, comparing unit prices, price per ounce |
| Neighborhood | Walking distances and times, routes, scheduling and connecting errands |

Long-term adventures may combine locations: shop within a budget, walk home, cook a meal, and finish by a scheduled time.

The initial version may use menus, simple shapes, text, and buttons instead of a navigable graphical world.

## Gameplay and feedback

- Give players meaningful goals and choices.
- Make challenges feel like activities in the world, not a sequence of arbitrary arithmetic questions.
- Where appropriate, allow players to choose strategies or discover alternate solutions after answering.
- Support hints without immediately revealing the answer.
- Provide feedback that explains the mathematical relationship.
- Keep optional gameplay timers distinct from instructional problems involving time.
- Explore and Adventure modes are possible future designs, not committed requirements.
- Difficulty should reflect mathematical readiness rather than age alone.

## Mathematical correctness

- Represent monetary amounts using integer cents or another exact representation; avoid binary floating-point rounding errors for money.
- Represent elapsed time using consistent units and handle crossings of hours, noon, midnight, and days when relevant.
- Label units explicitly and normalize units before comparing quantities or unit prices.
- Use exact fractions where appropriate; define acceptable tolerances explicitly for measurement or estimation tasks.
- A clock face represents a 60-minute cycle on the minute hand and a 12-hour cycle on the hour hand. Distinguish these from a 24-hour day when connecting clocks to circular charts.
- Regrouping must conserve quantity: ten ones equal one ten, ten tens equal one hundred, and so on.
- Verify generated challenges have valid, achievable answers and sufficient information.
- Test alternative strategies against the same expected result.

## Architecture guidance

When implementation is authorized:

- Start with the smallest playable, testable vertical slice.
- Separate mathematical logic, challenge generation, game state, feedback, and presentation as the project grows.
- Keep mathematical functions independent of the graphics layer where practical.
- Prefer small, descriptive functions, clear names, and straightforward control flow.
- Use standard-library tools when suitable and supported by the target runtime.
- Keep visual assets replaceable so original artwork can be introduced later without rewriting the mathematical engine.
- Add abstractions only when they solve an actual problem; avoid premature architecture.
- Do not invent a folder structure or claim modules exist until they are implemented.

## Accessibility and privacy

- Use readable text, sufficient contrast, and clear instructions.
- Do not communicate correctness or state through color alone.
- Aim for keyboard-friendly interaction where supported.
- Avoid unnecessary motion and provide alternatives to time pressure.
- Do not collect children's or other learners' personal information, add analytics, accounts, or external data transmission without explicit owner approval and appropriate privacy review.
- Keep initial gameplay usable without personal data.

## Testing and quality

- Test core mathematical logic independently of the interface.
- Cover zero, place-value boundaries, regrouping, equivalent solutions, incorrect answers, and relevant money/time/unit edge cases.
- Use deterministic test cases for random challenge generators when practical.
- Manually verify the affected gameplay flow when a runnable interface exists.
- Run available tests before reporting completion. If tests cannot be run, explain why; never invent results.
- Update documentation to distinguish implemented, experimental, and planned features.

## Agent workflow

1. Read this file and README.md before making changes.
2. Inspect the existing repository and relevant files.
3. Identify the requested scope, constraints, and any assumptions.
4. Make focused changes; preserve unrelated work and existing conventions.
5. Verify mathematical behavior and run relevant tests.
6. Report what changed, what was verified, limitations, and outstanding decisions.
7. Ask the owner before materially changing the curriculum, product identity, licensing, technology direction, or project scope.

Do not overwrite user work, expose secrets, perform destructive Git operations, publish releases, deploy services, or change repository visibility without explicit authorization.

## Ownership

© 2026 Rinnyssance. All rights reserved.

Do not add MIT or other open-source license text, imply that the project is open source, or grant reuse permissions without the owner's explicit approval. Do not introduce third-party code or artwork without checking its license and documenting required attribution. Public repository visibility is not permission to relicense the project.



## Owner-approved next phase (December 23, 2026)

The owner has now requested the original five-character set, six interiors, connected neighborhood, optional audio, cohesive growing character stories and randomized grade 3–8 math. This approves source asset intake and a phased roadmap; it does not authorize every implementation milestone or technology migration in one change. The main branch contains the first playable lessons (PR #1 merged). The central GDD remains the historical foundation; read docs/ROADMAP.md, docs/WORLD_AND_CURRICULUM.md, audio_manifest.json and the credits before the next targeted implementation. Preserve base-ten strategy, optional alternatives, exact-answer semantics and existing tests.

Maintain the seven stable location IDs from the connected-world reference prototype and keep the existing game entry point intact while integrating an approved vertical slice. The separate prototype is reference code, not an installed update. Use tested data-driven grade/skill/context problem templates; for new rounds generate fresh constrained values, preserve the active problem during hints, retries, re-entry and reload, accept equivalent answers and clearly label units. Treat story/dialogue as optional and extensible; no compulsory countdown or punishment. Do not hardcode a player's age or invent established character relatives.

Before adding any asset, dependency, font, music, sound or educational resource, verify provenance and applicable licensing. Update root README.md with the full creator/source/license and modification notes, even when attribution isn't required; keep file-by-file provenance in docs/ASSET_INVENTORY.json and per-audio metadata in audio_manifest.json. Artistically original AI-assisted assets are marked as such, not automatically CC0. Preserve all existing rights; no open-source license or blanket public-domain declaration. Use original references, not copied proprietary assets. The owner authorized publication of these approved source packs to the existing public repository; this does not authorize changing repository visibility, releasing other private assets or deploying.

Audio is optional; use the proposed semantic event hooks and independent volume/mute controls; no delay or re-roll from audio, no harsh incorrect-answer buzzer, no runtime network fetch, no audio-only math feedback. The market-room alternative is OFF pending listening review; the default remains quiet room tone. Test fallback if no mixer/device exists. Human GUI and audio playtesting precede any release.

Keep original source archive branch separate from the day-to-day development branch; use checked runtime files and archive index/restore script. Review source and tests, follow focused PR gates, don't blindly replace first playable code, and report actual verification and limitations. The source archive contains earlier source packs, including superseded candidates; select production assets using the current manifest and owner-approved designs.
