# pcba/Rev A2/pt1-RevA2

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_pt1_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_pt1_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **33 of 34 eligible references (97.1%)**. Those matches cover 19 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 37 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0402_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C6, C9, C10, C14 | 5 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C7, C8 | 4 | `electronic_capacitor_1206_47_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C11, C12, C13 | 4 | `electronic_capacitor_0402_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CON1, CON2 | 2 | `electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| CON3 | 1 | `electronic_connector_usb_a_surface_mount_4_pin_shenzhen_jing_tuo_jin_electronics_912121a2023s10100` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| D1, D2 | 2 | `electronic_diode_tvs_array_sot_23_6_protek_srv054pt7` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| IC1 | 1 | `electronic_ic_converter_usb_to_serial_converter_qfn_16_3_mm_x_3_mm_wch_ch343p` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| IC2 | 1 | `electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| IC3 | 1 | `electronic_ic_logic_configurable_multi_function_gate_sot_23_6_texas_instruments_sn74lvc1g57dbvr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| IC4 | 1 | `electronic_ic_power_management_high_side_power_switch_with_flag_tsot_23_5_richtek_rt9742cgj5` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L1 | 1 | `electronic_ferrite_bead_0805_220_ohm_2_amp_murata_blm21pg221sn1d` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | `electronic_resistor_0402_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0402_510000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0402_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | `electronic_resistor_0402_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| XT1 | 1 | `electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SJ1 | SJ2W | project-tool-mini-RevA2:SJ_2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **345 DRC violations** (296 errors and 49 warnings) and **0 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/electrolama/pt1)
