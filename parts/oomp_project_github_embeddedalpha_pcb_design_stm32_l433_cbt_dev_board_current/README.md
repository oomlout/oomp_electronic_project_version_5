# STM32L433CBT_Developement_Board/STM32L433CBT_Dev_Board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_embeddedalpha_pcb_design_stm32_l433_cbt_dev_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_embeddedalpha_pcb_design_stm32_l433_cbt_dev_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 34 eligible references (14.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D10, D12 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SWD | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT | Conn_02x03_Counter_Clockwise | Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| C1 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C2 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C3 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C4 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C5 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C6 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C8 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C9 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C10 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C11 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C12 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C13 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C14 | C_Small | Capacitor_SMD:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| D7 | D_TVS | Diode_SMD:D_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| D9 | D_TVS | Diode_SMD:D_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J7 | USB_B_Micro | Connector_USB:USB_Micro-B_Molex_47346-0001 | No supported OOMP component family could be inferred. |
| LED | NeoPixel_THT | LED_SMD:LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm | Component family was inferred, but package size was not. |
| R1 | R_Small | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| R2 | R_Small | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| R3 | R_Small | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RESET | SW_DIP_x01 | Button_Switch_SMD:SW_SPST_B3U-1000P-B | Component family was inferred, but package size was not. |
| STM32L433CBT | STM32L433CBTx | Package_QFP:LQFP-48_7x7mm_P0.5mm | No supported OOMP component family could be inferred. |
| U2 | CP2102N-A01-GQFN24 | Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm | Component family was inferred, but package size was not. |
| U4 | LT1963AxST-3.3 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| USB_to_UART | USB_B_Micro | Connector_USB:USB_Micro-B_Molex_47346-0001 | No supported OOMP component family could be inferred. |
| W25Q128 | W25Q128JVS | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| Y1 | Crystal_GND23_Small | Crystal:Crystal_SMD_Abracon_ABM8G-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |
| Y2 | Crystal_GND23_Small | Crystal:Crystal_SMD_Abracon_ABM8G-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/embeddedalpha/PCB-Design)
