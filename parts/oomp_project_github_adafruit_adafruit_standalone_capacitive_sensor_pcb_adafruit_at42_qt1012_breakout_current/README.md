# Adafruit AT42QT1012 Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1012_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1012_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 13 eligible references (84.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 19 footprints. The last render placed 7 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0805_6_8_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0805_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_5_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0805_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0805_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0805_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0805_1000000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$6, U$9, U$10, U$11 | 4 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED1 | LS T77K-J1L2-1-0-2-R18-Z | PLCC2_REVMOUNT | Component family was inferred, but package size was not. |
| U1 | AT42QT1012 | SOT23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **92 DRC violations** (50 errors and 42 warnings) and **6 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Standalone-Capacitive-Sensor-PCB)
