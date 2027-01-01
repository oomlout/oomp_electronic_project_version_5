# DP_tape_cutting_robot/Hardware/dp_tape_cutting_robot-logic

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_dangerous_prototypes_open_hardware_dp_tape_cutting_robot_logic_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_dangerous_prototypes_open_hardware_dp_tape_cutting_robot_logic_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 46 eligible references (50.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C6, C7, C8, C9 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, LED3, LED4, LED5 | 5 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PCB2 | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R12, R14, R17 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R13, R15, R16 | 4 | [`electronic_resistor_0603_1100_ohm`](https://oom.lt/electronic_resistor_0603_1100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF 16V | SMC_A | Component family was inferred, but package size was not. |
| C5 | 10uF 16V | SMC_A | Component family was inferred, but package size was not. |
| IC1 | IC_ULN2803AN | DIL18 | No supported OOMP component family could be inferred. |
| IC2 | IC_UC_PIC24FJ64GA002 | SSOP-28 | No supported OOMP component family could be inferred. |
| IC3 | IC_FT232RL | SSOP-28 | No supported OOMP component family could be inferred. |
| IC4 | 74LV00 | SO14 | No supported OOMP component family could be inferred. |
| J1 | CON_ATX_PWR-90DEG | CON_ATX_PWR_90DEG | No supported OOMP component family could be inferred. |
| J2 | CON_HEADER_PRG_PIC_ICSP0.1INCH_A | HEADER_PRG_1X05 | Component family was inferred, but package size was not. |
| J3 | CON_HEADER_2X05-PTH | M2X5 | Component family was inferred, but package size was not. |
| J4 | CON_TERMINAL_BLOCK_02-5MM | TERMINAL_BLOCK_2P_5 | No supported OOMP component family could be inferred. |
| J5 | CON_HEADER_2X08 | M2X8 | Component family was inferred, but package size was not. |
| J6 | CON_TERMINAL_BLOCK_02-5MM | TERMINAL_BLOCK_2P_5 | No supported OOMP component family could be inferred. |
| J7 | CON_HEADER_2X03-PTH | M2X3 | Component family was inferred, but package size was not. |
| J8 | CON_HEADER_2X03-PTH | M2X3 | Component family was inferred, but package size was not. |
| K1 | G2R2 | G2R2 | No supported OOMP component family could be inferred. |
| K2 | G2R2 | G2R2 | No supported OOMP component family could be inferred. |
| L1 | 700mA | FB805 | The component value could not be normalized into an OOMP ID. |
| Q1 | BC818 | SOT-23 | Component family was inferred, but package size was not. |
| R1 | RESISTOR-0603 | R603 | The component value could not be normalized into an OOMP ID. |
| R18 | RESISTOR-0603 | R603 | The component value could not be normalized into an OOMP ID. |
| R19 | RESISTOR-0603 | R603 | The component value could not be normalized into an OOMP ID. |
| RN1 | 10K-8 | CAT16-F8_CAT16-J8 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| X2 | MINI-USB_4P-85-32004-10X | 85-32004-10X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/dangerous-prototypes-open-hardware)
