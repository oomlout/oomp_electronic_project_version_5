# Modules/Standard Line/4Ch Mixer/Electronics/Main/4CH Mixer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mzuelch_cats_eurosynth_4_ch_mixer_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mzuelch_cats_eurosynth_4_ch_mixer_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **12 of 25 eligible references (48.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7, R8, R9, R10, R11 | 8 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1N5819 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | 1N5819 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| IC1 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| J1 | In1 | Connector_Audio_PJSeries:PJ-301-M-12 | No supported OOMP component family could be inferred. |
| J2 | In2 | Connector_Audio_PJSeries:PJ-301-M-12 | No supported OOMP component family could be inferred. |
| J3 | In3 | Connector_Audio_PJSeries:PJ-301-M-12 | No supported OOMP component family could be inferred. |
| J4 | In4 | Connector_Audio_PJSeries:PJ-301-M-12 | No supported OOMP component family could be inferred. |
| J5 | Power | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J6 | Out | Connector_Audio_PJSeries:PJ-301-M-12 | No supported OOMP component family could be inferred. |
| P1 | B100K | Potentiometer_THT:Potentiometer_Alpha_RD901F-40-00D_Single_Vertical | No supported OOMP component family could be inferred. |
| P2 | B100K | Potentiometer_THT:Potentiometer_Alpha_RD901F-40-00D_Single_Vertical | No supported OOMP component family could be inferred. |
| P3 | B100K | Potentiometer_THT:Potentiometer_Alpha_RD901F-40-00D_Single_Vertical | No supported OOMP component family could be inferred. |
| P4 | B100K | Potentiometer_THT:Potentiometer_Alpha_RD901F-40-00D_Single_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mzuelch/CATs-Eurosynth)
