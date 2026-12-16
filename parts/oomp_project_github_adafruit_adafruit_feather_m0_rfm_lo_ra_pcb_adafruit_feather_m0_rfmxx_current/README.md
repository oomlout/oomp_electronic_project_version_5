# Adafruit Feather M0 RFMxx

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m0_rfm_lo_ra_pcb_adafruit_feather_m0_rfmxx_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m0_rfm_lo_ra_pcb_adafruit_feather_m0_rfmxx_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 34 eligible references (73.5%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 44 footprints. The last render placed 20 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7, C14 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8, C9 | 5 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | `electronic_led_0805` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_16_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R3, R6 | 3 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| SW1 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | RFM69HCW | RFMHCW_SMT | No supported OOMP component family could be inferred. |
| U$4 | ATSAMD21G18_QFN | TQFN48_7MM | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | 32.768 | XTAL3215 | No supported OOMP component family could be inferred. |
| X3 | microUSB | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |
| X4 | uFL | U.FL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **309 DRC violations** (68 errors and 241 warnings) and **52 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-M0-RFM-LoRa-PCB)
