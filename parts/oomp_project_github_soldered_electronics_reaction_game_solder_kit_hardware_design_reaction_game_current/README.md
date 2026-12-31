# CAD/V1.0.0/Reaction game

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_reaction_game_solder_kit_hardware_design_reaction_game_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_reaction_game_solder_kit_hardware_design_reaction_game_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 18 eligible references (16.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| K1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr`](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | THT_LED_5MM_BLUE | e-radionica.com footprinti:THT_LED_5MM_BLUE | Component family was inferred, but package size was not. |
| D2 | THT_LED_5MM_YELLOW | e-radionica.com footprinti:THT LED 5mm YELLOW | Component family was inferred, but package size was not. |
| D3 | THT_LED_5mmRED | e-radionica.com footprinti:THT LED 5mm RED | Component family was inferred, but package size was not. |
| D4 | THT_LED_5MM_GREEN | e-radionica.com footprinti:THT LED 5mm GREEN | Component family was inferred, but package size was not. |
| H1 | HOLE_5mm | e-radionica.com footprinti:HOLE_5mm | No supported OOMP component family could be inferred. |
| K2 | CR2032_HOLDER | e-radionica.com footprinti:CR2034_HOLDER | No supported OOMP component family could be inferred. |
| R1 | 330R | e-radionica.com footprinti:THT OTPORNIK | Component family was inferred, but package size was not. |
| R2 | 330R | e-radionica.com footprinti:THT OTPORNIK | Component family was inferred, but package size was not. |
| R3 | 330R | e-radionica.com footprinti:THT OTPORNIK | Component family was inferred, but package size was not. |
| R4 | 330R | e-radionica.com footprinti:THT OTPORNIK | Component family was inferred, but package size was not. |
| S1 | SS-12D02-VG4 | e-radionica.com footprinti:SS-12D02-VG4 | No supported OOMP component family could be inferred. |
| S2 | 12MM_PUSHBUTTON_RED | e-radionica.com footprinti:PUSHBUTTON 12MM RED | No supported OOMP component family could be inferred. |
| S3 | 12MM_PUSBUTTON_YELLOW | e-radionica.com footprinti:PUSHBUTTON 12MM YELLOW | No supported OOMP component family could be inferred. |
| S4 | 12MM_PUSHBUTTON_BLUE | e-radionica.com footprinti:PUSH BUTTON 12MM BLUE | No supported OOMP component family could be inferred. |
| S5 | 12MM_PUSHBUTTON_GREEN | e-radionica.com footprinti:PUSH BUTTON 12MM GREEN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/SolderedElectronics/Reaction-game-Solder-kit-hardware-design)
