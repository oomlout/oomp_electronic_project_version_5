# Adafruit Proto Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **11 of 41 eligible references (26.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 61 footprints. The last render placed 4 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| GNDSTRIP1, GNDSTRIP2, VCCSTRIP1, VCCSTRIP2 | 4 | [`mechanical_mounting_hole_1_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$24, U$43 | 3 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C-US025-025X050 | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | C-US025-025X050 | C025-025X050 | Component family was inferred, but package size was not. |
| IC1 | SMD-14 | SO-14NMW | No supported OOMP component family could be inferred. |
| LED1 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| LED2 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| M1 | ARDUINO_R3_ICSP | ARDUINOR3_ICSP | No supported OOMP component family could be inferred. |
| R1 | R-US_0207/5V | 0207_5V | Component family was inferred, but package size was not. |
| R2 | R-US_0207/5V | 0207_5V | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | Reset | B3F-10XX | No supported OOMP component family could be inferred. |
| U$5 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$10 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$11 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$12 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$13 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$14 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$15 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$17 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$18 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$20 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$21 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$22 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$23 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$26 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$28 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$29 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$30 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$31 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$32 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$33 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **721 DRC violations** (459 errors and 262 warnings) and **0 unconnected items**. 30 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Shield-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

Twenty 3-STRIPs have no mapped pins or signal contacts. IC1 is an SMD-14 footprint with 14 individual hole taps. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 128 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B3) | Arduino prototyping rows | Analog and digital positions fan out to prototyping contacts alongside power and ground. |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | Host digital row. Check individual D pins against M1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host rails, reset and the reserved contact reach M1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Digital I/O | Host digital row. Check individual D pins against M1. |
<!-- catalogue-blocks:end -->
