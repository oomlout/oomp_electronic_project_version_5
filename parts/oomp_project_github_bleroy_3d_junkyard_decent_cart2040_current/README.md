# DecentCart/DecentCart2040/DecentCart2040

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bleroy_3d_junkyard_decent_cart2040_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bleroy_3d_junkyard_decent_cart2040_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **58 of 78 eligible references (74.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 74 other references. The PCB contains 86 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C6, C7, C8, C9, C10, C11, C12, C13, C15, C16, C17, C18, C20, C29, C30, C32, C38, C39, C42 | 22 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C14, C19, C21, C31, C40 | 7 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C23, C26, C27, C28 | 4 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C24, C25 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3 | 3 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R30, R31, R32 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R11, R33 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7, R8, R9, R10 | 7 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R26, R28 | 2 | [`electronic_resistor_0805_27_ohm`](https://oom.lt/electronic_resistor_0805_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U7 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | MBR120VLSFT1G | Diode_SMD:Nexperia_CFP3_SOD-123W | Component family was inferred, but package size was not. |
| J1 | Micro_SD_Card | DecenTKL:Micro SD | No supported OOMP component family could be inferred. |
| J2 | Conn_02x15_Row_Letter_First | DecenTKL:Atari Cartridge Edge Connector | Component family was inferred, but package size was not. |
| J3 | SM03B-SRSS-TB | Connector_JST:JST_SH_BM03B-SRSS-TB_1x03-1MP_P1.00mm_Vertical | Component family was inferred, but package size was not. |
| J4 | Conn_01x08_Pin | Connector_PinHeader_1.27mm:PinHeader_2x04_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Conn_01x04 | DecenTKL:OLED_modeule_0_91_128x32_I2C | Component family was inferred, but package size was not. |
| J8 | USB_B_Micro | DecenTKL:USB_Micro-B | No supported OOMP component family could be inferred. |
| J9 | SM03B-SRSS-TB | Connector_JST:JST_SH_BM03B-SRSS-TB_1x03-1MP_P1.00mm_Vertical | Component family was inferred, but package size was not. |
| Q2 | DMG2305UX | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| SW2 | SW_TACTILE | DecenTKL:Tactile_Switch_Basic_XKB_TS-1187A | No supported OOMP component family could be inferred. |
| SW3 | SW_TACTILE | DecenTKL:Tactile_Switch_Basic_XKB_TS-1187A | No supported OOMP component family could be inferred. |
| U1 | SN74LVC8T245 | Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm | No supported OOMP component family could be inferred. |
| U2 | SN74LVC8T245 | Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | ATtiny1616-M | Package_DFN_QFN:VQFN-20-1EP_3x3mm_P0.4mm_EP1.7x1.7mm | No supported OOMP component family could be inferred. |
| U4 | NCP1117-3.3 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U5 | SN74LVC8T245 | Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm | No supported OOMP component family could be inferred. |
| U6 | SN74LVC2T45DCUR | Package_SO:VSSOP-8_2.3x2mm_P0.5mm | No supported OOMP component family could be inferred. |
| U8 | SN74LVC2T45DCUR | Package_SO:VSSOP-8_2.3x2mm_P0.5mm | No supported OOMP component family could be inferred. |
| U9 | W25Q128JVS | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| X1 | 12MHz | Crystal:Crystal_SMD_Abracon_ABM8AIG-4Pin_3.2x2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/bleroy/3d-junkyard)
