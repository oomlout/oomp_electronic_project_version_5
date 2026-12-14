# Adafruit PCM510x I2S DAC

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **29 of 31 eligible references (93.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 54 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C7, C8 | 2 | `electronic_capacitor_0603_2_2_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C12, C13, C15, C19, C22 | 6 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C14, C16, C20, C21 | 4 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17, C18 | 2 | `electronic_capacitor_0603_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| FB1 | 1 | `electronic_ferrite_bead_0603_600_ohm_500_milliamp` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R8, R9, R10 | 5 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | `electronic_resistor_0603_470_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$11, U$12, U$13, U$14 | 4 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| X1 | PCM510XA | TSSOP20 | No supported OOMP component family could be inferred. |
| X3 | TRRS_2SWITCH_PJ332A | PJ-332A | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **138 DRC violations** (10 errors and 128 warnings) and **22 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PCM510x-I2S-DAC-PCB)
