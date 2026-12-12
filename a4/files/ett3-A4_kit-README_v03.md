# ett3 · A4 · project kit v03

Sheet templates, palette, patterns, plant glyphs and type for the A4 experiment sheets. Credit: ett3 group.

## Files

| file | what it is |
|---|---|
| `ett3-A4_sheet_TEMPLATE_v03.ait` | Illustrator template: one 11 x 17 in landscape artboard (1224 x 792 pt) with layers, role swatches, pattern swatches, plant and furniture symbols, graphic styles and paragraph styles. |
| `ett3-A4_sheet_TEMPLATE_v03.indt` | InDesign template: same page, master with title band and footer, role swatches, paragraph styles, object styles, layers. |
| `ett3-A4_sheet_TEMPLATE_v03.idml` | The same InDesign document as IDML, for older InDesign versions. |
| `ett3-A4_swatches_v03.ase` | The 18 role swatches as an Adobe swatch exchange file (Illustrator, InDesign, Photoshop). |
| `ett3-A4_patterns_v03.svg` | 35 hatch and fill patterns as SVG `<pattern>` swatches (ids `a4-*`), 1 unit = 1 mm, 10 mm tiles. |
| `ett3-A4_style-kit-specimen_v03b.{pdf,png,svg}` | Current kit specimen (palette, type, hatches, plant glyphs). |
| `ett3-A4_style-kit-specimen_v03.{pdf,png,svg}` | Earlier specimen, kept for reference. |
| `ett3-A4_kit_checks_v03.txt` | Counts read back by script after reopening the templates. |
| `fonts/` | Public Sans OTF files and their licence (`OFL_PublicSans.txt`). |

## Using the templates

**Illustrator.** File > New from Template, pick the `.ait`. You get an untitled copy.

- Layers, top to bottom: `_GUIDES` (non-printing notes and guides, locked) · `_SHARED` (title band rule, kit tag, footer, locked) · `TYPE` · `ANNOT` (labels, callouts, legends) · `PLANTING` (plant glyphs) · `DIAGRAM` · `SECTION` · `MAPS` · `IMAGES` · `_GRID` (12 columns, hidden, non-printing) · `_BG` (paper and code block, locked).
- Title, subtitle and the sheet code (`[A4]` in the green block) sit on `TYPE` and can be edited directly. Footer text is on `_SHARED`: unlock it to set the sheet number and fill in `[group line]` (right aligned), then lock it again.
- Margins 0.5 in, 12 columns with 1/6 in gutters; turn on `_GRID` to see them.
- Plant symbols are true-height side profiles at 1:200 (1 m = 5 mm). Place them at 100 percent on a 1:200 drawing; at another scale, scale the instance by 200 / scale (1:100 = 200 percent). Each symbol registers on its base (bottom middle).
- Line work: apply the graphic styles `lw_hair_0.18mm`, `lw_fine_0.25mm`, `lw_line_0.35mm`, `lw_medium_0.50mm`, `lw_heavy_0.70mm`, `lw_cut_1.80mm` (ink stroke, no fill) and `fill_<role>` (role fill, no stroke) rather than setting strokes by hand.
- Placed images and maps: File > Place on `IMAGES` or `MAPS`, then embed (Links panel > Embed Image) so the file travels.

**InDesign.** Open the `.indt` (opens as an untitled copy) or the `.idml`. The title band and footer live on the master `A-Master`; title, subtitle and code are editable frames on page 1, layer `TYPE`. Object styles carry the same names as the Illustrator graphic styles.

