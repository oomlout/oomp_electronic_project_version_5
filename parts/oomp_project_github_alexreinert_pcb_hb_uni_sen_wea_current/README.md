# HB-UNI-SEN-WEA/HB-UNI-SEN-WEA

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexreinert_pcb_hb_uni_sen_wea_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexreinert_pcb_hb_uni_sen_wea_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **3 of 18 eligible references (16.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_quarter_watt_through_hole_100000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_1_5_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1nF | Capacitors_THT:C_Disc_D3.8mm_W2.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 10uF | Capacitors_THT:CP_Radial_D4.0mm_P1.50mm | Component family was inferred, but package size was not. |
| J1 | PWR | Connectors_Molex:Molex_SPOX-5267_22-03-5025_02x2.54mm_Straight | Component family was inferred, but package size was not. |
| J2 | I2C_1 | Connectors_Molex:Molex_SPOX-5267_22-03-5045_04x2.54mm_Straight | Component family was inferred, but package size was not. |
| J3 | I2C_2 | Connectors_Molex:Molex_SPOX-5267_22-03-5045_04x2.54mm_Straight | Component family was inferred, but package size was not. |
| J4 | I2C_3 | Connectors_Molex:Molex_SPOX-5267_22-03-5045_04x2.54mm_Straight | Component family was inferred, but package size was not. |
| J5 | ANEMOMETER | Connectors_Molex:Molex_SPOX-5267_22-03-5025_02x2.54mm_Straight | Component family was inferred, but package size was not. |
| J6 | RAIN_VOL | Connectors_Molex:Molex_SPOX-5267_22-03-5025_02x2.54mm_Straight | Component family was inferred, but package size was not. |
| J7 | WIND_DIR | Connectors_Molex:Molex_SPOX-5267_22-03-5025_02x2.54mm_Straight | Component family was inferred, but package size was not. |
| J8 | RAIN_SENS | Connectors_Molex:Molex_SPOX-5267_22-03-5045_04x2.54mm_Straight | Component family was inferred, but package size was not. |
| J9 | LIGHTNING | Connectors_Molex:Molex_SPOX-5267_22-03-5075_07x2.54mm_Straight | Component family was inferred, but package size was not. |
| Q1 | MPSA13 | TO_SOT_Packages_THT:TO-92_Inline_Narrow_Oval | Component family was inferred, but package size was not. |
| SW1 | CONFIG_BUTTON | Buttons_Switches_THT:SW_PUSH_6mm_h5mm | No supported OOMP component family could be inferred. |
| U1 | ArduinoProMini | Homebrew:ArduinoProMini | No supported OOMP component family could be inferred. |
| U2 | CC1101 | Homebrew:CC1101 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexreinert/PCB)
