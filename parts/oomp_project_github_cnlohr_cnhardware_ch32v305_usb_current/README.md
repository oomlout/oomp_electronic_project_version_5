# ch32v30x/ch32v305-usb/ch32v305-usb

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_ch32v305_usb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_ch32v305_usb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 32 eligible references (50.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5, J6, J7 | 3 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_390000_ohm`](https://oom.lt/electronic_resistor_0402_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | WS2812B-2020 | LED_SMD:LED_WS2812B-2020_PLCC4_2.0x2.0mm | Component family was inferred, but package size was not. |
| D2 | USBLC6-2P6-TVS | Package_TO_SOT_SMD:SOT-666 | Component family was inferred, but package size was not. |
| D3 | BPW34-SMD | OptoDevice:Osram_BPW34S-SMD | Component family was inferred, but package size was not. |
| J1 | USB_C_Receptacle_USB2.0 | cnhardware:USB_C_2.5 | Component family was inferred, but package size was not. |
| J3 | RND | Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW2 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW3 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW4 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW5 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW6 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW7 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| SW8 | KEY | Button_Switch_Keyboard:SW_Cherry_MX_1.00u_Plate | No supported OOMP component family could be inferred. |
| U1 | CH32V305FBP6 | Package_SO:SSOP-20_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | 3.3vReg | cnhardware:xdfn-reg | No supported OOMP component family could be inferred. |
| Y1 | 8MHz12pF | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnhardware)
