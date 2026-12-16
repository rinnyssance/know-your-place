# Know Your Place — Three-location artwork brief

The playable Corner Store, Grocery Run, and Kitchen work without custom artwork. These four images replace the temporary scene drawings. The two new interiors are `grocery.png` and `kitchen.png`; update the neighborhood image to show their buildings too. No walk cycles, tilesets, or animation are needed for this build.

## Create these first

| Export name | Image | Composition |
| --- | --- | --- |
| `neighborhood.png` | Compact three-building neighborhood | Corner Store with striped awning, a grocery market with produce crates, and a warm home containing The Kitchen. Give each an identifiable entrance and connect them with paths and a small green. Keep the layout compact rather than drawing the entire future world. The temporary map places the store left, market right, and home toward the upper center; this composition is a prototype guide, not final world geometry. |
| `corner_store.png` | Matching Corner Store interior | Shelves of everyday goods, a counter, a register, and a welcoming atmosphere. Include a simple original shopkeeper if desired. An oat biscuit and an apple can sit on the counter. Leave a clear route visually connecting the doorway and counter. |
| `grocery.png` | Grocery market interior | Produce crates, labeled-looking shelves, and two differently sized bags of oats on a comparison counter. Match the exterior's green accents. Keep prices, package weights, percentages, and coupon terms out of the illustration; those are live game text. |
| `kitchen.png` | Warm home kitchen interior | Wooden worktop, cabinets, stove, window, recipe card, lemon, measuring cup, tablespoon, and teaspoon. Keep the cup and spoons distinct and recognizable. Avoid essential measurements or fractions baked into the background; the interactive aid supplies readable units and cancellation marks. |

**Delivery format for each:** 480 × 320 pixels, landscape 3:2 PNG, opaque background, sRGB. Deliver the editable layered original too. This is the prototype scene size, not a commitment to final world dimensions or sprite proportions. If drawing at higher resolution, keep the same aspect ratio and also export the exact 480 × 320 PNG for integration.

**Style:** the GDD's *Neighborhood Nostalgia*: cozy, richly inhabited, contemporary, welcoming across ages, with the proposed top-down three-quarter perspective and consistent light from the upper left. Illustrations are welcome at this stage; no sprite atlas is required. If using pixel art, work with intentional pixel clusters and export without smoothing. Use the same perspective, location identities, material colors, and lighting across the scenes. Temporary geometric graphics in the prototype are layout aids, not the final style target.

**Palette anchors:** forest `#24563B`, leaf `#478C45`, meadow `#78B64B`, footpath `#BD9866`, terracotta `#B74732`, roof shadow `#78302B`, golden oak `#AD7848`, cream brick `#E4D6B5`, deep teal `#194454`. The existing interface uses parchment `#FFF1D5` and ink `#292D30`.

## Keep the interface out of the image

- Do not paint answer fields, buttons, hints, mathematical explanations, price labels, or completion messages into the scenes. The game supplies readable live text.
- The challenge appears in a centered parchment overlay; the surroundings remain visible at the edges. Avoid putting essential visual storytelling only in the center.
- Native navigation buttons sit below the image. The image itself does not need embedded arrows or click targets.
- An illustrated sign is fine as decoration; the location title also appears in live text. Avoid logos or assets from existing games.

## Keep editable layers for later

For this static prototype, one composite PNG per scene is sufficient. Preserve separate layers in your source file for ground/floor, paths, architecture, props, shopkeeper, and foreground foliage/roof overhangs where practical. That will help future movement and occlusion work. Collision geometry, entrances, and activity state must remain separate from the exported pixels; the prototype currently uses location buttons.

No separate shopkeeper sprite, food icons, player sprite, title logo, coin textures, measuring-tool icons, or UI textures are required now. The optional aids use labeled shapes. Those separate assets can be considered with approval of the relevant later milestone.

## Integration

1. Create `assets/scenes/` beside `game.py`.
2. Put whichever scene exports are ready there with the exact names above.
3. Restart the game. It automatically uses whichever valid scene images are present.

Images are centered and enlarged at integer nearest-neighbor scales, with letterboxing where needed. A missing, unreadable, or incorrectly sized image falls back to the temporary drawing; `python game.py` prints a diagnostic. One scene can be delivered before the other.

Include a short asset manifest with creator, ownership/permission, creation date/version, dimensions, and any required attribution. Original Rinnyssance artwork is the intended direction. Keep editable originals outside the runtime export directory.
