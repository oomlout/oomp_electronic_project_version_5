# CAD/V2.0.0/Capacitive soil sensor

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **22 of 23 eligible references (95.7%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 40 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | `electronic_capacitor_0603_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C7, C8 | 3 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | `electronic_capacitor_0603_470_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_diode_schottky_sod_323_infineon_bat20j` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2 | 2 | `mechanical_mounting_hole_3_2_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0603_1000000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5, R9 | 3 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_1600_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R11 | 2 | `electronic_resistor_0603_47000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R10 | 2 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | `electronic_ic_timer_555_timer_soic_8_texas_instruments_tlc555cd` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_amplifier_operational_amplifier_msop_8_sg_micro_sgm358yms_tr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R8 | tc33x-2-103e | e-radionica.com footprinti:tc33x-2-103e | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **64 DRC violations** (9 errors and 55 warnings) and **0 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/SolderedElectronics/Capacitive-soil-sensor-hardware-design)
