# Hardware/Photon Battery Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **10 of 18 eligible references (55.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 25 footprints. The last render placed 10 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0603_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| D3 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| JP1 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| JP2 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP3 | SPARK_PHOTONTEMPLATE_WIDE | SPARK_PHOTON_TEMPLATE_WIDE | No supported OOMP component family could be inferred. |
| SJ1 | alert | PAD-JUMPER-2-NO_YES_SILK | No supported OOMP component family could be inferred. |
| U1 | MAX1704X | TDFN-8 | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_Battery_Shield)
