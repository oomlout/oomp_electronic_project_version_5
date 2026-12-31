# hardware/SilentStepStick-TMC5160_v13

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_silent_step_stick_silent_step_stick_tmc5160_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_silent_step_stick_silent_step_stick_tmc5160_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 37 eligible references (54.1%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C15, C16 | 3 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C7, C11, C12, C13, C14 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0402_22_nano_farad`](https://oom.lt/electronic_capacitor_0402_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| P1, P2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9, R10 | 4 | [`electronic_resistor_0402_47_ohm`](https://oom.lt/electronic_resistor_0402_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | C0201 | The exact normalized component is not present in the OOMP parts directory. |
| CFG4 | PAD-0.5_NC | PAD-0.5_NC | Component family was inferred, but package size was not. |
| CFG5 | PAD-0.5_NC | PAD-0.5_NC | Component family was inferred, but package size was not. |
| CFG6 | PAD-0.5_NC | PAD-0.5_NC | Component family was inferred, but package size was not. |
| IC1 | TMC5160-WA | VQFN56(47)_8.0X8.0X0.9MM_0.5P_EP | No supported OOMP component family could be inferred. |
| IC2 | FDMC8030 | 8-POWERWDFN | No supported OOMP component family could be inferred. |
| IC3 | FDMC8030 | 8-POWERWDFN | No supported OOMP component family could be inferred. |
| IC4 | FDMC8030 | 8-POWERWDFN | No supported OOMP component family could be inferred. |
| IC5 | FDMC8030 | 8-POWERWDFN | No supported OOMP component family could be inferred. |
| P3 | MA02-1 | MA02-1 | No supported OOMP component family could be inferred. |
| R11 | 75mR | R1206 | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 75mR | R1206 | The exact normalized component is not present in the OOMP parts directory. |
| R17 | 2R2/1% | R0402 | The exact normalized component is not present in the OOMP parts directory. |
| X1 | PASSER-04 | PASSER_04MM | No supported OOMP component family could be inferred. |
| X2 | PASSER-04 | PASSER_04MM | No supported OOMP component family could be inferred. |
| X3 | PASSER-04 | PASSER_04MM | No supported OOMP component family could be inferred. |
| X4 | PASSER-04 | PASSER_04MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/SilentStepStick)
