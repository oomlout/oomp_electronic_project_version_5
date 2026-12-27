# Hardware/Micro_Bit_Controller_Bit

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_bit_controller_bit_micro_bit_controller_bit_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

OOMP matched **12 of 27 eligible references (44.4%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 52 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3 | 3 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J9 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J2 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J3 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J4 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J5 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J6 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J7 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J8 | Pokehome | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | TACT | TACTILE_SWITCH_SMD_12MM | No supported OOMP component family could be inferred. |
| S2 | TACT | TACTILE_SWITCH_SMD_12MM | No supported OOMP component family could be inferred. |
| S3 | TACT | TACTILE_SWITCH_SMD_12MM | No supported OOMP component family could be inferred. |
| S4 | TACT | TACTILE_SWITCH_SMD_12MM | No supported OOMP component family could be inferred. |
| S5 | TACT | TACTILE_SWITCH_SMD_12MM | No supported OOMP component family could be inferred. |
| S6 | TACT | TACTILE_SWITCH_SMD_12MM | No supported OOMP component family could be inferred. |
| U2 | micro:bit | MICRO_BIT-RA_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Micro_Bit_Controller_Bit)


<!-- catalogue-blocks:start -->
## Functional blocks

Poke-home contacts and local switches share button lines through R1–8. BTN_A and BTN_B route to J1 and J8.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
