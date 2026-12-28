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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [load](../../navigation/board_pattern/analog/load/README.md) / [example_0001](../board_pattern_analog_load/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Free So C2 load modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0272/README.md) |

[Current sink](#circuit-1) | [Potentiometer](#circuit-2) | [I²C header](#circuit-3) | [Data only header](#circuit-4) | [Power and data header](#circuit-5) | [Data only header](#circuit-6) | [GPIO header](#circuit-7) | [Terminal](#circuit-8) | [Rail isolation](#circuit-9)

<a name="circuit-1"></a>
### Current sink · Q1 · 60V/32A/35mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sink · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sink](../../navigation/functional_block/analog/current_sink/README.md) / [example_0001](../functional_block_analog_current_sink/example/example_0001/README.md) | Q1 60V/32A/35mΩ (unmatched) · R1 1OHM-AXIAL-2.0-10W-5% (unmatched) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R3 787](https://oom.lt/electronic_resistor_0603_787_ohm) · [R4 8.2k](https://oom.lt/electronic_resistor_0603_8200_ohm) |

<a name="circuit-2"></a>
### Potentiometer · VR1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Potentiometer · VR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0011](../functional_block_analog_potentiometer/example/example_0011/README.md) | VR1 10k (unmatched) |

<a name="circuit-3"></a>
### I²C header · JP7 · 10 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1717](../functional_block_connector_header/example/example_1717/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP7 1X10 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-4"></a>
### Data only header · 2 × 8 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1721](../functional_block_connector_header/example/example_1721/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 1X6 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B5 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1722](../functional_block_connector_header/example/example_1722/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP5 1X8 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B7 · Data only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1724](../functional_block_connector_header/example/example_1724/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP10 1x8 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-5"></a>
### Power and data header · JP6 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1723](../functional_block_connector_header/example/example_1723/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP6 1X8 FEMALE PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-6"></a>
### Data only header · 4 × 2 × 6 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1725](../functional_block_connector_header/example/example_1725/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP11 2X6 FEMALE (unmatched) |
| [B9 · Data only header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1726](../functional_block_connector_header/example/example_1726/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP12 2X6 FEMALE (unmatched) |
| [B10 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1718](../functional_block_connector_header/example/example_1718/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP8 2X6 FEMALE (unmatched) |
| [B11 · Data only header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1719](../functional_block_connector_header/example/example_1719/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP9 2X6 FEMALE (unmatched) |

<a name="circuit-7"></a>
### GPIO header · J2 · 2 × 5 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1720](../functional_block_connector_header/example/example_1720/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J2 CONN_05X2SHD (unmatched) |

<a name="circuit-8"></a>
### Terminal · J1 · CONN_023.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0183](../functional_block_connector_terminal/example/example_0183/README.md) | J1 CONN_023.5MM (unmatched) |

<a name="circuit-9"></a>
### Rail isolation · SUPPLY2 · 2PT_GND_TIE

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail isolation · SUPPLY2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=414fb5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [example_0008](../functional_block_power_supply_rail_isolation/example/example_0008/README.md) | SUPPLY2 2PT_GND_TIE (unmatched) |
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
