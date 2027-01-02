# kicad/sk301-trigger-guzzi/sk301-trigger-guzzi

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk301_trigger_guzzi_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk301_trigger_guzzi_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **34 of 63 eligible references (54.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_0805_220_nano_farad`](https://oom.lt/electronic_capacitor_0805_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_6_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_6_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| N1 | 1 | [`mechanical_mounting_hole_3_mm_x_5_mm_slot_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_x_5_mm_slot_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R10, R14, R17, R18, R19, R20, R21 | 9 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R8, R12, R16 | 4 | [`electronic_resistor_0805_47000_ohm`](https://oom.lt/electronic_resistor_0805_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R11, R15 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R22, R23, R24, R25 | 4 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10u | Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B | Component family was inferred, but package size was not. |
| C2 | 10u | Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B | Component family was inferred, but package size was not. |
| D5 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D6 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D7 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D8 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | Supply | anyma_footprints:smd-3pin | Component family was inferred, but package size was not. |
| J2 | EXT-VOLTAGE | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| J3 | out | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J4 | in | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J5 | in | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J6 | out | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J7 | in | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J8 | out | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J9 | in | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J10 | out | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J12 | out-jack | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| J13 | out-jack | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| J14 | out-jack | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| J15 | out-jack | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| R4 | >1M | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R5 | >1M | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R9 | >1M | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R13 | >1M | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| RV1 | 500 | Potentiometer_SMD:Potentiometer_Bourns_3224X_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LM339 | synkie_footprints:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | 74HC244 | Package_SO:SO-20_12.8x7.5mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
