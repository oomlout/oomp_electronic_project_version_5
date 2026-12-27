# Hardware/Fabrickit-Bare-Brick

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

OOMP matched **1 of 7 eligible references (14.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | FKIT-RIBBON_CONNECTOR-2MM_L_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_L | No supported OOMP component family could be inferred. |
| J2 | FKIT-RIBBON_CONNECTOR-2MM_L_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_L | No supported OOMP component family could be inferred. |
| J3 | FKIT-RIBBON_CONNECTOR-2MM_R_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_R | No supported OOMP component family could be inferred. |
| J4 | FKIT-RIBBON_CONNECTOR-2MM_R_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_R | No supported OOMP component family could be inferred. |
| LED2 | LED-3MM-NO_SILK | LED3MM-NS | Component family was inferred, but package size was not. |
| R1 | RESISTOR0603 | 0603-RES | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Fabrickit_LED_Brick)


<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 18 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
