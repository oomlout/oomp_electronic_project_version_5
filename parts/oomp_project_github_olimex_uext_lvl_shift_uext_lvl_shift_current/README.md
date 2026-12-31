# HARDWARE/UEXT-LVL-SHIFT_Rev_A/UEXT-LVL-SHIFT_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_uext_lvl_shift_uext_lvl_shift_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_uext_lvl_shift_uext_lvl_shift_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 35 eligible references (54.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_47_micro_farad`](https://oom.lt/electronic_capacitor_0805_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5, C6, C7 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R6, R7, R11, R12 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R9, R10 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R8 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FET1 | BSS138(SOT23-3) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| FET2 | BSS138(SOT23-3) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| FET3 | BSS138(SOT23-3) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| FET4 | BSS138(SOT23-3) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| MH1 | Drill(3.3mm)/Restrict(7.00mm) | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| MH2 | Drill(3.3mm)/Restrict(7.00mm) | OLIMEX_Other-FP:Mounting_Hole_Drill-3.3mm_Clerance-7mm | Component family was inferred, but package size was not. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_PB-Free | Sign_PB-Free | OLIMEX_Signs-FP:Sign_PB-Free | No supported OOMP component family could be inferred. |
| Sign_RecycleBin | Sign_RecycleBin | OLIMEX_Signs-FP:Sign_RecycleBin_1 | No supported OOMP component family could be inferred. |
| Sign_RoHS | Sign_RoHS | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| U1 | SN74LVC2T45DCUR(VSSOP-8) | OLIMEX_IC-FP:VSSOP-8_Pitch-0.50mm_Pad-0.25mm_Dimensions-2.30x2.00x1.00mm | No supported OOMP component family could be inferred. |
| U2 | SN74LVC2T45DCUR(VSSOP-8) | OLIMEX_IC-FP:VSSOP-8_Pitch-0.50mm_Pad-0.25mm_Dimensions-2.30x2.00x1.00mm | No supported OOMP component family could be inferred. |
| U3 | SN74LVC2T45DCUR(VSSOP-8) | OLIMEX_IC-FP:VSSOP-8_Pitch-0.50mm_Pad-0.25mm_Dimensions-2.30x2.00x1.00mm | No supported OOMP component family could be inferred. |
| UEXT_1.65V_to_5V5 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| UEXT_3V3 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/UEXT-LVL-SHIFT)
