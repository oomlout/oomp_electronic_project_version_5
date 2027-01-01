# HARDWARE/RT1010Py-DevKit-B/RT1010Py-DevKit_RevB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_rt1010_py_dev_kit_rt1010_py_dev_kit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_rt1010_py_dev_kit_rt1010_py_dev_kit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 45 eligible references (31.1%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_diode_switching_sod_123_onsemi_1n4148w`](https://oom.lt/electronic_diode_switching_sod_123_onsemi_1n4148w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R10 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9, R11, R12 | 4 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | NA(4.7uF/6.3V) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| CON1 | PN1X20(F-D-1X20-LF) | OLIMEX_Connectors-FP:HN1x20 | No supported OOMP component family could be inferred. |
| CON2 | PN1X20(F-D-1X20-LF) | OLIMEX_Connectors-FP:HN1x20 | No supported OOMP component family could be inferred. |
| CON3 | NA(WU06S) | OLIMEX_Connectors-FP:WU06S | No supported OOMP component family could be inferred. |
| CON4 | PN_F-D-1X12-LF | OLIMEX_Connectors-FP:PN1x12 | No supported OOMP component family could be inferred. |
| CON5 | PN_F-D-1x10-LF | OLIMEX_Connectors-FP:PN1x10 | No supported OOMP component family could be inferred. |
| CON6 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-5mm | No supported OOMP component family could be inferred. |
| CON7 | DG306-5.0-3P | OLIMEX_Connectors-FP:TB3-5mm | No supported OOMP component family could be inferred. |
| LED_STRIPE1 | NA | OLIMEX_Connectors-FP:HN1x3 | Component family was inferred, but package size was not. |
| MH1 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| MH2 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| MH3 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| MH4 | Mounting_Hole_NPTH | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| MIC1 | NA | OLIMEX_Connectors-FP:HN1x3 | No supported OOMP component family could be inferred. |
| POWER1 | T1107A(6x3,8x2,5MM) | OLIMEX_Buttons-FP:YTS-A016-X | No supported OOMP component family could be inferred. |
| R1 | NA(220R) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R2 | NA(220R) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R5 | NA(100K) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R6 | NA(100K) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| REL1 | RAS0515 | OLIMEX_Relays-FP:Relay_RAS-05-15 | PCB pad count or mounting type conflicts with the inferred part. |
| REL2 | RAS0515 | OLIMEX_Relays-FP:Relay_RAS-05-15 | PCB pad count or mounting type conflicts with the inferred part. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_PB-Free | Sign_PB-Free | OLIMEX_Signs-FP:Sign_PB-Free | No supported OOMP component family could be inferred. |
| Sign_RoHS_1 | Sign_RoHS_1 | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| SWITCH1 | DSHP04TS-S | OLIMEX_Buttons-FP:DSHP04TS-S-1.27mm_Half_4_Slide | No supported OOMP component family could be inferred. |
| T1 | LMUN2211LT1G(SOT-23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| T2 | LMUN2211LT1G(SOT-23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| UEXT1 | BH10S(B-D-02x5-LF) | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| UEXT2 | BH10S(B-D-02x5-LF) | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| USB1 | USB-C-16P-F | OLIMEX_Connectors-FP:USB2.0_TYPE-C(A40-00119-A52-12) | Component family was inferred, but package size was not. |
| USER1 | T1107A(6x3,8x2,5MM) | OLIMEX_Buttons-FP:YTS-A016-X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/RT1010Py-DevKit)
