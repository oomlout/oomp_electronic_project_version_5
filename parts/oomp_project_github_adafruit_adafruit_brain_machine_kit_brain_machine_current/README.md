# pcb/brain

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_machine_kit_brain_machine_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 17 eligible references (29.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 27 footprints. The last render placed 0 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| +0, HYPHEN0, L+0, L-0 | 4 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| -0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1.0uF | E2,5-5 | Component family was inferred, but package size was not. |
| C2 | 1.0uF | E2,5-5 | Component family was inferred, but package size was not. |
| IC1 | ATTINY25-20P | DIL08 | No supported OOMP component family could be inferred. |
| ISP0 | AVRISP-6 | AVRISP | No supported OOMP component family could be inferred. |
| ON/OFF0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| R1 | 1.0k | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 1.0k | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 47ohm | 0207_10 | Component family was inferred, but package size was not. |
| R4 | 47ohm | 0207_10 | Component family was inferred, but package size was not. |
| R+0 | PINHD-1X1 | 1X01 | Component family was inferred, but package size was not. |
| R-0 | PINHD-1X1 | 1X01 | Component family was inferred, but package size was not. |
| X1 | STEREOJACK | STX3100 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **64 DRC violations** (32 errors and 32 warnings) and **0 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Brain-Machine-Kit)
