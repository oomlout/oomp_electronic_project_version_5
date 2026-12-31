# hardware/SilentStepStick-TMC2100_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_silent_step_stick_silent_step_stick_tmc2100_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_silent_step_stick_silent_step_stick_tmc2100_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 26 eligible references (19.2%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP5 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C0402/100nF/50V | C0402 | The component value could not be normalized into an OOMP ID. |
| C2 | C0402/100nF/50V | C0402 | The component value could not be normalized into an OOMP ID. |
| C3 | C0402/470nF/10V | C0402 | The component value could not be normalized into an OOMP ID. |
| C4 | C0402/4.7uF/10V | C0402 | The component value could not be normalized into an OOMP ID. |
| C5 | C0402/22nF/50V | C0402 | The component value could not be normalized into an OOMP ID. |
| C6 | C0402/100nF/50V | C0402 | The component value could not be normalized into an OOMP ID. |
| C7 | C0402/100nF/50V | C0402 | The component value could not be normalized into an OOMP ID. |
| C8 | C0603/1uF/50V | C0603 | The component value could not be normalized into an OOMP ID. |
| CFG1 | JUMPER2-0201 | JUMPER2-0201 | The component value could not be normalized into an OOMP ID. |
| CFG2 | JUMPER2-0201 | JUMPER2-0201 | The component value could not be normalized into an OOMP ID. |
| CFG3 | JUMPER2-0201 | JUMPER2-0201 | The component value could not be normalized into an OOMP ID. |
| CFG4 | JUMPER3-0201-NC | JUMPER3-0201_NC | The component value could not be normalized into an OOMP ID. |
| CFG5 | JUMPER3-0201 | JUMPER3-0201 | The component value could not be normalized into an OOMP ID. |
| CFG6 | JUMPER2-0201 | JUMPER2-0201 | The component value could not be normalized into an OOMP ID. |
| IC1 | TMC2100_QFN36 | QFN36 | No supported OOMP component family could be inferred. |
| R1 | R0402/2R2 | R0402 | The component value could not be normalized into an OOMP ID. |
| R2 | R0805/0R11 | M0805 | The component value could not be normalized into an OOMP ID. |
| R3 | R0402/0 | R0402 | The component value could not be normalized into an OOMP ID. |
| R4 | R0805/0R11 | M0805 | The component value could not be normalized into an OOMP ID. |
| R5 | R0402/20k | R0402 | The component value could not be normalized into an OOMP ID. |
| R6 | 20k | POT_EVM3R | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/SilentStepStick)
