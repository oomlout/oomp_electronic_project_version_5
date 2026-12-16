# hardware/AlphaNumeric-Display-Driver

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 9 eligible references (55.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 17 footprints. The last render placed 2 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_1206_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C2 | 1 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R1 | 1 | `electronic_resistor_0402_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| INPUT0 | M06SMD-FEMALE-V2 | 1X06-SMD-FEMALE-V2 | PCB pad count or mounting type conflicts with the inferred part. |
| OUTPUT0 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | A6282-LP | TSSOP-24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Alphanumeric_Display_Driver)
