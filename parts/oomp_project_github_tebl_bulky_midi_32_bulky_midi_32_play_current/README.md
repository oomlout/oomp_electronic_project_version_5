# BulkyMIDI-32 Play/BulkyMIDI-32 Play

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_midi_32_bulky_midi_32_play_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_midi_32_bulky_midi_32_play_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 45 eligible references (26.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R6, R8, R9, R10, R18 | 8 | [`electronic_resistor_quarter_watt_through_hole_220_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_quarter_watt_through_hole_330_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R19 | 2 | [`electronic_resistor_quarter_watt_through_hole_2200_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Arduino Pro Micro | arduino_pro_micro:Arduino_Pro_Micro | No supported OOMP component family could be inferred. |
| A2 | SD | sd_card_adapter:MicroSD_Card_Adapter | No supported OOMP component family could be inferred. |
| C1 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C6 | 470uF | Capacitor_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C7 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | SYSTEM | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| D2 | ACTIVITY | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| D3 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D4 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| ENC1 | Rotary Encoder | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| IC1 | 0.91_I2C_OLED | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J1 | DC IN | Connectors:BARREL_JACK | No supported OOMP component family could be inferred. |
| J2 | MIDI OUT | BulkyMIDI-32:DIN5_MIDI | No supported OOMP component family could be inferred. |
| J3 | MIDI IN | BulkyMIDI-32:DIN5_MIDI | No supported OOMP component family could be inferred. |
| J4 | Conn_Power | BulkyMIDI-32:Conn_Power | Component family was inferred, but package size was not. |
| J5 | MIDI THRU | BulkyMIDI-32:DIN5_MIDI | No supported OOMP component family could be inferred. |
| J6 | Play_Panel | BulkyMIDI-32:Play_Panel | No supported OOMP component family could be inferred. |
| J10 | MIDI IN (ALT) | BulkyMIDI-32:DIN5_MIDI | No supported OOMP component family could be inferred. |
| J11 | MIDI OUT (ALT) | BulkyMIDI-32:DIN5_MIDI | No supported OOMP component family could be inferred. |
| JP1 | LED_EN | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| M1 | Mounting | mounting:M3 | Component family was inferred, but package size was not. |
| M2 | Mounting | mounting:M3 | Component family was inferred, but package size was not. |
| M3 | Mounting | mounting:M3 | Component family was inferred, but package size was not. |
| M4 | Mounting | mounting:M3 | Component family was inferred, but package size was not. |
| SW1 | PLAY | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW2 | STOP | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW3 | PREV | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SW4 | NEXT | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx39-2LFS | Component family was inferred, but package size was not. |
| SYM1 | DC_5V | BulkyMIDI-32:PWR_Specification | No supported OOMP component family could be inferred. |
| U1 | 74HCT14 | Package_DIP:DIP-14_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U2 | 6N138 | Package_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U3 | 6N138 | Package_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/BulkyMIDI-32)
