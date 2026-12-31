# USB_CH9102F

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hirakuni45_rx_usb_ch9102_f_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hirakuni45_rx_usb_ch9102_f_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 30 eligible references (80.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5, J6, J7, J8 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_560_ohm`](https://oom.lt/electronic_resistor_0603_560_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | 5077CR-16-SMC2-BK-TR | Connector_USB:USB_C_Receptacle_HCTL_HC-TYPE-C-16P-01A | Component family was inferred, but package size was not. |
| J3 | Serial In/Out Full | Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J9 | Serial In/Out | Connector_IDC:IDC-Header_2x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | 3P-SW | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U1 | CH9102F | Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm | Component family was inferred, but package size was not. |
| U2 | NJU7223DL1-33 | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/hirakuni45/RX)


<!-- square:start -->
## Inside the board

[board_pattern_interface_usb_uart](../board_pattern_interface_usb_uart/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [CH9102F bridge](oomp_normalized/presentation/modules/B1.svg) | [functional_block_communication_usb_uart](../functional_block_communication_usb_uart/README.md) | U1, C2, C3, C5 |
| [USB-C input](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_usb_type_c](../functional_block_connector_usb_type_c/README.md) | J1, R2, R3, J2 |
| [Selectable supply](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_regulator](../functional_block_power_supply_regulator/README.md) | U2, SW1, F1, C1, C4, R1, D1 |
| [Full serial port](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_uart_header](../functional_block_connector_uart_header/README.md) | J3 |
| [Compact serial port](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_uart_header](../functional_block_connector_uart_header/README.md) | J9 |
| [GPIO and activity LEDs](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_gpio_header](../functional_block_connector_gpio_header/README.md) | J4, D2, D3, R4, R5 |
| [Status and reset access](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_header_data](../functional_block_connector_header_data/README.md) | J5, J6, J7, J8 |

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 00a4aa092d](https://github.com/hirakuni45/RX/tree/00a4aa092ddfa2dff36112f68f2e48a783c8cc9d) · [Source manifest](../../config/part_details/oomp_project_github_hirakuni45_rx_usb_ch9102_f_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 20 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [hirakuni45/RX](https://github.com/hirakuni45/RX). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_hirakuni45_rx_usb_ch9102_f_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_hirakuni45_rx_usb_ch9102_f_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_hirakuni45_rx_usb_ch9102_f_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The CH9102F USB serial interface offers two serial headers, separate status contacts and a selectable rail.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 105 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify output voltage, switch position and active-low signal names against the target device. No serial traffic was tested.
<!-- catalogue-blocks:end -->
