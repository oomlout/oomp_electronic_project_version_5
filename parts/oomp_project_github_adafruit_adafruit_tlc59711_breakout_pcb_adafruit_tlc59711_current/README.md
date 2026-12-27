# adafruit tlc59711 v1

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

OOMP matched **11 of 17 eligible references (64.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 220uF+ | E2,5-7 | Component family was inferred, but package size was not. |
| IC1 | TLC59711 | HTSSOP20DAP | No supported OOMP component family could be inferred. |
| JP2 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP3 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP5 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| JP8 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TLC59711-Breakout-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

JP4 feeds serial clock and data. JP1 takes the cascade outputs. R3 sets IREF. The +15V LED rail is separate from VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | RGB group 0 | Red, green and blue sinks for group 0 alternate with +15V contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | RGB group 1 | Red, green and blue sinks for group 1 alternate with +15V contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | RGB group 3 | Red, green and blue sinks for group 3 alternate with +15V contacts. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B6) | RGB group 2 | Red, green and blue sinks for group 2 alternate with +15V contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Serial input | SCKI and SDTI feed IC1 with both +15V and VCC present. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Serial output | SCKO and SDTO leave IC1 alongside both power rails. |
<!-- catalogue-blocks:end -->
