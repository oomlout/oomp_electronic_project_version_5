# rev.04/power-panic

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_prusa3d_mk3_power_panic_power_panic_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_prusa3d_mk3_power_panic_power_panic_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **16 of 27 eligible references (59.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_330_nano_farad`](https://oom.lt/electronic_capacitor_0805_330_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5, R6, R9, R10, R11, R12 | 8 | [`electronic_resistor_1206_11000_ohm`](https://oom.lt/electronic_resistor_1206_11000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R8 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_33000_ohm`](https://oom.lt/electronic_resistor_0805_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | D_ALT | Diodes_SMD:SOD-323 | Component family was inferred, but package size was not. |
| P1 | PE | ok1hra:faston-hole-m | No supported OOMP component family could be inferred. |
| P3 | N | ok1hra:faston-hole-m | No supported OOMP component family could be inferred. |
| P5 | L | ok1hra:faston-hole-m | No supported OOMP component family could be inferred. |
| P7 | 24V | ok1hra:Pin_1x02-XL | No supported OOMP component family could be inferred. |
| P8 | AC_FAULT | ok1hra:Pin_1x02-XL | No supported OOMP component family could be inferred. |
| P9 | measure | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P10 | AC | ok1hra:ac-power-plug-fuse | No supported OOMP component family could be inferred. |
| Q1 | MMBF170LT1G | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | MMBF170LT1G | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | LTV-354T_ | Opto-Devices:Optocoupler_SMD_LTV-817S | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/prusa3d/MK3_Power_Panic)
