# Adafruit GP8403 Breakout Board rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 30 eligible references (76.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 62 other references. The PCB contains 61 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C5, C6 | 4 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0603_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3, CONN4 | 2 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R7, R8 | 7 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$17, U$19, U$21 | 4 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | MBR0540 | SOD-123FL | Component family was inferred, but package size was not. |
| D3 | H12VND5U | SOD-523 | Component family was inferred, but package size was not. |
| D4 | H12VND5U | SOD-523 | Component family was inferred, but package size was not. |
| L1 | 10uH | INDUCTOR_1007 | Component family was inferred, but package size was not. |
| R6 | 87.6k | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| U1 | GP8403 | ESSOP10-EP | No supported OOMP component family could be inferred. |
| U3 | TPS61040 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **345 DRC violations** (46 errors and 299 warnings) and **31 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-GP8403-Breakout-Board-PCB)
