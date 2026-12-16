# Hardware/MicroMod-Artemis-ProcessorBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **22 of 27 eligible references (81.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 42 footprints. The last render placed 21 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C18, C20, C21 | 4 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | `electronic_capacitor_0402_220_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | `electronic_capacitor_0603_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C13 | 2 | `electronic_capacitor_0402_15_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | `electronic_capacitor_0402_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C28 | 1 | `electronic_capacitor_0402_1_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R6, R14 | 4 | `electronic_resistor_0402_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R7 | 3 | `electronic_resistor_0402_150000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R15 | 1 | `electronic_resistor_0402_220000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Y1 | 1 | `electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D7 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| U1 | ARTEMIS_MODULESMD | ARTEMIS_FP | No supported OOMP component family could be inferred. |
| U2 | TSV524 | QFN-16 | No supported OOMP component family could be inferred. |
| U6 | CH340E_MSOP10 | MSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Artemis_Processor)
