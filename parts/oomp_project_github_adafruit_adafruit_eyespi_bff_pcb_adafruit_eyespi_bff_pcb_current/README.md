# Adafruit EYESPI BFF PCB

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

OOMP matched **10 of 11 eligible references (90.9%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 49 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4, JP5, JP6, JP7, JP8, JP9, JP10 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| X1 | EYE_SPI_DISPLAY_SLIM | EYE_SPI_DISPLAY_SLIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-EYESPI-BFF-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP3 are castellated rows. SPI and I²C reach X1. SJ1 to SJ6 map RX, TX and A3 to A0 to control nets.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 68 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | RESET access | RESET reaches X1. Only peer is X1 reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | INT access | INT reaches X1. Optional link via SJ6 to A0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | TS_CS access | TS_CS reaches X1. Optional link via SJ5 to A1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | MEM_CS access | MEM_CS reaches X1. Optional link via SJ4 to A2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | SD_CS access | SD_CS reaches X1. Optional link via SJ3 to A3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | TFT_CS access | TFT_CS reaches X1. Optional link via SJ2 to TX. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | TFT_DC access | TFT_DC reaches X1. Optional link via SJ1 to RX. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B17) | LITE access | LITE reaches X1. Only peer is X1 BACKLITE. |
<!-- catalogue-blocks:end -->
