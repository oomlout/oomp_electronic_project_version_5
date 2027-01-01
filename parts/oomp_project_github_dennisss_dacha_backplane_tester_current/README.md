# pkg/cluster/machines/jbod/boards/backplane-tester/latest/backplane-tester

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_backplane_tester_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_backplane_tester_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **20 of 35 eligible references (57.1%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R8, R9, R10, R11, R12, R13, R14, R23, R24 | 12 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R19, R20 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R21, R22 | 2 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | POWER | TerminalBlock_RND:TerminalBlock_RND_205-00012_1x02_P5.00mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | BOARD_IN | TerminalBlock_RND:TerminalBlock_RND_205-00047_1x04_P5.00mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | SAS_OUT | TerminalBlock_RND:TerminalBlock_RND_205-00047_1x04_P5.00mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | POWER_RES1 | Resistor_THT:R_Axial_Power_L48.0mm_W12.5mm_P55.88mm | Component family was inferred, but package size was not. |
| J5 | POWER_RES2 | Resistor_THT:R_Axial_Power_L48.0mm_W12.5mm_P55.88mm | Component family was inferred, but package size was not. |
| Q1 | N-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | P-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | P-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | N-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q5 | N-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q6 | N-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q8 | N-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q9 | N-CH | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | MCP23008-xSO | Package_SO:SOIC-18W_7.5x11.6mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | NRF52840_ITSY_BITSY | Components:NRF52840_ITSY_BITSY | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/dennisss/dacha)
