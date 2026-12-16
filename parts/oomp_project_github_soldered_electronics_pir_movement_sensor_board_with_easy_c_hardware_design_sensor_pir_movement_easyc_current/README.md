# CAD/V1.1.0/PIR Movement sensor board with easyC

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_pir_movement_sensor_board_with_easy_c_hardware_design_sensor_pir_movement_easyc_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 14 eligible references (92.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 36 footprints. The last render placed 5 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0402` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | `mechanical_mounting_hole_3_2_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1, K3 | 2 | `electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| K2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| K4 | 1 | `electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | `electronic_resistor_0402_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_sensor_pir_3_pin_am312` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| U3 | 1 | `electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| K5 | PIR_lens | e-radionica.com footprinti:PIR_senzor_kapica | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/SolderedElectronics/PIR-Movement-sensor-board-with-easyC-hardware-design)
