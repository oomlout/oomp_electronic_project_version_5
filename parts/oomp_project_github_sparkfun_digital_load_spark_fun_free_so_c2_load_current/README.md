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


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_digital_load_spark_fun_free_so_c2_load_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [load](../../navigation/board_pattern/analog/load/README.md) / [sparkfun](../../navigation/board_pattern/analog/load/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Free So C2 load modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load and sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sink](../../navigation/functional_block/analog/current_sink/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sink/sparkfun/README.md) / [spar_414fb5](../../navigation/functional_block/analog/current_sink/sparkfun/spar_414fb5/README.md) | Q1 60V/32A/35mΩ (unmatched) · R1 1OHM-AXIAL-2.0-10W-5% (unmatched) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R3 787](https://oom.lt/electronic_resistor_0603_787_ohm) · [R4 8.2k](https://oom.lt/electronic_resistor_0603_8200_ohm) |
| [B2 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/analog/potentiometer/sparkfun/README.md) / [spar_414fb5](../../navigation/functional_block/analog/potentiometer/sparkfun/spar_414fb5/README.md) | VR1 10k (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Host row 7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5/README.md) | [JP7 1X10 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B4 · Load signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b4](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b4/README.md) | [JP4 1X6 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B5 · Host row 5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b5](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b5/README.md) | [JP5 1X8 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B6 · Host row 6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b6](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b6/README.md) | [JP6 1X8 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B7 · Host row 10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b7](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b7/README.md) | [JP10 1x8 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B8 · Host row 11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b8/README.md) | JP11 2X6 FEMALE (unmatched) |
| [B9 · Host row 12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b9](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b9/README.md) | JP12 2X6 FEMALE (unmatched) |
| [B10 · Host row 8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b10](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b10/README.md) | JP8 2X6 FEMALE (unmatched) |
| [B11 · Host row 9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b11](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b11/README.md) | JP9 2X6 FEMALE (unmatched) |
| [B12 · Control port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_414fb5_b12](../../navigation/functional_block/connector/header/sparkfun/spar_414fb5_b12/README.md) | J2 CONN_05X2SHD (unmatched) |
| [B13 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_414fb5](../../navigation/functional_block/connector/terminal/sparkfun/spar_414fb5/README.md) | J1 CONN_023.5MM (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/README.md) / [spar_414fb5](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/spar_414fb5/README.md) | SUPPLY2 2PT_GND_TIE (unmatched) |
<!-- square:end -->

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
