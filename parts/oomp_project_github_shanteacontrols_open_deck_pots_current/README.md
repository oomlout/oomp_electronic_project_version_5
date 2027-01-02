# sch/bergamot/Pots/Pots

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_shanteacontrols_open_deck_pots_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_shanteacontrols_open_deck_pots_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 21 eligible references (9.5%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 73 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10u | 153CLV-0405 | Component family was inferred, but package size was not. |
| CONN1 | PINHD-1X10-FFC-1MM-Z | MOLEX-52271-1079 | Component family was inferred, but package size was not. |
| R1 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R2 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R4 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R6 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R7 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R8 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R9 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R10 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R11 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R12 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R13 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R14 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R15 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| R16 | 10k | PTV09A-4025F-B103 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MC14067BDWR2G-SO24W | SO24-W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/shanteacontrols/OpenDeck)
