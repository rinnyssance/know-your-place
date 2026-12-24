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

The first playable build was merged into `main` in [PR #1](https://github.com/rinnyssance/know-your-place/pull/1) on December 16, 2026. The development branch adds the first walkable route from [Issue #3](https://github.com/rinnyssance/know-your-place/issues/3).

### Walk to Tami’s kitchen

Choose **Walk to Tami’s kitchen** in the neighborhood bar. Guide Malik north from the houses, around the plaza and east to the gold marker by the kitchen. Use **arrows or WASD** to move and **E** at a marker or near Tami. Walk around the island to the measuring counter to help with the lemon juice. Closing the lesson returns you to the same spot. Escape leaves the kitchen at its outdoor entrance, then ends the walk.

You can also use Tab and Enter or click the visit, conversation, measurement and exit buttons. The three original lesson buttons remain available even when map art cannot load. The walk uses a fixed 960 × 640 canvas plus controls. Smaller displays may clip it.

**Implementation and credits.** Codex assisted with the Python/Tk integration and tests. `neighborhood.py` selects the kitchen portal, Tami and the measure station from the connected-world pack. It shares collision and transition logic with `prototypes/connected_world/world_model.py`. Keep that directory with the game. `walk_view.py` uses the credited neighborhood and kitchen PNGs, Malik’s directional frames and Tami’s idle frame unchanged on disk, scaling by whole factors in Tk. No new assets, fonts, packages or curriculum sources were added. The original kitchen session owns answers, hints and completion for both routes.

Only the kitchen opens from the walk. Other interiors, additional character interactions, grade-specific practice, audio and local saves remain future work. Progress lasts until the game closes. Human playtesting and owner review remain pending.

## Run the Game

Requires **Python 3.12+ with Tkinter** and a graphical desktop. No extra pip packages, account, or network connection are required to play.

To get this branch and launch the game:

```shell
git clone --branch codex/world-assets-and-roadmap https://github.com/rinnyssance/know-your-place.git
cd know-your-place
python game.py
```

If you already have a checkout, select the branch you want to run and pull its latest changes. On Windows, you can also double-click **Start Game.cmd** from the downloaded or cloned project folder.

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

The root first-playable prototype uses temporary shapes in the **Neighborhood Nostalgia** palette. The original scene illustrations are now staged in the separate connected-world reference prototype and exact source archives. For the legacy renderer the four **480 × 320 PNG** scene slots are:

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


## Approved neighborhood and audio development handoff (December 23, 2026)

**Status** — The root game uses the approved map and kitchen for the optional walk described above. The standalone prototype still demonstrates the wider world.

![Approved original connected neighborhood map, with plaza, six shops and waterfront](prototypes/connected_world/assets/scenes/neighborhood.png)

*Original neighborhood concept used by the standalone connected-world prototype; final gameplay geometry still needs desktop playtesting.*

- [Development roadmap](docs/ROADMAP.md) — seven milestones, growing character relationships, grade 3–8 randomized mathematical activities, audio, persistence and playtesting.
- [World and curriculum design](docs/WORLD_AND_CURRICULUM.md) — neighborhood map/portal layout; event hooks for Malik, Jade, Darnell, Tami and Lena; 36 starter problem families; constraints and hints.
- [Connected-world reference prototype](prototypes/connected_world/README.md) — run independently with `cd prototypes/connected_world` then `python game.py`. Contains seven scenes, original sprites, safe portal routes and starter question generation. Do not overwrite the root game with it.
- [Audio manifest](audio_manifest.json) and [audio files](assets/audio/) — 42 game-ready cues covering seven location soundscapes. Proposed semantic event routing, not yet connected to root UI. Validate the loaded package with `python tools/validate_audio_assets.py`.
- [Codex start prompt](docs/CODEX_START_PROMPT.md) — open the development branch in Codex and use the roadmap for the next focused PR. [Agent rules](AGENTS.md) preserve existing pedagogy and ownership.

The exact nine owner-approved source archives are kept on the [source archive branch](https://github.com/rinnyssance/know-your-place/tree/assets/source-packs-2026-12/asset-packs) so the normal development branch does not include duplicate ZIP history. The [archive index](docs/SOURCE_PACK_INDEX.json) records byte counts, SHA-256 checksums and original ZIP/part paths. See the archive branch's README and restore script to reconstruct all nine byte-for-byte. Do not build against paths inside compressed ZIPs; use extracted runtime files and approved source material. The full character and environment packs include higher-resolution source art, per-object sprites, additional poses, integration prompts and diagrams for later milestones.

### Source archive inventory

| Source pack | Material credited | Archive storage |
| --- | --- | --- |
| Corner-Store-Environment-Pack.zip | Corner Store scene, storefront, plans and objects | Complete ZIP |
| Darnell-Fishing-Pier-Environment-Pack.zip | Darnell fishing pier, objects, maps and math example | Complete ZIP |
| Grocery-Run-Environment-Pack.zip | Grocery Run scene, market storefront, objects and station metadata | Complete ZIP |
| Jade-Music-Studio-Environment-Pack.zip | Jade music studio, instruments, objects, notation and early optional prototype audio | 2 exact byte parts |
| Know-Your-Place-Complete-Character-Kit.zip | Malik, Jade, Darnell, Tami and Lena character art, all frame sheets, portraits, action sprites and registry | 3 exact byte parts |
| Tami-Kitchen-Environment-Pack.zip | Tami kitchen interior, storefront, cooking props and station metadata | Complete ZIP |
| Know-Your-Place-Audio-Asset-Pack.zip | 39 CC0 assets, 3 generated pieces, masters, credits and plan | 4 exact byte parts |
| Know-Your-Place-Connected-World-Prototype.zip | Neighborhood map, scenes, sprites, geometry, reference prototype and math design | Complete ZIP |
| Lena-Garden-Sewing-Environment-Pack.zip | Lena greenhouse and sewing cottage, props, maps and math examples | 2 exact byte parts |

## Credits and attribution

**Original game concept, creative direction and project ownership:** Erin Joel Moore (Rinnyssance).

**Original art and world design:** Malik, Jade, Darnell, Tami and Lena; original design direction by Erin, AI-assisted art production, scene composites, character portraits and directional/action frames, environment and object illustrations, corrected musical-note art, visual assets, reference/concept sheets, maps and diagnostics produced with ChatGPT. The table above credits the full contents of all approved packs, including every original visual asset in each collection. The [detailed credits](docs/ASSET_CREDITS.md) and [file-by-file source inventory](docs/ASSET_INVENTORY.json) identifies every archived file, exact filename, SHA-256, creator/source and license. These are project-original assets, not a blanket public-domain dedication.

**Code and educational design:** Erin / Rinnyssance and ChatGPT/Codex AI-assisted development. The existing repository's Git history records actual code contributions. Original standalone Python examples, prototype code, challenge generators, validators and docs are included under the same project provenance. The Jade pack's early optional synthesized prototype tones are project-original materials; use the dedicated verified CC0 instrument/effect pack and generated music for current audio integration.

**Inspired by:** everyday neighborhood life and a cozy pixel-art RPG direction. [VA Is Not Boring](https://va-is-not-boring.vercel.app/) was a visual reference for the owner's design discussion, not a source of production assets or copied game code. The project has its own original character and map designs.

**Educational references:** [Stanford Code in Place](https://codeinplace.stanford.edu/) (project origins), [Virginia Department of Education 2023 Mathematics Standards of Learning](https://www.doe.virginia.gov/teaching-learning-assessment/instruction/mathematics/standards-of-learning-for-mathematics) (broad curriculum guidance, not formal alignment), [USDA measurement conversion table](https://www.ars.usda.gov/northeast-area/beltsville-md-bhnrc/beltsville-human-nutrition-research-center/methods-and-application-of-food-composition-laboratory/mafcl-site-pages/measurement-conversion-tables) (existing kitchen activity).

**Tools and third-party software:** no runtime package or font binaries are bundled by this handoff. The existing root game requires only Python and Tkinter.

| Tool / resource | Attribution and license reference |
| --- | --- |
| Python 3.12+ / standard library | Python Software Foundation and contributors; [Python license and notices](https://docs.python.org/3.12/license.html). |
| Tkinter and Tcl/Tk | Python standard-library interface to Tcl/Tk; Tcl/Tk authors and contributors, [Tcl/Tk license terms](https://www.tcl-lang.org/software/tcltk/license.html). |
| Georgia and Segoe UI | Installed Windows system fonts; no font files redistributed. See [Microsoft font redistribution guidance](https://learn.microsoft.com/en-us/typography/fonts/font-faq). |
| ChatGPT Image Generation and Sound | AI-assisted original visual and instrumental creation under Erin's direction; no external source artist or blanket public-domain designation claimed. |
| FFmpeg | Used as a technical audio conversion/checking tool, not bundled; [FFmpeg licensing](https://www.ffmpeg.org/legal.html), LGPL/GPL terms depending on build. |
| NumPy | Used for audio processing, not bundled with gameplay; NumPy project and contributors, [modified BSD license](https://numpy.org/about/). |
| Codex / ChatGPT | AI-assisted repository planning, code and documentation support. |

Pygame mixer is a proposed optional integration dependency, not bundled or implemented; document its actual version and license if added.

**Third-party audio:** each included recording was independently checked against its CC0 1.0 source page on December 23, 2026. Source files were public high-quality lossy MP3 previews, not original account-gated WAVs. Credit all authors, including CC0 material. Three original instrumental works were generated with Sound under Erin's creative direction; no CC0 dedication is claimed for those cues. See [audio license notes](docs/AUDIO_LICENSES.md). CC0 applies to the listed third-party recordings; it does not change the project's existing rights.

### Complete individual audio credits


The following credit table is intended to be copied in full into the game's GitHub **README.md**. It is backed by `audio_manifest.json`, which also records checked source dates, editing offsets, source/download hashes and current runtime paths. Generated cue credit identifies AI assistance, not a real-world performer or copyrighted work. Do not treat any original music as CC0 unless the owner explicitly decides to dedicate it.

| Runtime file | Original title | Creator / source | License |
| --- | --- | --- | --- |
| `assets/audio/ambience/corner_room.ogg` | Quiet Indoor Roomtone | IENBA ([Freesound source](https://freesound.org/people/IENBA/sounds/751315/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/ambience/garden_birds.ogg` | Ambience at 5am in the garden.wav | Greaseball ([Freesound source](https://freesound.org/people/Greaseball/sounds/666600/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/ambience/kitchen_sizzle.ogg` | Frying Bacon, Seamless Loop | HECKFRICKER ([Freesound source](https://freesound.org/people/HECKFRICKER/sounds/753538/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/ambience/market_room_muffled.ogg` | supermarket ambience | waweee ([Freesound source](https://freesound.org/people/waweee/sounds/370969/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/ambience/neighborhood_birds.ogg` | Forest birds - ambient seamless loop | Magnesus ([Freesound source](https://freesound.org/people/Magnesus/sounds/723913/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/ambience/pier_water.ogg` | Water-lap-against-rocks-lake.wav | salilnair ([Freesound source](https://freesound.org/people/salilnair/sounds/524688/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/ambience/studio_room.ogg` | room tone_M24 | pushkin ([Freesound source](https://freesound.org/people/pushkin/sounds/146435/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/hihat.wav` | Hi-Hat Closed Hit 02 | TheEndOfACycle ([Freesound source](https://freesound.org/people/TheEndOfACycle/sounds/674295/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/kick.wav` | Simple Electronic Kick | Unicornaphobist ([Freesound source](https://freesound.org/people/Unicornaphobist/sounds/342015/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/piano_c4.wav` | Upright Piano Remeau up close XY - C4 | Sadiquecat ([Freesound source](https://freesound.org/people/Sadiquecat/sounds/794435/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/piano_d4.wav` | Upright Piano Remeau up close XY - D4 | Sadiquecat ([Freesound source](https://freesound.org/people/Sadiquecat/sounds/794458/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/piano_e4.wav` | Upright Piano Remeau up close XY - E4 | Sadiquecat ([Freesound source](https://freesound.org/people/Sadiquecat/sounds/794459/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/piano_g4.wav` | Upright Piano Remeau up close XY - G4 | Sadiquecat ([Freesound source](https://freesound.org/people/Sadiquecat/sounds/794463/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/instruments/snare.wav` | Center of Attention Snare | tboneaudio ([Freesound source](https://freesound.org/people/tboneaudio/sounds/843038/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/music/garden_pier_theme.ogg` | Golden Hour by the Water | Erin Joel Moore (Rinnyssance), creative direction; ChatGPT Sound, AI-assisted generation (OpenAI Sound) | Project original; AI-assisted; no CC0 dedication claimed |
| `assets/audio/music/jade_theme.ogg` | Jade's Practice Room | Erin Joel Moore (Rinnyssance), creative direction; ChatGPT Sound, AI-assisted generation (OpenAI Sound) | Project original; AI-assisted; no CC0 dedication claimed |
| `assets/audio/music/neighborhood_theme.ogg` | Home on the Block | Erin Joel Moore (Rinnyssance), creative direction; ChatGPT Sound, AI-assisted generation (OpenAI Sound) | Project original; AI-assisted; no CC0 dedication claimed |
| `assets/audio/sfx/bag_rustle.wav` | Plastic Grocery Bag Foley | UnplugTheFridge ([Freesound source](https://freesound.org/people/UnplugTheFridge/sounds/531073/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/bees.wav` | bees buzzing. | mediagruppen ([Freesound source](https://freesound.org/people/mediagruppen/sounds/652633/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/boil.wav` | Water Boiling in a Pot | RyanKingArt ([Freesound source](https://freesound.org/people/RyanKingArt/sounds/843352/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/cart_roll.wav` | Shopping cart - wheels, slow speed.wav | SpliceSound ([Freesound source](https://freesound.org/people/SpliceSound/sounds/218329/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/chop.wav` | Knife, Chopping | HenKonen ([Freesound source](https://freesound.org/people/HenKonen/sounds/757214/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/coin.wav` | Dropping Single Coin On Floor 1.wav | keatonmarek ([Freesound source](https://freesound.org/people/keatonmarek/sounds/533771/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/correct.wav` | success2 | Kenneth_Cooney ([Freesound source](https://freesound.org/people/Kenneth_Cooney/sounds/779817/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/dialogue.wav` | High Text Blip | malakme ([Freesound source](https://freesound.org/people/malakme/sounds/468925/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/dig.wav` | Shovel_dirt.wav | dr19 ([Freesound source](https://freesound.org/people/dr19/sounds/353907/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/door.wav` | door open & close | kobemano ([Freesound source](https://freesound.org/people/kobemano/sounds/745550/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/fish_cast.wav` | Fishing Reel Cast W/ Splash | mwchristian95 ([Freesound source](https://freesound.org/people/mwchristian95/sounds/725425/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/fish_reel.wav` | reel.wav | j1987 ([Freesound source](https://freesound.org/people/j1987/sounds/95564/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/footsteps.wav` | Footsteps | artemditkovsky ([Freesound source](https://freesound.org/people/artemditkovsky/sounds/856942/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/hint.wav` | Celesta Chime Descending | Qvantor ([Freesound source](https://freesound.org/people/Qvantor/sounds/879801/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/kitchen_timer.wav` | Kitchen Timer | maphill ([Freesound source](https://freesound.org/people/maphill/sounds/204103/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/register.wav` | Cash Register (imitation with toaster and bells) | modusmogulus ([Freesound source](https://freesound.org/people/modusmogulus/sounds/794903/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/reward.wav` | victory chime | 1bob ([Freesound source](https://freesound.org/people/1bob/sounds/717771/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/scanner.wav` | Retail Scanner (1) | Beetlemuse ([Freesound source](https://freesound.org/people/Beetlemuse/sounds/529825/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/sewing.wav` | Sewing Machine Short 01 | Rudmer_Rotteveel ([Freesound source](https://freesound.org/people/Rudmer_Rotteveel/sounds/699196/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/shop_bell.wav` | Shop Door Chime | Qvantor ([Freesound source](https://freesound.org/people/Qvantor/sounds/879804/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/snip.wav` | Scissors Cutting | courtneyeck ([Freesound source](https://freesound.org/people/courtneyeck/sounds/672381/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/splash.wav` | water splash- small | morganveilleux ([Freesound source](https://freesound.org/people/morganveilleux/sounds/390005/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/stir.wav` | stirring-liquid-in-pot | BogumilaMerc ([Freesound source](https://freesound.org/people/BogumilaMerc/sounds/835831/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/tap.wav` | UI Button Click | el_boss ([Freesound source](https://freesound.org/people/el_boss/sounds/677861/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |
| `assets/audio/sfx/water_plants.wav` | Watering Plants | Ultra-Edward ([Freesound source](https://freesound.org/people/Ultra-Edward/sounds/839096/)) | CC0 1.0 ([deed](https://creativecommons.org/publicdomain/zero/1.0/)) |

### Original music listening/master files

- **Home on the Block:** `music-masters/neighborhood_theme.wav`, `music-masters/neighborhood_theme.mp3`. Same project-original credit as the runtime file above.
- **Jade's Practice Room:** `music-masters/jade_theme.wav`, `music-masters/jade_theme.mp3`. Same project-original credit as the runtime file above.
- **Golden Hour by the Water:** `music-masters/garden_pier_theme.wav`, `music-masters/garden_pier_theme.mp3`. Same project-original credit as the runtime file above.

### Modification record (runtime derivatives)

- **bag_rustle:** Start 9.85s; section 2.8s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **bees:** Start 2s; section 4s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **boil:** Start 1s; section 5s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **cart_roll:** Start 5s; section 4.3s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **chop:** Start 0.85s; section 2.6s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **coin:** Start 0s; section 0.9s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **corner_room:** Start 0.3s; requested section 19s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis.
- **correct:** Start 0s; section 0.55s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **dialogue:** Start 0.2s; section 0.125s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **dig:** Start 0.05s; section 1.8s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **door:** Start 5.85s; section 3s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **fish_cast:** Start 0s; section 3.7s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **fish_reel:** Start 11.85s; section 1.5s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **footsteps:** Start 2.35s; section 2.6s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **garden_birds:** Start 18s; requested section 32s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis.
- **garden_pier_theme:** Unmodified source WAV and MP3 listening copy included; runtime Vorbis version level limited and 0.14s loop overlap. Musical seam requires listening verification.
- **hihat:** Start 0s; section 1.3s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **hint:** Start 0s; section 1.95s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **jade_theme:** Unmodified source WAV and MP3 listening copy included; runtime Vorbis version level limited and 0.14s loop overlap. Musical seam requires listening verification.
- **kick:** Start 0s; section 0.52s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **kitchen_sizzle:** Start 0s; requested section 13s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis.
- **kitchen_timer:** Start 10.25s; section 2.3s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **market_room_muffled:** Start 3s; requested section 30s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis. 500Hz low-pass; leave disabled until human listening review for voices or music.
- **neighborhood_birds:** Start 0s; requested section 27s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis.
- **neighborhood_theme:** Unmodified source WAV and MP3 listening copy included; runtime Vorbis version level limited and 0.14s loop overlap. Musical seam requires listening verification.
- **piano_c4:** Start 0s; section 4s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **piano_d4:** Start 0s; section 4s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **piano_e4:** Start 0s; section 4s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **piano_g4:** Start 0s; section 4s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **pier_water:** Start 4s; requested section 30s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis.
- **register:** Start 0s; section 1.4s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **reward:** Start 0s; section 0.81s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **scanner:** Start 15.4s; section 0.7s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **sewing:** Start 0s; section 2.9s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **shop_bell:** Start 0s; section 1.6s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **snare:** Start 0s; section 1s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **snip:** Start 10.6s; section 2s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **splash:** Start 0s; section 2.5s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **stir:** Start 8.5s; section 3s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **studio_room:** Start 18s; requested section 30s; 0.35s overlap loop; level normalized with soft peak limiting; 44.1kHz stereo Vorbis.
- **tap:** Start 0s; section 0.07s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.
- **water_plants:** Start 4.9s; section 3.8s; short fades and conservative level normalization with soft peak limiting; mono PCM16 44.1kHz.


The original music WAV/MP3 master paths listed above refer to the original audio ZIP on the source archive branch. The runtime Ogg and WAV files are present directly on the development branch. All assets were technically validated and decoded; human listening, actual in-game mixer integration, visual playtesting, full grade-specific station activities and persistent progress are still pending. The optional grocery crowd recording remains disabled until reviewed for voices/music.


---

© 2026 Rinnyssance. All rights reserved. Third-party CC0 recordings remain governed by their individual licenses.

