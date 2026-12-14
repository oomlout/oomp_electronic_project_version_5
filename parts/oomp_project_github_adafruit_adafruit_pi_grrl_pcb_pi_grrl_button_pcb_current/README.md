# PiGRRL-ButtonPCB

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_grrl_pcb_pi_grrl_button_pcb_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_grrl_pcb_pi_grrl_button_pcb_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 13 eligible references (15.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 17 footprints. The last render placed 2 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BUMPERS0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| POWER0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| B0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| DOWN0 | 10-XX | B3F-10XX | Component family was inferred, but package size was not. |
| HEADER0 | PINHD-2X20 | 2X20 | No supported OOMP component family could be inferred. |
| LEFT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| RIGHT0 | 10-XX | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| START0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| UP0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| X0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| Y0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **141 DRC violations** (0 errors and 141 warnings) and **20 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiGRRL-PCB)
