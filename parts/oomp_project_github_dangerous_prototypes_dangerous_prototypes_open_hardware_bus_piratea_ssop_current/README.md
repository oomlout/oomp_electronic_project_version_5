# Bus_Pirate/hardware/v3.8a/BusPirate-v3.8a-SSOP

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_dangerous_prototypes_open_hardware_bus_piratea_ssop_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_dangerous_prototypes_open_hardware_bus_piratea_ssop_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **9 of 39 eligible references (23.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1, LED1A0, LED2, LED2A0, LED3, LED3A0, LED4, LED4A0 | 8 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PCB1 | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C603 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C603 | Component family was inferred, but package size was not. |
| C3 | 0.1uF | C603 | Component family was inferred, but package size was not. |
| C4 | 0.1uF | C603 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | C603 | Component family was inferred, but package size was not. |
| C6 | 0.1uF | C603 | Component family was inferred, but package size was not. |
| C7 | 1uF | C603 | Component family was inferred, but package size was not. |
| C8 | 1uF | C603 | Component family was inferred, but package size was not. |
| C9 | 1uF | C603 | Component family was inferred, but package size was not. |
| C10 | 10uF | SMC_A | Component family was inferred, but package size was not. |
| C11 | 10uF | SMC_A | Component family was inferred, but package size was not. |
| IC1 | PIC24FJ64GA002 | SSOP28 | No supported OOMP component family could be inferred. |
| IC3 | 4066 | TSSOP14 | No supported OOMP component family could be inferred. |
| IC4 | IC_FT230X-SSOP-16 | SSOP-16-FTDI | No supported OOMP component family could be inferred. |
| ICSP0 | CON_HEADER_1X06-SMD-RIGHT-ANGLED | M1X6_MALE_RIGHT_ANGLED_SMD | Component family was inferred, but package size was not. |
| IO0 | CON_HEADER_1X10-_RIGHTANGLED_SMD | M1X10_MALE_RIGHT_ANGLED_SMD | Component family was inferred, but package size was not. |
| J1 | CON-USB-F-MINI-B | CONN_USB_MINI-B | Component family was inferred, but package size was not. |
| L1 | 700mA+ ferrite | WE-KI_0805_B | The component value could not be normalized into an OOMP ID. |
| R1 | 2K | R603 | Component family was inferred, but package size was not. |
| R2 | 1K1 | R603 | Component family was inferred, but package size was not. |
| R3 | 1K1 | R603 | Component family was inferred, but package size was not. |
| R4 | 1K1 | R603 | Component family was inferred, but package size was not. |
| R5 | 10K | R603 | Component family was inferred, but package size was not. |
| R6 | 1K1 | R603 | Component family was inferred, but package size was not. |
| RN1 | 10k | RN8P-4R-CRA06S | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 10k | RN8P-4R-CRA06S | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN3 | 10k | RN8P-4R-CRA06S | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| VR1 | MCP1801T-3302I/OT | SOT-23-5 | No supported OOMP component family could be inferred. |
| VR2 | MCP1801T-3302I/OT | SOT-23-5 | No supported OOMP component family could be inferred. |
| VR3 | MCP1801T-5002I/OT | SOT-23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/dangerous-prototypes-open-hardware)
