# pcb/tvbgone3

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 23 eligible references (13.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 23 footprints. The last render placed 0 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| +0, HYPHEN0 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| -0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 100uF | E2,5-5 | Component family was inferred, but package size was not. |
| IC1 | ATTINY85V-10P | DIL08 | No supported OOMP component family could be inferred. |
| ICSP0 | PINHD-2X3THM | ISP6 | No supported OOMP component family could be inferred. |
| LED1 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED2 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED3 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED4 | LED | 5MM-SIDE | Component family was inferred, but package size was not. |
| LED5 | RED | LED3MM | Component family was inferred, but package size was not. |
| Q1 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q2 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q3 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q4 | 2N3904 | TO92-EZ | Component family was inferred, but package size was not. |
| Q5 | MPS2907A | TO92-CBE | Component family was inferred, but package size was not. |
| R1 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 10K (opt) | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| R5 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| XTL1 | 8.0MHz | CERM_OSC | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **140 DRC violations** (76 errors and 64 warnings) and **23 unconnected items**. 19 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/TV-B-Gone-kit)
