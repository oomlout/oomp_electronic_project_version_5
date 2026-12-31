# FW2-15-Alarm

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 24 eligible references (37.5%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C2 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C3 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C4 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C5 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| D1 | 1N4001 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| D2 | 1N4001 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| IC1 | 555NLM | DIL08 | No supported OOMP component family could be inferred. |
| Q1 | BC547 | TO-92 | Component family was inferred, but package size was not. |
| R1 | 220K | FREETRONICS_AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | 100K | FREETRONICS_AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | 4M7 | FREETRONICS_AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | 100K | FREETRONICS_AXIAL-0.4 | Component family was inferred, but package size was not. |
| R5 | 47K | FREETRONICS_AXIAL-0.4 | Component family was inferred, but package size was not. |
| RLY1 | G5LE | G5LE | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/FW2-15-Alarm)


<!-- square:start -->
## Inside the board

[board_pattern_drive_relay](../board_pattern_drive_relay/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Battery and power terminals](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | JP2, JP1, JP5, JP8, JP9, D2 |
| [Transistor network](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_switch](../functional_block_analog_switch/README.md) | Q1, C1, C2, C3, C4, C5, R1, R2, R3, R4, R5, JP6 |
| [Relay contacts](oomp_normalized/presentation/modules/B3.svg) | [functional_block_drive_relay](../functional_block_drive_relay/README.md) | RLY1, D1, JP3, JP4, JP7 |
| [Isolated LM555](oomp_normalized/presentation/modules/B4.svg) | [functional_block_clock_timer](../functional_block_clock_timer/README.md) | IC1 |

[Source at 0ec5081424](https://github.com/freetronics/FW2-15-Alarm/tree/0ec5081424f6223013634f7c36d239617df81daf) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 9 placements, 0 missing models and 0 placements to review. 15 footprints remain unmatched.

Original design from [freetronics/FW2-15-Alarm](https://github.com/freetronics/FW2-15-Alarm). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_fw2_15_alarm_fw2_15_alarm_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The alarm board has relay contacts, a transistor input network and an LM555 position with isolated timer signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 49 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

IC1 has no connected timing or output signals. The two PWR labels on JP5 and JP8 share a net. Check the intended assembly before wiring.
<!-- catalogue-blocks:end -->
