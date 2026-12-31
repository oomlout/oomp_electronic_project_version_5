# HARDWARE/STMP15x-SHIELD_Rev_A/STMP15x-SHIELD_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_stmp15_x_shield_stmp15x_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_stmp15_x_shield_stmp15x_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 20 eligible references (45.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_47_micro_farad`](https://oom.lt/electronic_capacitor_0805_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R5, R8, R9 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R7 | 3 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| EXT1 | P-B-V-40-LF | OLIMEX_Connectors-FP:GBH-254-SMT-40 | No supported OOMP component family could be inferred. |
| GPIO-1 | YA-V36P-2X20-LF | OLIMEX_Connectors-FP:GPCB127SMT-02X20(YA-V36P-2X20-LF) | No supported OOMP component family could be inferred. |
| GPIO-2 | YA-V36P-2X20-LF | OLIMEX_Connectors-FP:GPCB127SMT-02X20(YA-V36P-2X20-LF) | No supported OOMP component family could be inferred. |
| GPIO-3 | YA-V36P-2X20-LF | OLIMEX_Connectors-FP:GPCB127SMT-02X20(YA-V36P-2X20-LF) | No supported OOMP component family could be inferred. |
| L1 | FB0805/600R/2A | OLIMEX_RLC-FP:L_0805_5MIL_DWS | No supported OOMP component family could be inferred. |
| MICRO_SD1 | TFC-WXCP11-08-LF | OLIMEX_Connectors-FP:TFC-WXCP11-08-LF | No supported OOMP component family could be inferred. |
| NRST1 | NA(HN1x2) | OLIMEX_Jumpers-FP:HN1x2_Jumper | No supported OOMP component family could be inferred. |
| R2 | NA(2.2k/R0402) | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| RM1 | RA1206_(4x0603)_4B8_100k | OLIMEX_RLC-FP:RA1206_(4X0603)_4B8_xx | PCB pad count or mounting type conflicts with the inferred part. |
| UEXT1 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |
| UEXT2 | P-B-V-10-LF | OLIMEX_Connectors-FP:GBH-254-SMT-10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/STMP15X-SHIELD)
