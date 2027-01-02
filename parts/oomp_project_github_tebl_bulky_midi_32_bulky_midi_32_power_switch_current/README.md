# BulkyMIDI-32 Power Switch/BulkyMIDI-32 Power Switch

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_midi_32_bulky_midi_32_power_switch_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_midi_32_bulky_midi_32_power_switch_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 59 eligible references (28.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R16, R17, R18, R25, R26 | 7 | [`electronic_resistor_quarter_watt_through_hole_470_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11, R12, R19, R20 | 5 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14, R15, R22, R23 | 5 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Arduino_Pro_Micro | arduino_pro_micro:Arduino_Pro_Micro | No supported OOMP component family could be inferred. |
| C6 | 470uF | Capacitor_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| D1 | 1N5819 | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D2 | PWR | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | SYS | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D10 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D11 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D12 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D16 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D17 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| F1 | Fuse | BulkyMIDI-32:Fuseholder5x20_horiz_SemiClosed_Casing10x25mm | Component family was inferred, but package size was not. |
| J1 | DC IN | BulkyMIDI-32:BARREL_JACK | No supported OOMP component family could be inferred. |
| J2 | CH2 | BulkyMIDI-32:BARREL_JACK | No supported OOMP component family could be inferred. |
| J3 | CH1 | BulkyMIDI-32:BARREL_JACK | No supported OOMP component family could be inferred. |
| J4 | CH3 | BulkyMIDI-32:BARREL_JACK | No supported OOMP component family could be inferred. |
| J5 | CH4 | BulkyMIDI-32:BARREL_JACK | No supported OOMP component family could be inferred. |
| J6 | Power Panel | BulkyMIDI-32:Power_Panel | No supported OOMP component family could be inferred. |
| J7 | CH5 | BulkyMIDI-32:BARREL_JACK | No supported OOMP component family could be inferred. |
| JP1 | TIP | wire_pads:WireLink | No supported OOMP component family could be inferred. |
| JP2 | COM | wire_pads:WireLink | No supported OOMP component family could be inferred. |
| JP3 | BYPASS | wire_pads:WireLink | No supported OOMP component family could be inferred. |
| K1 | HK19F-DC | HK19F-DC:HK19F-DC | No supported OOMP component family could be inferred. |
| K2 | HK19F-DC | HK19F-DC:HK19F-DC | No supported OOMP component family could be inferred. |
| K3 | HK19F-DC | HK19F-DC:HK19F-DC | No supported OOMP component family could be inferred. |
| K4 | HK19F-DC | HK19F-DC:HK19F-DC | No supported OOMP component family could be inferred. |
| K5 | HK19F-DC | HK19F-DC:HK19F-DC | No supported OOMP component family could be inferred. |
| M1 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| M2 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| M3 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| M4 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| Q2 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| Q3 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| Q4 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| Q5 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| SW1 | CH1 | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW2 | CH2 | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW3 | CH3 | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW4 | CH4 | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW5 | CH5 | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW6 | SYS | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SYM1 | DC_5V | BulkyMIDI-32:PWR_Specification | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/BulkyMIDI-32)
