# kicad/BM83_breadboard_adapter/BM83_breadboard_adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tomaskovacik_hw_bm83_breadboard_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tomaskovacik_hw_bm83_breadboard_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 60 eligible references (58.3%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 66 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C17, C18, C20, C21 | 8 | [`electronic_capacitor_1206_1_micro_farad`](https://oom.lt/electronic_capacitor_1206_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0805_470_pico_farad`](https://oom.lt/electronic_capacitor_0805_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9, C13, C14 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C11 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16, C19 | 2 | [`electronic_capacitor_0805_220_pico_farad`](https://oom.lt/electronic_capacitor_0805_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R5, R11, R12, R14, R15 | 8 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R13 | 2 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R10 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0805_20_ohm`](https://oom.lt/electronic_resistor_0805_20_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 1u/16V | Capacitors_Tantalum_SMD.pretty:TantalC_SizeA_EIA-3216_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C12 | 1u/16V | Capacitors_Tantalum_SMD.pretty:TantalC_SizeA_EIA-3216_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 220u/16V | Capacitors_ThroughHole.pretty:C_Radial_D6.3_L11.2_P2.5 | Component family was inferred, but package size was not. |
| C22 | 220u/16V | Capacitors_ThroughHole.pretty:C_Radial_D6.3_L11.2_P2.5 | Component family was inferred, but package size was not. |
| J1 | PJ-320B | jacks:3.5mm_stereo_jack_PJ320B | No supported OOMP component family could be inferred. |
| J2 | PJ-320B | jacks:3.5mm_stereo_jack_PJ320B | No supported OOMP component family could be inferred. |
| J3 | USB_B_Micro | Connect.pretty:USB_Micro-B | No supported OOMP component family could be inferred. |
| J4 | Conn_01x25_Female | Pin_Headers.pretty:Pin_Header_Straight_1x25 | Component family was inferred, but package size was not. |
| J5 | Conn_01x25_Female | Pin_Headers.pretty:Pin_Header_Straight_1x25 | Component family was inferred, but package size was not. |
| J6 | PJ-320B | jacks:3.5mm_stereo_jack_PJ320B | No supported OOMP component family could be inferred. |
| JP3 | test_mode | Pin_Headers.pretty:Pin_Header_Straight_1x02 | Component family was inferred, but package size was not. |
| L1 | 30 | Resistors_SMD.pretty:R_1206_HandSoldering | No supported OOMP component family could be inferred. |
| RV1 | CG0603MLC-05E | Resistors_SMD.pretty:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| RV2 | CG0603MLC-05E | Resistors_SMD.pretty:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| RV3 | CG0603MLC-05E | Resistors_SMD.pretty:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| SW1 | VOL- | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW2 | VOL+ | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW3 | REV | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW4 | FWD | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW6 | PLAY/PAUSE | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW7 | SELECT | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW8 | MFB | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW9 | RESET | Buttons_Switches_SMD.pretty:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| U1 | BM83 | bluetooth:BM83 | No supported OOMP component family could be inferred. |
| U2 | PJ-3027F | jacks:PJ-327A | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tomaskovacik/hw)
