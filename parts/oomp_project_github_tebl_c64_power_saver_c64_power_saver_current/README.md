# C64 Power Saver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_c64_power_saver_c64_power_saver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_c64_power_saver_c64_power_saver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **5 of 16 eligible references (31.2%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R4, R5 | 4 | [`electronic_resistor_quarter_watt_through_hole_470_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_quarter_watt_through_hole_2200_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BZ1 | Buzzer | Buzzers_Beepers:Buzzer_12x9.5RM7.6 | No supported OOMP component family could be inferred. |
| D1 | 1N4732A | Diodes_THT:D_T-1_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D2 | 1N4148 | Diodes_THT:D_DO-35_SOD27_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D3 | OK | LEDs:LED_D5.0mm | Component family was inferred, but package size was not. |
| D4 | BAD | LEDs:LED_D5.0mm | Component family was inferred, but package size was not. |
| F1 | 1.5A | Fuse_Holders_and_Fuses:Fuseholder5x20_horiz_SemiClosed_Casing10x25mm | Component family was inferred, but package size was not. |
| J1 | OUTPUT | C64_PWR:OUTPUT_ZIP | No supported OOMP component family could be inferred. |
| J5 | DIN-7 | C64_PWR:C64_PWR | No supported OOMP component family could be inferred. |
| K1 | SANYOU_SRD_Form_C | Relays_THT:Relay_SPDT_SANYOU_SRD_Series_Form_C | No supported OOMP component family could be inferred. |
| Q1 | PN2222A | TO_SOT_Packages_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| Q2 | PN2222A | TO_SOT_Packages_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/C64-Power-Saver)
