# hardware/v2/exp_xml

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_web_radio_exp_xml_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_web_radio_exp_xml_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 28 eligible references (3.6%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LCD_Q1 | 1 | [`electronic_transistor_sot_23_bipolar_npn`](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| EXP0 | FE17-2SMD | FE17-2_SMD | No supported OOMP component family could be inferred. |
| EXP_C1 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| EXP_C2 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| IR0 | TSOP17 | TSOP17 | No supported OOMP component family could be inferred. |
| IR_C1 | 2uF | C0603 | No supported OOMP component family could be inferred. |
| IR_C2 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| IR_R1 | 1k | R0603 | No supported OOMP component family could be inferred. |
| IR_R2 | 50 | R0603 | No supported OOMP component family could be inferred. |
| LCD0 | S65 | S65 | No supported OOMP component family could be inferred. |
| LCD_C1 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| LCD_C2 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| LCD_C3 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| LCD_C4 | 100nF | C0805 | No supported OOMP component family could be inferred. |
| LCD_C5 | 2uF | C0805 | No supported OOMP component family could be inferred. |
| LCD_D1 | Schottky | DO214AA | No supported OOMP component family could be inferred. |
| LCD_L1 | 2mH | WE-PD3-S | Component family was inferred, but package size was not. |
| LCD_R1 | 47k | R0603 | No supported OOMP component family could be inferred. |
| LCD_R2 | 47k | R0603 | No supported OOMP component family could be inferred. |
| LCD_R3 | 1k | R0603 | No supported OOMP component family could be inferred. |
| LCD_R4 | 47k | R0603 | No supported OOMP component family could be inferred. |
| SW0 | EC12E_SW | ALPS_EC12E_SW | No supported OOMP component family could be inferred. |
| SW_C1 | 3.3nF | C0603 | No supported OOMP component family could be inferred. |
| SW_C2 | 3.3nF | C0603 | No supported OOMP component family could be inferred. |
| SW_C3 | 10nF | C0603 | No supported OOMP component family could be inferred. |
| SW_R1 | 1k | R0603 | No supported OOMP component family could be inferred. |
| SW_R2 | 1k | R0603 | No supported OOMP component family could be inferred. |
| SW_R3 | 1k | R0603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/WebRadio)
