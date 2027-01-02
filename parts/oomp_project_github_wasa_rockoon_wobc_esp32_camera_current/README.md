# hardware/components/ESP32Camera/ESP32Camera

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_esp32_camera_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_esp32_camera_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **23 of 40 eligible references (57.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C8, C9 | 7 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C10, C11, C12 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6 | 2 | [`electronic_resistor_0402_51000_ohm`](https://oom.lt/electronic_resistor_0402_51000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_33000_ohm`](https://oom.lt/electronic_resistor_0402_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_200000_ohm`](https://oom.lt/electronic_resistor_0402_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R10 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8`](https://oom.lt/electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | ESD9B5.0ST5G | Diode_SMD:D_SOD-523 | Component family was inferred, but package size was not. |
| D3 | ESD9B5.0ST5G | Diode_SMD:D_SOD-523 | Component family was inferred, but package size was not. |
| D4 | ESD9B5.0ST5G | Diode_SMD:D_SOD-523 | Component family was inferred, but package size was not. |
| J1 | TYPE-C 16PFS 2JCB0.8-H7.45 IPX8 | WOBCLibrary:USB-C-SMD_SHOUHAN_TYPE-C-16PFS-2JCB0.8-H7.45 | Component family was inferred, but package size was not. |
| J2 | Conn_01x24_Shielded | WOBCLibrary:FPC-SMD_24P-P0.50_HCTL_HC-FPC-05-10-24RLTAG | Component family was inferred, but package size was not. |
| J3 | LiPo | Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| L1 | 3.3uH | Inductor_SMD:L_Murata_DFE201610P | Component family was inferred, but package size was not. |
| L2 | 3.3uH | Inductor_SMD:L_Murata_DFE201610P | Component family was inferred, but package size was not. |
| L3 | 3.3uH | Inductor_SMD:L_Murata_DFE201610P | Component family was inferred, but package size was not. |
| LED1 | WS2812B | WOBCLibrary:LED_XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| MICRO_SD1 | TF-01A | WOBCLibrary:TF-01A | No supported OOMP component family could be inferred. |
| MK1 | SPH0641LU4H-1 | Sensor_Audio:Knowles_LGA-5_3.5x2.65mm | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | WOBCLibrary:TVAF06-A020B-R | No supported OOMP component family could be inferred. |
| U2 | TPS62A0x | Package_TO_SOT_SMD:SOT-563 | No supported OOMP component family could be inferred. |
| U3 | TPS62A0x | Package_TO_SOT_SMD:SOT-563 | No supported OOMP component family could be inferred. |
| U4 | TPS62A0x | Package_TO_SOT_SMD:SOT-563 | No supported OOMP component family could be inferred. |
| U5 | MCP73871 | Package_DFN_QFN:QFN-20-1EP_4x4mm_P0.5mm_EP2.5x2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/wasa-rockoon/WOBC)