Paragraph styles in both: Title 30/36 Bold · Panel 18/22 Bold · Label 12/15 · Note 10/13 · Small 9/11.5 · Draft 10/13 Italic in grey (#a1a49b). All Public Sans, ink colour unless noted.

## Palette

Palette after Field Operations, Freshkills Park. Source column: sampled (rounded, from public drawings), added, or derived from a sampled colour. In the templates each role is a global process swatch named by its role.

| role | hex | use | source |
|---|---|---|---|
| paper | #fbfaf4 | warm white ground | derived |
| ink | #2a2620 | line and text | derived |
| land | #f3efe4 | land fill on maps | derived |
| ground | #dccdb8 | soil, sand, ground slab | derived |
| ground_dk | #8c705a | soil line, contours, waste | sampled |
| water | #c9dadb | water fill | derived |
| water_ln | #4f7f88 | water line, flood line | derived |
| flood | #93b7bc | flood zone fill | derived |
| habitat | #455536 | dark habitat green: canopy, woodland | sampled |
| olive | #61704b | olive: shrub layer | sampled |
| olive_lt | #8e8e77 | light olive: young planting, existing | sampled |
| pale | #adbb8a | pale green: grassland fill | derived |
| meadow | #e7eabf | pale yellow green: meadow, cap seed mix | sampled |
| chartreuse | #94b535 | highlight, new growth, recruits | derived |
| program | #ffd21f | saturated yellow: program, proposed | added |
| red | #f04229 | circulation, sites | sampled |
| accent | #c8177a | magenta: accent, the experiment | added |
| grey | #a1a49b | draft, unverified, context | sampled |

Line weights: hair 0.18 mm · fine 0.25 mm · line 0.35 mm · medium 0.50 mm · heavy 0.70 mm · cut 1.80 mm.

## Plant glyphs (symbols in the .ait)

True height at 1:200, drawn through the kit style module. Glyphs marked generic profile stand in for the species with a similar form.

| symbol | species | height | glyph source |
|---|---|---|---|
| plant_GLTR_honeylocust_PK-11_GlediHL | honeylocust, Gleditsia triacanthos | 18 m | PK-F26 plant kit trace 11_GlediHL |
| plant_QUPA_pin-oak | pin oak, Quercus palustris | 20 m | KTB L-system plant (quercus), generic profile |
| plant_ACRU_red-maple | red maple, Acer rubrum | 21 m | Core III Atlas L-system plant (acer-rubrum) |
| plant_PRSE_black-cherry | black cherry, Prunus serotina | 20 m | Core III Atlas L-system plant (sassafras), generic profile |
| plant_PRMA_beach-plum | beach plum, Prunus maritima | 2 m | Core III Atlas L-system plant (prunus-mar) |
| plant_MOPE_bayberry | northern bayberry, Morella pensylvanica | 2.5 m | Core III Atlas L-system plant (morella) |
| plant_VACO_highbush-blueberry | highbush blueberry, Vaccinium corymbosum | 3 m | Core III Atlas L-system plant (clethra), generic profile |
| plant_PIRI_pitch-pine | pitch pine, Pinus rigida | 18 m | Core III Atlas L-system plant (pinus-rigida) |

Furniture symbols: `north_arrow`, `scalebar_1-200_20m`, `scalebar_1-500_50m`, `scalebar_1-20000_2000m` (all in metres), `legend_chip`.

Trees typeface by Katie Holten (About Trees, 2015), free download: https://www.katieholten.com/abouttrees. Not redistributed here; Trees.otf glyphs appear in the drawings as outlines. In the style module, black cherry, hackberry, Virginia pine and black locust draw with Trees glyphs; the template symbol for black cherry above is the earlier Atlas generic profile.

## Hatches and patterns

35 pattern swatches, also in `ett3-A4_patterns_v03.svg`. The `a4-cap-*` set is the landfill cap and soil layer grammar.

- soil: `a4-soil-topsoil`, `a4-soil-fill`, `a4-soil-capped`, `a4-soil-unverified`
- water: `a4-water-still`, `a4-water-moving`, `a4-water-flood`, `a4-water-levels`, `a4-water-wave-coarse`, `a4-water-wave-fine`, `a4-water-ripple`
- vegetation: `a4-veg-meadow`, `a4-veg-emergent`, `a4-veg-shrub`, `a4-veg-canopy`, `a4-veg-bare`
- infrastructure: `a4-infra-paving`, `a4-infra-road`, `a4-infra-rail`, `a4-infra-concrete`
- landfill cap and soil layers: `a4-cap-topsoil` (planting soil), `a4-cap-mulch` (leaf mulch), `a4-cap-fill` (clean fill), `a4-cap-sand` (sandy soil, barrier protection), `a4-cap-drainage` (drainage layer), `a4-cap-geomembrane` (plastic liner), `a4-cap-gasvent` (gas venting layer), `a4-cap-clay` (compacted clay barrier), `a4-cap-waste` (refuse), `a4-cap-rubble`, `a4-cap-water`, `a4-cap-marsh` (salt marsh), `a4-cap-wetland`, `a4-cap-meadow` (seeded grass), `a4-cap-unverified` (thickness not stated)

## Fonts and licence

Public Sans (Regular, Italic, Light, Medium, SemiBold, SemiBold Italic, Bold) in `fonts/`, under the SIL Open Font License 1.1 (`fonts/OFL_PublicSans.txt`). Copyright 2015 The Public Sans Project Authors (https://github.com/uswds/public-sans). Install the OTF files before opening the templates.

Optional swap: Aglet Mono for labels and numbers, if you hold a licence. It is a commercial font and is not included; change the Label, Note and Small styles to it in your own copy.

## Privacy

No personal names, user names, email addresses or local paths in any file. The Illustrator owner field (`%%For`) is blank, and every file, including the inside of the zip and the decoded PDF and AI streams, was scanned before release. Sheets carry a blank `[group line]` for the group to fill in.

ett3 group
