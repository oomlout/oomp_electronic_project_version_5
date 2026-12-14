# ESP32S3/Easyduino_ESP32S3

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32s3_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32s3_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **34 of 35 eligible references (97.1%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 35 footprints. The last render placed 30 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4, C5, C8, C9 | 6 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C10 | 3 | `electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D4 | 2 | `electronic_led_0402_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2, D3 | 2 | `electronic_diode_schottky_0402` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J1, J2 | 2 | `electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| Q1, Q2 | 2 | `electronic_transistor_sot_23_bipolar_npn` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4, R5, R10 | 4 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R6, R7, R8, R11 | 6 | `electronic_resistor_0402_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | `electronic_resistor_0402_2400_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1, SW2 | 2 | `electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | `electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | `electronic_ic_converter_usb_to_serial_converter_qfn_28_5_mm_x_5_mm_silicon_labs_cp2102n_a01_gqfn28r` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U5 | 1 | `electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | ESP32-S3-DevKitC | Espressif:ESP32-S3-DevKitC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **21 DRC violations** (16 errors and 5 warnings) and **0 unconnected items**. 0 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Hanqaqa/Easyduino)
