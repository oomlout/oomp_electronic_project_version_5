# Adafruit TPS65131 Split Power Supply

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 30 eligible references (70.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 47 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C40, C50 | 6 | `electronic_capacitor_0805_22_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | `electronic_capacitor_0603_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | `electronic_capacitor_0603_4_7_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | `electronic_capacitor_0603_220_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C10 | 2 | `electronic_capacitor_0603_15_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0603_560000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5, R6 | 3 | `electronic_resistor_0603_47000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0603_750000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123FL | Component family was inferred, but package size was not. |
| D2 | MBR120 | SOD-123FL | Component family was inferred, but package size was not. |
| L1 | 4.7uH 2A / YSMC0420V-4R7M | INDUCTOR_4X4MM_NR401 | No supported OOMP component family could be inferred. |
| L2 | 4.7uH 2A / YSMC0420V-4R7M | INDUCTOR_4X4MM_NR401 | No supported OOMP component family could be inferred. |
| Q1 | AO3401A | SOT23-WIDE | Component family was inferred, but package size was not. |
| R4 | 59K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| U1 | TPS65131 | QFN24_4MM | No supported OOMP component family could be inferred. |
| VR1 | 100K | TRIMPOT_BOURNS_TC33X-2 | No supported OOMP component family could be inferred. |
| VR2 | 100K | TRIMPOT_BOURNS_TC33X-2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **146 DRC violations** (26 errors and 120 warnings) and **61 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-TPS65131-Split-Power-Supply-PCB)
