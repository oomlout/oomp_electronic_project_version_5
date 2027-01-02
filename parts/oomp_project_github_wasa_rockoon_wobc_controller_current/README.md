# hardware/modules/Controller/Controller

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_controller_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wasa_rockoon_wobc_controller_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **50 of 87 eligible references (57.5%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 89 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C101, C102 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C103, C104, C107, C108, C110, C112, C113, C114, C115, C116, C117, C118 | 12 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C105, C106 | 2 | [`electronic_capacitor_0402_27_pico_farad`](https://oom.lt/electronic_capacitor_0402_27_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C109, C111 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D101, D105, D106 | 3 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R101, R109, R111 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R102, R105, R108, R110, R112, R114, R115, R116, R117, R118 | 10 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R103, R104 | 2 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R113, R119, R120, R121, R122, R123, R124, R125, R126, R127, R128 | 11 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R129 | 1 | [`electronic_resistor_0402_120_ohm`](https://oom.lt/electronic_resistor_0402_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U101 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U104 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D102 | 5V | Diode_SMD:D_SOD-882 | Component family was inferred, but package size was not. |
| D103 | 5V | Diode_SMD:D_SOD-882 | Component family was inferred, but package size was not. |
| D104 | 5V | Diode_SMD:D_SOD-882 | Component family was inferred, but package size was not. |
| D107 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D108 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D109 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D110 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D111 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D112 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D113 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D114 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D115 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D116 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D117 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D118 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D119 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| D120 | LED | LED_THT:LED_D3.0mm_FlatTop | Component family was inferred, but package size was not. |
| J101 | DEBUG | Connector_PinHeader_1.27mm:PinHeader_1x03_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J102 | Conn_01x04_MountingPin | WOBCLibrary:Grove_4P_L_SMD | Component family was inferred, but package size was not. |
| J103 | Jumper | Connector_PinHeader_1.27mm:PinHeader_1x02_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J104 | Conn_01x04_MountingPin | WOBCLibrary:Grove_4P_L_SMD | Component family was inferred, but package size was not. |
| lcd101 | SC2004CSWB-XA-LB-G | WOBCLibrary:SC2004CSWB | No supported OOMP component family could be inferred. |
| REF** | Board_2U_120x60 | WOBCLibrary:Board_2U_120x60 | No supported OOMP component family could be inferred. |
| SW101 | RESET_sw | WOBCLibrary:TVAF06-A020B-R | No supported OOMP component family could be inferred. |
| SW102 | BOOT0 | WOBCLibrary:TVAF06-A020B-R | No supported OOMP component family could be inferred. |
| SW103 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| SW104 | ~ | WOBCLibrary:RotarySwitch_2x04 | No supported OOMP component family could be inferred. |
| SW105 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| SW106 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| SW107 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| SW108 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| SW109 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| SW110 | sw1 | WOBCLibrary:ToggleSwitch | No supported OOMP component family could be inferred. |
| U102 | SN65HVD230 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U103 | W25Q128JVS | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| USB101 | USB_C_Receptacle_USB2.0 | WOBCLibrary:USB_C_TYPEC-301S-ACP16X7 | Component family was inferred, but package size was not. |
| Y101 | Crystal_GND24 | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/wasa-rockoon/WOBC)
