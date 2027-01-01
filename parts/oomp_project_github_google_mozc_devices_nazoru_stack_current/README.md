# mozc-nazoru/board/nazoru-stack

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_google_mozc_devices_nazoru_stack_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_google_mozc_devices_nazoru_stack_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 19 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1u | 2012-C | Component family was inferred, but package size was not. |
| CON1 | SPI | ML6 | No supported OOMP component family could be inferred. |
| D1 | OS1608C1ABL | 1608-LED | Component family was inferred, but package size was not. |
| D2 | OS1608C1AHR | 1608-LED | Component family was inferred, but package size was not. |
| D3 | OSTG1608C1A | 1608-LED | Component family was inferred, but package size was not. |
| GND0 | CHECK_PIN | SLC-22-G | No supported OOMP component family could be inferred. |
| R1 | 330ohm | 1608 | Component family was inferred, but package size was not. |
| R2 | 1.5k | 1608 | Component family was inferred, but package size was not. |
| R3 | 1.5k | 1608 | Component family was inferred, but package size was not. |
| R4 | 10k | 1608 | Component family was inferred, but package size was not. |
| RESET_RN42 | FUSED-SJ | FUSED-SJ | Component family was inferred, but package size was not. |
| RPI_RXD0 | FUSED-SJ | FUSED-SJ | Component family was inferred, but package size was not. |
| RPI_TXD0 | FUSED-SJ | FUSED-SJ | Component family was inferred, but package size was not. |
| SCL0 | CHECK_PIN | SLC-22-G | No supported OOMP component family could be inferred. |
| SDA0 | CHECK_PIN | SLC-22-G | No supported OOMP component family could be inferred. |
| U1 | RN42 | RN42 | No supported OOMP component family could be inferred. |
| U$1 | RPI-ZERO | RPI-ZERO | No supported OOMP component family could be inferred. |
| UNK3V3 | CHECK_PIN | SLC-22-G | No supported OOMP component family could be inferred. |
| UNK5V0 | CHECK_PIN | SLC-22-G | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/google/mozc-devices)
