# Hardware/SparkFun_FreeSoC2_load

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

OOMP matched **8 of 19 eligible references (42.1%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6, JP10 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_787_ohm`](https://oom.lt/electronic_resistor_0603_787_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| HS1 | HEATSINKPRT-9576 | HEATSINK_PRT-9576 | No supported OOMP component family could be inferred. |
| J1 | CONN_023.5MM | SCREWTERMINAL-3.5MM-2 | Component family was inferred, but package size was not. |
| J2 | CONN_05X2SHD | 2X5-SHROUDED | Component family was inferred, but package size was not. |
| JP8 | 2X6 FEMALE | 2X6 | No supported OOMP component family could be inferred. |
| JP9 | 2X6 FEMALE | 2X6 | No supported OOMP component family could be inferred. |
| JP11 | 2X6 FEMALE | 2X6 | No supported OOMP component family could be inferred. |
| JP12 | 2X6 FEMALE | 2X6 | No supported OOMP component family could be inferred. |
| Q1 | 60V/32A/35mΩ | TO220V | Component family was inferred, but package size was not. |
| R1 | 1OHM-AXIAL-2.0-10W-5% | AXIAL-2.0 | Component family was inferred, but package size was not. |
| SUPPLY2 | 2PT_GND_TIE | 2PT_GND_TIE | No supported OOMP component family could be inferred. |
| VR1 | 10k | POT-PTH-ALPS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Digital_Load)


<!-- catalogue-blocks:start -->
## Functional blocks

HS1 has isolated heatsink lands. Verify attachment separately. SUPPLY2 names GND and GND-ISO separately. A3 position is GND-ISO.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 116 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B3) | Host row 7 | D8 to D13, SCL and SDA contacts. No local device on these signal lines. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Load signals | A1 drives Q1. A0 senses the divider and A2 the source. Pin 4 is GND-ISO. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | Host row 5 | D0 to D7 contacts. No local device on these signal lines. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Host row 6 | Host rails and RESET contacts. No local device on these signal lines. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B7) | Host row 10 | P12 contacts. No local device on these signal lines. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B8) | Host row 11 | P5 contacts. No local device on these signal lines. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B9) | Host row 12 | P3 shares P3.0 to P3.6 with J2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B10) | Host row 8 | P0 contacts. No local device on these signal lines. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | Host row 9 | P4 contacts. No local device on these signal lines. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Control port | P3.0 to P3.6 reach JP12. Pin 8 takes VR1 wiper instead of P3.7. |

HS1 · PRT-9576 heatsink with two 2.54 mm mounting holes and no electrical pin.
<!-- catalogue-blocks:end -->
