# AppleII/FujiApple-DevKit-IDC-20-Rev1/FujiApple-DevKit-IDC-20

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_fuji_apple_dev_kit_idc_20_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_fuji_apple_dev_kit_idc_20_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 32 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R13, R14, R15 | 5 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R7, R8, R9, R10, R12, R16 | 10 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0805_270_ohm`](https://oom.lt/electronic_resistor_0805_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 47uF 10v | Capacitor_Tantalum_SMD:CP_EIA-3528-15_AVX-H_Pad1.50x2.35mm_HandSolder | Component family was inferred, but package size was not. |
| C2 | 220uF 10v | Capacitor_Tantalum_SMD:CP_EIA-7343-30_AVX-N_Pad2.25x2.55mm_HandSolder | Component family was inferred, but package size was not. |
| D1 | WIFI | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | BUS | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | B140-E3 | Diode_SMD:D_SMA | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J1 | Conn_02x10_Odd_Even | Connector_IDC:IDC-Header_2x10_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| P1 | ST-TF-003A | ST-TF-003A:SUNTECH_ST-TF-003A | No supported OOMP component family could be inferred. |
| SW1 | ButtonA | Button_Switch_SMD:SW_Push_SPST_NO_Alps_SKRK | No supported OOMP component family could be inferred. |
| SW2 | Reset | Button_Switch_SMD:SW_Push_SPST_NO_Alps_SKRK | No supported OOMP component family could be inferred. |
| U1 | LSF0204PWR | Package_SO:TSSOP-14_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U2 | LSF0204PWR | Package_SO:TSSOP-14_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | LSF0204PWR | Package_SO:TSSOP-14_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U4 | ESP32-DevKitC-VE | ESP32-DEVKITC-32U:MODULE_ESP32-DEVKITC-32U | No supported OOMP component family could be inferred. |
| U5 | SFH690AT | Package_SO:SO-4_4.4x3.9mm_P2.54mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/FujiNetWIFI/fujinet-hardware)
