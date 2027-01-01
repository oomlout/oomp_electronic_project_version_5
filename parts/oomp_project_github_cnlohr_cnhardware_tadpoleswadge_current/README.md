# ch584/tadpoleswadge/tadpoleswadge

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_tadpoleswadge_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_tadpoleswadge_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **45 of 72 eligible references (62.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 99 other references. The PCB contains 86 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C6, C7, C8, C17, C21 | 8 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C11, C12, C13, C15, C18, C19, C20, C22, C23, C24 | 12 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C14, C16 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1, L2, L3 | 3 | [`electronic_inductor_0603_10_micro_henry`](https://oom.lt/electronic_inductor_0603_10_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R5, R17, R18 | 5 | [`electronic_resistor_0402_33_ohm`](https://oom.lt/electronic_resistor_0402_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R9, R10, R11, R12, R14, R15, R16 | 9 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R13 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y1 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | Battery | cnhardware:2460 | No supported OOMP component family could be inferred. |
| D1 | EC3210R | cnhardware:EC3210R-OPSCO-RGB-LED | Component family was inferred, but package size was not. |
| D2 | SP0503BAHT | Swadge_Parts:SOT-143 | Component family was inferred, but package size was not. |
| D3 | EC3210R | cnhardware:EC3210R-OPSCO-RGB-LED | Component family was inferred, but package size was not. |
| D5 | EC3210R | cnhardware:EC3210R-OPSCO-RGB-LED | Component family was inferred, but package size was not. |
| J1 | PJ-307C | Swadge_Parts:PJ-307C | No supported OOMP component family could be inferred. |
| J3 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| J4 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| J5 | MOUNT | cnhardware:SMTSO20xx | Component family was inferred, but package size was not. |
| J6 | SAO | Connector_PinSocket_2.54mm:PinSocket_2x03_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| L4 | 3.3uH | Inductor_SMD:L_0805_2012Metric | The exact normalized component is not present in the OOMP parts directory. |
| MK1 | 56db | Swadge_Parts:INGHAi_MIC_GMI4013S-2C58DB | No supported OOMP component family could be inferred. |
| P1 | USB_C_Plug_USB2.0 | Swadge_Parts:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| R6 | 430k | cnhardware:R_0402_1005Metric_COMPACT | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 430k | cnhardware:R_0402_1005Metric_COMPACT | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW2 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| SW3 | SILICONE | cnhardware:BTC007_Button_Silicone | No supported OOMP component family could be inferred. |
| U1 | LN6206P222MR-G | Swadge_Parts:SOT-23 | No supported OOMP component family could be inferred. |
| U2 | ~ | Package_DFN_QFN:VQFN-32-1EP_4x4mm_P0.4mm_EP2.8x2.8mm | No supported OOMP component family could be inferred. |
| U3 | AW32001 | cnhardware:WLCSP-9-P0.5mm | No supported OOMP component family could be inferred. |
| U4 | MT3406 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U5 | KXTJ3-1057 | Package_LGA:Kionix_LGA-12_2x2mm_P0.5mm_LayoutBorder2x4y | No supported OOMP component family could be inferred. |
| U6 | LN6206P222MR-G | Swadge_Parts:SOT-23 | No supported OOMP component family could be inferred. |
| U7 | RB017A1505A_Connector | Swadge_Parts:HCTL HC-FPC-03-10-15RLTAG-TUCKED | No supported OOMP component family could be inferred. |
| U8 | RB017A1505A_Connector | cnhardware:0.3K-HX-15PWB-LCD-CONNECTOR-TOP | No supported OOMP component family could be inferred. |
| Y2 | 32MHz | Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnhardware)
