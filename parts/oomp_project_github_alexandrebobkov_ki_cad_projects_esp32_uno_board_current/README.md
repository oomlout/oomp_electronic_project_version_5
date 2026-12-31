# ESP32-Uno/ESP32-Uno-Board-v3/ESP32-Uno-Board-v2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_uno_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_uno_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **9 of 24 eligible references (37.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D3 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_1206_5100_ohm`](https://oom.lt/electronic_resistor_1206_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5 | 3 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_1206_470_ohm`](https://oom.lt/electronic_resistor_1206_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8`](https://oom.lt/electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_advanced_monolithic_systems_ams1117_5`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_advanced_monolithic_systems_ams1117_5) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A2 | Arduino_Uno_X_Shield | Alexander Footprint Library:Arduino Uno X | No supported OOMP component family could be inferred. |
| BTN1 | BOOT | Alexander Footprint Library:TL1014BF160QG_EWI | No supported OOMP component family could be inferred. |
| BTN3 | RST | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx31-2LFS | Component family was inferred, but package size was not. |
| BTN4 | BOOT | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx31-2LFS | Component family was inferred, but package size was not. |
| C1 | 100uF | Alexander Footprint Library:CAP_A765EB_KEM | Component family was inferred, but package size was not. |
| C2 | 10uF | Alexander Footprint Library:C_CAP_CL31_SAM | Component family was inferred, but package size was not. |
| C3 | 1uF | Alexander Footprint Library:C_CAP_CL31_SAM | Component family was inferred, but package size was not. |
| D1 | MMSZ52xxB | Alexander Footprint Library:ZDO_SMB_DO-214AA_CIP | Component family was inferred, but package size was not. |
| D2 | LED | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J1 | USB-C_Receptacle_Data_16P_GCT-USB4085 | Alexander Footprint Library:USB-C_GCT CONN16_USB4085-GF-A | Component family was inferred, but package size was not. |
| J2 | Barrel_Jack_Switch | Alexander Footprint Library:Jack-Barrel_CUI_PJ-002B | No supported OOMP component family could be inferred. |
| Q1 | DMP6180SK3 | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| SW1 | SW_SPDT | PinSocker 2.54mm:PinSocket_1x03_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| SW2 | SW | Alexander Footprint Library:SWITCH_FSMSMTR_TYC | No supported OOMP component family could be inferred. |
| U2 | LM1117MP-3.3 | Package_TO_SOT_SMD:SOT-223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)
