# Generation coverage and next edits

At 08:16 GMT on 3 December 2026, the queue had saved **8,881 accepted OOMP matches across 446 workbooks**. The corresponding match rate was **62.9%**. On the 238 workbooks with a completed 3D assembly, **45.3% of eligible footprints had a placed model**. I would start with the extractor and matcher, then fix model placement and add a small batch of well-evidenced parts.

## What the counts measure

| Measure | Observed | Interpretation |
| --- | ---: | --- |
| Collection progress | 746 extracted, 446 matched, 238 assembled | 915 workbooks in the queue. One earlier pilot is included. |
| Image output | 98 Blender studio PNGs, 92 standard image sets | 97 studio renders and 91 standard sets completed since the evening runs began. The two output stages run independently. |
| Matcher | 8,881 accepted, 5,234 unmatched | 377 distinct accepted OOMP IDs. The denominator of 14,115 includes mechanical items and some schematic-only records. Another 18,075 records were classified as inapplicable. |
| 3D assembly | 3,112 placed out of 6,866 eligible | 2,975 had no approved identity, 519 needed placement review and 260 were reported as missing a model. Another 4,346 were excluded. |
| Placement after matching | 3,112 of 3,891, or 80.0% | This measures the model-placement step on the assembled workbooks. Catalogue acceptance still needs an accuracy check. |

These are counts of completed checkpoints on a running queue. The match and assembly percentages use different board populations. I froze the board and stage selection before reading the outputs and checked that the measured matching and assembly checkpoints stayed stable during the scan. A completed render records that Blender produced a PNG, irrespective of how much of the board was populated.

For a visual comparison, the Animated Eyes Bonnet placed 13 of 15 eligible footprints. The IS31FL3741 matrix placed 23 of 150. Its grid of empty LED pads corresponds to 117 unresolved references with the same footprint. [Bonnet render](../parts/oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/images/pcb_studio.png) · [Matrix render](../parts/oomp_project_github_adafruit_adafruit_is31_fl3741_pcb_adafruit_is31_fl3741_matrix_current/images/pcb_studio.png)

## 1. Fix extraction and protect match accuracy

- **Legacy KiCad footprints.** Ten workbooks reported zero components despite 266 legacy `(module ...)` records in their saved PCBs. PicoDVI alone had 55. Extend PCB extraction to read the older footprint form and its reference, value, pads and nets. Check modern files for unchanged counts and verify the recovered legacy footprints against the source board. [PCB parser](../kicad_agents/kicad_processing_agent.py)
- **Resistor arrays.** The matcher accepted 123 eight-pad `RESPACK_4X0603` or `RESPACK_4X0603_NO` records across 68 boards as individual resistors. Recognize arrays before single resistors. Preserve the actual package, pad count and network topology when selecting the OOMP ID. The catalogue already has a four-by-0603, 10 kΩ, eight-pin entry. Verify its geometry on the 66 standard 10 kΩ instances before widening the rule. An initial drop in accepted matches is appropriate if incompatible identities move back to review. [Matcher](../kicad_agents/oomp_matching_agent.py) · [Existing array entry](../component_catalog/parts/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin/working.yaml)
- **Artwork classification in both directions.** There were 1,345 unmatched, zero-pad `PLABEL` footprints across 56 boards. They account for 25.7% of all misses. In the other direction, 47 `U$` references on 37 boards were classified as artwork despite at least three named nets on numbered pads. Use footprint type, electrical pads and schematic evidence together. Keep unverified connected items in review. The pilot ADXL335 sensor is a regression case. Report artwork removals separately from recovered electrical matches. [ADXL335 pilot](adxl335-pilot/README.md)

## 2. Repair placements for parts already known

Of the 519 placement reviews, **500 reported that the numbered pad sets did not establish placement**. A larger distance tolerance would not solve a naming mismatch. Add reviewed, footprint-specific mappings, then run the existing alignment and residual checks. A BQ24074 board LED used `A/C` against OOMP `1/2`. A JST SH connector used four signal pads plus `MT1/MT2` against four signal pads plus `MP`. Verify polarity and mating direction on the board. One-pad headers need an independently verified orientation or an explicit review outcome. [Placement code](../kicad_agents/oomp_assembly.py)

Of the 260 missing-model outcomes, **258 reported no OOMP placement footprint** and two reported an unavailable model file. The already matched four-pad 5050 WS2812B accounted for **129 cases on three boards**. Its shared electronics folder contained neither a KiCad footprint nor a STEP file. Publish a verified footprint/model pair with a checked origin and pin 1 there and rerender those three boards. Preserve the existing requirement that Blender only receives approved OOMP parts.

## 3. Expand matching and the catalogue selectively

| Opportunity | Evidence in the completed matching cohort | Edit to try |
| --- | --- | --- |
| Right-angle Qwiic connector | 42 misses across 24 boards for two spellings on `JST04_1MM_RA`. A four-pin right-angle JST SH already exists. | Verify pad layout, pitch, mounting tabs and entry direction, then add the qualified aliases to the matching data. |
| MCP73831T-2ACI/OT | The complete value and SOT23-5 footprint occur on 27 boards. Ten of those schematics also give LCSC C424093. I found no MCP73831 part ID in either parts checkout. | Verify the ordering code against the source BOM and add the exact OOMP part, footprint and model. Keep the bare `MCP73831` value subject to variant review. |
| Common-anode RGB 2121 | 117 misses on one matrix. The sampled footprint has four pads labelled A, B, G and R. | Use the upstream BOM to establish the exact device and orientation. This is the largest visual win on one board. |
| Addressable LED variants | 74 `WS2812B3535` misses across 11 boards and 53 `WS28115050` misses across four. All 53 of the latter footprints have six numbered pads. | Review package, pinout and LED orientation by variant. The already accepted 5050 WS2812B footprints have four pads. |

The project snapshot indexes 2,966 IDs. The sibling electronics checkout contained 156 additional IDs with a working record. None was an exact match for the currently unmatched references' proposed IDs. A catalogue refresh is worth reviewing, but the measured misses point to specific rule, footprint and catalogue edits.

## Validation before the next collection pass

Keep the current counts as a baseline. First rerun extraction and matching on PicoDVI, an eight-pad resistor-pack board, the ADXL335 and a right-angle Qwiic board. Check the accepted IDs, mount types and pad counts by hand. Then rerun assembly and Blender on one four-pad NeoPixel board and the RGB matrix. Use a second board with each reusable alias or pad mapping as a holdout where possible.

Track corrected false matches, newly approved electrical references and newly placed models separately. Also record exclusions overturned by schematic evidence. Publish the new rates against the same boards and denominators before extending the rules to the collection. The [live quick-wins report](quick_wins.json) continues to update as the queue runs.
