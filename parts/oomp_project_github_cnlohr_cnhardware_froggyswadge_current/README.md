# ch584/froggyswadge/froggyswadge

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_froggyswadge_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_froggyswadge_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **58 of 92 eligible references (63.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 107 other references. The PCB contains 96 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C12, C15, C16, C23, C24, C26, C27, C28, C30, C31, C32, C33, C34, C35 | 17 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C7 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C6, C8, C10, C11, C13, C14, C17, C18, C19, C20, C21, C25, C29 | 14 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C22 | 2 | [`electronic_capacitor_0402_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1, L2, L3, L4, L5 | 5 | [`electronic_inductor_0603_10_micro_henry`](https://oom.lt/electronic_inductor_0603_10_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7, R8, R9, R10, R11, R12, R27, R28 | 9 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R6, R13, R14 | 5 | [`electronic_resistor_0402_33_ohm`](https://oom.lt/electronic_resistor_0402_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15 | 1 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16 | 1 | [`electronic_resistor_0402_560000_ohm`](https://oom.lt/electronic_resistor_0402_560000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y2 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | Battery | Swadge_Parts:2460 | No supported OOMP component family could be inferred. |
| D1 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D2 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D3 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D4 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D5 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D6 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D7 | SK6812-SIDE-A | cnhardware:LC8812-3210_XL-3210RGBC | Component family was inferred, but package size was not. |
| D11 | SP0503BAHT | Swadge_Parts:SOT-143 | Component family was inferred, but package size was not. |
| J2 | PJ-307C | Swadge_Parts:PJ-307C | No supported OOMP component family could be inferred. |
| J3 | RB130-2864KSWXG22 | cnhardware:FPC-16-P0.50mm-HC-FPC-05-09-16RLTAG-TOP-AND-BOTTOM | Component family was inferred, but package size was not. |
| J4 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| J5 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| J6 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| J7 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| MK1 | 56db | Swadge_Parts:INGHAi_MIC_GMI4013S-2C58DB | No supported OOMP component family could be inferred. |
| P1 | USB_C_Plug_USB2.0 | Swadge_Parts:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| Q1 | PMOS | Swadge_Parts:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | PMOS | Swadge_Parts:SOT-23 | Component family was inferred, but package size was not. |
| R4 | 1MΩ | cnhardware:R_0402_1005Metric_COMPACT | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 1MΩ | cnhardware:R_0402_1005Metric_COMPACT | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW2 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW3 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW4 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW5 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW6 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW7 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| U1 | ~ | cnhardware:QFN-48-WCH-VARIANT-CH584-CH585-1EP_5x5mm_P0.35mm_EP3.7x3.7mm | No supported OOMP component family could be inferred. |
| U2 | SM5701_2.2V | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U3 | XC6206PxxxMR | Package_TO_SOT_SMD:SOT-23-3 | No supported OOMP component family could be inferred. |
| U4 | XT1861B332MR-G | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U6 | LSM6DSL | Swadge_Parts:LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y | No supported OOMP component family could be inferred. |
| Y1 | 32MHz | Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnhardware)
