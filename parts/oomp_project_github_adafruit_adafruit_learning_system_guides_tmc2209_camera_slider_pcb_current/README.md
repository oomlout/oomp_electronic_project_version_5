# TMC2209_Camera_Slider/PCB_Files/TMC2209_Camera_Slider_PCB_revB

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| ![KiCad populated view](oomp_normalized/presentation/images/pcb_3d_populated.png) | ![Isometric view](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 121 other references. The PCB contains 114 footprints. The last render placed 6 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| E$1, E$2, E$3, E$5 | 4 | `mechanical_mounting_hole_3_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J2 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| KB2040-1, KB2040-2 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_13_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| MOTOR1, MOTOR2 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| MPM3601 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| ROTARY0 | 1 | `mechanical_mounting_hole_1_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| TFT0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_11_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| DCJACK0 | DCBARRELPTH | DCJACK_2MM_PTH | Component family was inferred, but package size was not. |
| R1 | 2.2K | 0309_12 | Component family was inferred, but package size was not. |
| R2 | 2.2K | 0309_12 | Component family was inferred, but package size was not. |
| X1 | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PIN-LONG-PAD | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PACKAGE-LONG-PAD | No supported OOMP component family could be inferred. |
| X2 | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PIN-LONG-PAD | REMBRANDT-ELECTRONICS---JST-XH-CONNECTORS-V1-0_JST-XH-02-PACKAGE-LONG-PAD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **117 DRC violations** (26 errors and 91 warnings) and **0 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Learning_System_Guides)
