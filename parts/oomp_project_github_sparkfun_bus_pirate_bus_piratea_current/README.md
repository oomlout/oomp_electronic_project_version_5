# Hardware/BusPirate-v3.6a

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 38 eligible references (63.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 48 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C10, C11 | 6 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C7, C8, C9 | 5 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_5_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L1 | 1 | `electronic_ferrite_bead_0603_600_ohm_500_milliamp` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED3, LED5, LED7 | 4 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PCB1 | 1 | `mechanical_mounting_hole_3_2_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R4, R6, R7, R9 | 4 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | `electronic_resistor_0603_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP1 | M05X2SHD_SMD | 2X5-SHROUDED_SMD | No supported OOMP component family could be inferred. |
| R1 | 0.27 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | 0.27 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 0.27 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MIC5205 3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | PIC24FJ64GA002 | SSOP28 | No supported OOMP component family could be inferred. |
| U4 | MIC5205 5V0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U6 | 4066 | TSSOP14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Bus_Pirate)
