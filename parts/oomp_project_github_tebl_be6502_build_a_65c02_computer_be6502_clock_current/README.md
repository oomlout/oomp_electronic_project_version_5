# BE6502 Clock/BE6502 Clock

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_be6502_build_a_65c02_computer_be6502_clock_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_be6502_build_a_65c02_computer_be6502_clock_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 29 eligible references (24.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R5, R6 | 5 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_quarter_watt_through_hole_1000000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_quarter_watt_through_hole_220_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 10nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 100nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C4 | 100nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C5 | 10nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C6 | 1uF | Capacitors_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C7 | 100nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C8 | 100nF | Capacitors_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | BLUE | LEDs:LED_D5.0mm | Component family was inferred, but package size was not. |
| J1 | CLOCK_SEL | Pin_Headers:Pin_Header_Angled_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| M1 | Mounting | mounting:1pin | No supported OOMP component family could be inferred. |
| M2 | Mounting | mounting:1pin | No supported OOMP component family could be inferred. |
| M3 | Mounting | mounting:1pin | No supported OOMP component family could be inferred. |
| M4 | Mounting | mounting:1pin | No supported OOMP component family could be inferred. |
| RV1 | 1M | Potentiometers:Potentiometer_Trimmer_Bourns_3296W | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | MANUAL | Buttons_Switches_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW2 | CLK_SEL | DPDT_Switch:dpdt_switch | No supported OOMP component family could be inferred. |
| U1 | LM555 | Housings_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U2 | LM555 | Housings_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U3 | LM555 | Housings_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U4 | 74LS00 | Housings_DIP:DIP-14_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U5 | 74LS08 | Housings_DIP:DIP-14_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/BE6502-Build-a-65c02-computer)
