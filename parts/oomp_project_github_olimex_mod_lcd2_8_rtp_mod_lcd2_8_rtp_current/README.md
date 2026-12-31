# HARDWARE/SCHEMATICS/Hardware-revision-D/MOD-LCD2.8RTP_Rev_D

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_mod_lcd2_8_rtp_mod_lcd2_8_rtp_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_mod_lcd2_8_rtp_mod_lcd2_8_rtp_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 34 eligible references (41.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C6 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | NA(1uF/10V/10%/X5R/C0603) | OLIMEX_RLC-FP:C_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| Cable-IDC1 | CABLE-IDC10-15cm | OLIMEX_Dummies-FP:Cable-IDC | Component family was inferred, but package size was not. |
| FET1 | WPM2015-3/TR | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| LCD1 | FPV-WZB21-18-LF | OLIMEX_LCDs-FP:LCD-2.8in_BL-YT280S002(FPV-WZB21-18-LF) | No supported OOMP component family could be inferred. |
| LCD2.8-18Pin1 | LCD2.8-18P-RES-TOUCH | OLIMEX_Dummies-FP:LCD2.8-18Pin | No supported OOMP component family could be inferred. |
| MH1 | Drill(3.3mm)/Restrict(7.00mm) | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH2 | Drill(3.3mm)/Restrict(7.00mm) | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH3 | Drill(3.3mm)/Restrict(7.00mm) | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH4 | Drill(3.3mm)/Restrict(7.00mm) | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| R7 | NA(20k/R0603) | OLIMEX_RLC-FP:R_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_RoHS_1 | Sign_RoHS_1 | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| SJ1 | Closed(1-2) | OLIMEX_Jumpers-FP:SJ_2_SMALL_12_TIED | No supported OOMP component family could be inferred. |
| SJ2 | Closed(1-2) | OLIMEX_Jumpers-FP:SJ_2_SMALL_12_TIED | No supported OOMP component family could be inferred. |
| SJ4 | Closed(1-2) | OLIMEX_Jumpers-FP:SJ_2_SMALL_12_TIED | No supported OOMP component family could be inferred. |
| SJ5 | Closed(1-2) | OLIMEX_Jumpers-FP:SJ_2_SMALL_12_TIED | No supported OOMP component family could be inferred. |
| U1 | NA(AR1021T-I/SS(SSOP-20)) | OLIMEX_IC-FP:SSOP-20W | No supported OOMP component family could be inferred. |
| U2 | NS2009(MSOP-10) | OLIMEX_IC-FP:MSOP-10_Pitch-0.5mm_3.00x3.00x1.00mm | No supported OOMP component family could be inferred. |
| UEXT1 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/MOD-LCD2.8RTP)
