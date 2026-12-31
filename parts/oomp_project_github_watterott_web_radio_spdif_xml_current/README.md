# hardware/v3/spdif_xml

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_web_radio_spdif_xml_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_web_radio_spdif_xml_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 31 eligible references (12.9%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| GEN_FLAG0, NON_AUDIO0, TRANS_ERR0, UNLOCK0 | 4 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| I2S0 | MA04-1 | MA04-1 | No supported OOMP component family could be inferred. |
| PWR0 | MA04-1 | MA04-1 | No supported OOMP component family could be inferred. |
| PWR_C1 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| PWR_C2 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| RX0 | WIREPAD1,6/0,8 | 1,6_0,8 | Component family was inferred, but package size was not. |
| TX0 | TOBU3 | TOBU3 | No supported OOMP component family could be inferred. |
| WM0 | WM8804 | TSSOP20 | No supported OOMP component family could be inferred. |
| WM_C1 | 27pF | C0603 | No supported OOMP component family could be inferred. |
| WM_C2 | 27pF | C0603 | No supported OOMP component family could be inferred. |
| WM_C3 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| WM_C4 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| WM_C5 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| WM_C6 | 100nF | C0603 | No supported OOMP component family could be inferred. |
| WM_Q1 | 12MHz | HC49UP | No supported OOMP component family could be inferred. |
| WM_R1 | 10k | R0603 | No supported OOMP component family could be inferred. |
| WM_R2 | 10k | R0603 | No supported OOMP component family could be inferred. |
| WM_R3 | 10k | R0603 | No supported OOMP component family could be inferred. |
| WM_R4 | 10k | R0603 | No supported OOMP component family could be inferred. |
| WM_R5 | 10k | R0603 | No supported OOMP component family could be inferred. |
| WM_R6 | 10k | R0603 | No supported OOMP component family could be inferred. |
| WM_R7 | 75 | R0603 | No supported OOMP component family could be inferred. |
| WM_R8 | 210 | R0603 | No supported OOMP component family could be inferred. |
| WM_R9 | 110 | R0603 | No supported OOMP component family could be inferred. |
| WM_R10 | 470 | R0603 | No supported OOMP component family could be inferred. |
| WM_R11 | 470 | R0603 | No supported OOMP component family could be inferred. |
| WM_R12 | 470 | R0603 | No supported OOMP component family could be inferred. |
| WM_R13 | 470 | R0603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/WebRadio)
