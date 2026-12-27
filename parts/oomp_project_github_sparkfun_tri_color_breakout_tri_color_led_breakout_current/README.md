# Hardware/Tri-color LED Breakout

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **5 of 17 eligible references (29.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED1 | Red | LED10MM | Component family was inferred, but package size was not. |
| LED2 | Green | LED10MM | Component family was inferred, but package size was not. |
| LED3 | Blue | LED10MM | Component family was inferred, but package size was not. |
| Q1 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| Q2 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| Q3 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| R1 | 36 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | 22 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | 22 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R6 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Tri-Color_Breakout)


<!-- catalogue-blocks:start -->
## Functional blocks

Three individual 10 mm LED footprints. Red uses 36 ohms. Green and blue each use 22 ohms.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B4) | RGB control | RED, GRN and BLU control three transistor bases through R4 to R6. Pins 4 and 5 supply GND and 5V. |
<!-- catalogue-blocks:end -->
