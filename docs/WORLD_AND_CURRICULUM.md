# Know Your Place: connected neighborhood and adaptive math
**Draft for Erin / Rinnyssance's approval.**

## World design
The player starts on the residential path leading to Neighborhood Commons. Lena, Grocery Run, and Tami form the north shopping row. The Corner Store and Jade frame the community plaza. Darnell occupies the connected eastern wooden waterfront. The southeast fenced plot is reserved for future expansion. A scrollable or fit-to-window map can use 960×640 logical coordinates with 32px chibi feet-anchored sprites. Preserve each existing 480×320 interior.

The six draft portal IDs are garden_sewing, grocery, kitchen, corner_store, music_studio, and fishing_pier. Enter via the world approach marker or accessible direct-visit button, spawn in the corresponding interior, and return to that exact exterior entrance. Darnell's portal is on the boardwalk, not on the water. Geometry is conservatively estimated and independently reachability-tested; tune with actual visual playtesting.

## Narrative fabric (not a mandatory linear campaign)
- Malik is the curious neighborhood connector. No age, family relation, or fixed protagonist biography is locked without owner approval.
- Jade brings the neighborhood together through music. She makes recordings of everyday sounds and organizes plaza performances. Themes: creativity, collaboration, timing and patterns.
- Darnell patiently mentors Malik at the waterfront, teaches observation and uses catch logs to reason about chance and change. Themes: measurement, data and stewardship.
- Tami sees cooking as community care. She shares family recipes and combines them with new flavors; Lena's produce and the grocer's supplies connect her to the other locations.
- Lena grew up making useful things. She runs a greenhouse and sewing workshop, grows ingredients for Tami, repairs bags, and helps Jade make decorations.
- Corner Store and Grocery Run need eventual named original shopkeeper designs. For now, generic neighbors with no new portrait, not secretly Malik or another existing character.

Start with casual greetings; unlock optional short dialogue beats by completing practice, not by requiring specific randomness or punishment. Events can recur, evolve, and include more characters later. Example: Jade prepares a plaza gathering, Tami plans servings, Lena scales a cloth banner, Darnell shares a catch chart. Each is a real interaction with math; no mandatory cutscenes. Example: garden-to-table links planting counts, grocery comparisons, and recipe quantities. A future new resident plugs into the registry with an ID, location, portrait, connections, optional quest/event hooks, and skill templates.

## Grade and practice design
The prototype includes 36 **starter families** (one sample problem family for each of six locations × six grades). It is not yet a full implementation of all six stations at each location. Expand the existing authored station data into this same generator abstraction, retaining multiple grade-appropriate templates per skill and location. Context and math must match: note duration at piano, area at raised bed, catch probability at fishing spot, etc.

| Grade | Proposed emphasis |
|---|---|
| 3 | Whole numbers, regrouping, equal groups, basic area, simple data |
| 4 | Multi-digit arithmetic, full groups/remainders, like-denominator fractions, perimeter, measurement |
| 5 | Fraction/decimal computation, exact quantities, unit conversions |
| 6 | Ratios, unit rates, introductory proportional reasoning, numerical data and simple equations |
| 7 | Percents, proportional reasoning, probabilities, scale relationships |
| 8 | Linear relationships, unknowns, Pythagorean reasoning, deeper data interpretation |

The progression is broadly informed by Virginia's 2023 mathematics standards; this is not formal standards alignment. Source: Virginia Department of Education, Standards of Learning for Mathematics, https://www.doe.virginia.gov/teaching-learning-assessment/instruction/mathematics/standards-of-learning-for-mathematics (accessed December 23, 2026). Review grade-specific SOL documents and pilot with teachers/learners before claiming alignment.

### Generation contract
A template owns its skill, grade, narrative prompt, safe parameter generator, exact answer, units and hint strategy. Construct from valid integers or Fractions rather than generating arbitrary random values and hoping they work. Use cents for money, positive lengths, integer grouping, valid probabilities, exact rate relationships, nonnegative change and bounded values. Make geometry by choosing valid dimensions or Pythagorean triples. Prefer simple whole or terminating quantities with younger grades; accept exact fractions where needed. The game may generate repeated values across distant sessions; immediate identical fingerprints are rejected. Seed RNG in tests. Save active parameters and answer so a retry, hint, reopening, or redraw does not change the problem. A fresh round generates new numbers. Choice options, if added, must be distinct and plausible; one correct answer. Avoid time pressure and correctness grading based on random outcomes. Add a learner-selected grade and skill review mode rather than hard-coding progression by age.

### Integration plan
1. Review and approve this draft map and proposed stories.
2. Register world, all six scene locations, map portals and character records in the current rinnyssance/know-your-place branch. Preserve existing implemented Corner Store, Grocery Run and Kitchen lessons. Use the packaged standalone prototype as a tested model, not a blind replacement for game.py.
3. Move from one sample family per grade per location to full station-specific question templates, including hands-on visual aids, equivalent answers and contextual hints. Keep stable session problem seeds/drafts and persist progress when appropriate.
4. Implement optional relationships/events as data, with independently tracked completion and no mandatory order.
5. Playtest transitions, collision boundaries, keyboard access, mobile/desktop target decisions, accessibility, mathematical accuracy and grade difficulty. Maintain the existing Tkinter target until the owner chooses a different runtime. Integrate sound later.

## Prototype limitations
The prototype is separate from GitHub. The core geometry, portal transition and question generator tests ran; the actual Tk window could not be opened in the headless environment. GUI, collisions as displayed, responsive behavior, story progression and curricular coverage need human playtesting. The five original NPC/player sprites and six interiors are copied from the approved saved asset packs, not redesigned. Generic shopkeepers remain unnamed. The event threads are design data, not playable quests.
