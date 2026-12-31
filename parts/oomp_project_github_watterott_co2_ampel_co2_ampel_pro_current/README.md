# CO2-Ampel-Pro_v12

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **47 of 74 eligible references (63.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 66 other references. The PCB contains 88 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C7, C10, C11, C13, C14, C15, C17, C18, C19, C20, C21, C22, C25, C26, C28 | 19 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C8 | 3 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C12 | 2 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16, C23, C24, C27 | 4 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R8, R9, R13, R14, R17 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R15 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R12, R16 | 3 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ANT0 |   | 1,6_0,9 | No supported OOMP component family could be inferred. |
| D1 | D_ESD5V3U2U-03F | SOT723 | Component family was inferred, but package size was not. |
| D3 | BAS3010 | SOD323 | Component family was inferred, but package size was not. |
| D4 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D5 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D6 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D7 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| IC1 | ATSAMD21G18A-MU | QFN48-PAD | No supported OOMP component family could be inferred. |
| IC2 | VREG-AP2111H-3V3 | SOT223 | No supported OOMP component family could be inferred. |
| IC3A0 | SCD30 | SCD30 | No supported OOMP component family could be inferred. |
| IC3B0 | SCD4X | SCD4X | No supported OOMP component family could be inferred. |
| IC4 | ATECC608A-MAHDA | UDFN8 | No supported OOMP component family could be inferred. |
| IC5 | ATWINC1500-MR210PB | ATWINC1500-MX210 | No supported OOMP component family could be inferred. |
| IC6 | RFM9XW | RFM9X | No supported OOMP component family could be inferred. |
| IC7A0 | BMP280 | LGA8 | No supported OOMP component family could be inferred. |
| IC7B0 | LPS22HB | LPS22HB | No supported OOMP component family could be inferred. |
| J1 | USB-C-S | USB-C-S | Component family was inferred, but package size was not. |
| J2 | SWD-2X5-SMD | SWD-2X5_SMD | No supported OOMP component family could be inferred. |
| J3 | SWD-1X5-SMDNC | SWD-1X5_SMDNC | No supported OOMP component family could be inferred. |
| J4 | Qwiic | JST_SM04B-SRSS-TB | No supported OOMP component family could be inferred. |
| J5 | WS2812_Out | JST_SM04B-SRSS-TB | Component family was inferred, but package size was not. |
| L1 | BLM18PG221SH1D | C0603 | No supported OOMP component family could be inferred. |
| LS1 | SP-CSS-0575A-SMT | CUI_CSS-0575A-SMT | No supported OOMP component family could be inferred. |
| SW1 | PTS645SK50SMTR92-Red | PTS840P | No supported OOMP component family could be inferred. |
| SW2 | PTS645SH50SMTR92-Grey | PTS840P | No supported OOMP component family could be inferred. |
| T1 | PT-IN-S63DTLS | C0603T | No supported OOMP component family could be inferred. |
| T2 | N-Chn | SOT23 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/CO2-Ampel)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [carbon_dioxide](../../navigation/board_pattern/sensor/environmental/carbon_dioxide/README.md) / [example_0010](../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="CO2-Ampel-Pro_v12 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1045/README.md) · [SPI](../interface_digital_spi/example/example_0452/README.md) · [UART](../interface_digital_uart/example/example_0545/README.md) · [SWD](../interface_programming_swd/example/example_0163/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0251/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0484/README.md) · [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0087/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0287/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0856/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0955/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0590/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0948/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0643/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0842/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0377/README.md) |

[SAMD21 controller](#circuit-1) | [USB and input protection](#circuit-2) | [AP2111H supply](#circuit-3) | [SWD and reset](#circuit-4) | [CO₂ sensor options](#circuit-5) | [Qwiic port](#circuit-6) | [Pressure sensor options](#circuit-7) | [ATECC608A](#circuit-8) | [Light input](#circuit-9) | [WINC1500 radio](#circuit-10) | [RFM9XW radio](#circuit-11) | [Four WS2812B pixels](#circuit-12) | [Sounder and driver](#circuit-13) | [Status and input](#circuit-14)

<a name="circuit-1"></a>
### SAMD21 controller · IC1 · ATSAMD21G18A-MU

| Circuit and taxonomy | Components |
|---|---|
| [B1 · SAMD21 controller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [example_0009](../functional_block_controller_microcontroller/example/example_0009/README.md)<br>↳ Local bypass · C2 100n · +3V3 to GND<br>↳ Local bypass · C3 100n · +3V3 to GND<br>↳ Local bypass · C4 100n · +3V3 to GND | IC1 ATSAMD21G18A-MU (unmatched) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 2u2](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C6 2u2](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C7 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 2u2](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · L1 BLM18PG221SH1D (unmatched) |

<a name="circuit-2"></a>
### USB and input protection · J1 · USB-C-S

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB and input protection · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [example_0030](../functional_block_connector_usb_type_c/example/example_0030/README.md) | J1 USB-C-S (unmatched) · [R3 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R4 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [F1 0.5A](https://oom.lt/electronic_fuse_0805_resettable) · D1 D_ESD5V3U2U-03F (unmatched) |

<a name="circuit-3"></a>
### AP2111H supply · IC2 · VREG-AP2111H-3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · AP2111H supply · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0001/README.md)<br>↳ Input bypass · C10 100n · +5V to GND<br>↳ Input bypass · C9 22u · +5V to GND<br>↳ Output bypass · C11 100n · +3V3 to GND<br>↳ Output bypass · C12 22u · +3V3 to GND | IC2 VREG-AP2111H-3V3 (unmatched) · [C9 22u](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C10 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C11 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C12 22u](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-4"></a>
### SWD and reset · J2 · SWD-2X5-SMD

| Circuit and taxonomy | Components |
|---|---|
| [B4 · SWD and reset · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0063](../functional_block_programming_debug_port/example/example_0063/README.md) | J2 SWD-2X5-SMD (unmatched) · J3 SWD-1X5-SMDNC (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) · [R6 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · SW1 PTS645SK50SMTR92-Red (unmatched) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### CO₂ sensor options · IC3A0 · SCD30

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · CO₂ sensor options · IC3A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [carbon_dioxide](../../navigation/functional_block/sensor/environmental/carbon_dioxide/README.md) / [example_0001](../functional_block_sensor_environmental_carbon_dioxide/example/example_0001/README.md) | IC3A0 SCD30 (unmatched) · IC3B0 SCD4X (unmatched) · [R8 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C13 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C15 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C16 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-6"></a>
### Qwiic port · J4 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Qwiic port · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0206](../functional_block_connector_i2c_qwiic/example/example_0206/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 Qwiic (unmatched) |

<a name="circuit-7"></a>
### Pressure sensor options · IC7A0 · BMP280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Pressure sensor options · IC7A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [pressure](../../navigation/functional_block/sensor/environmental/pressure/README.md) / [example_0001](../functional_block_sensor_environmental_pressure/example/example_0001/README.md) | IC7A0 BMP280 (unmatched) · IC7B0 LPS22HB (unmatched) · [C28 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [R13 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R14 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-8"></a>
### ATECC608A · IC4 · ATECC608A-MAHDA

| Circuit and taxonomy | Components |
|---|---|
| [B8 · ATECC608A · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [example_0010](../functional_block_security_authentication/example/example_0010/README.md)<br>↳ Local bypass · C18 100n · +3V3 to GND | IC4 ATECC608A-MAHDA (unmatched) · [C18 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Light input · T1 · PT-IN-S63DTLS

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Light input · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [example_0008](../functional_block_sensor_optical/example/example_0008/README.md) | T1 PT-IN-S63DTLS (unmatched) · [R10 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [C14 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-10"></a>
### WINC1500 radio · IC5 · ATWINC1500-MR210PB

| Circuit and taxonomy | Components |
|---|---|
| [B10 · WINC1500 radio · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [radio](../../navigation/functional_block/radio/README.md) / [wifi](../../navigation/functional_block/radio/wifi/README.md) / [example_0004](../functional_block_radio_wifi/example/example_0004/README.md)<br>↳ Local bypass · C23 4u7 · +3V3 to GND<br>↳ Local bypass · C24 4u7 · +3V3 to GND<br>↳ Local bypass · C25 100n · +3V3 to GND | IC5 ATWINC1500-MR210PB (unmatched) · [R16 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [C23 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C24 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C25 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-11"></a>
### RFM9XW radio · IC6 · RFM9XW

| Circuit and taxonomy | Components |
|---|---|
| [B11 · RFM9XW radio · IC6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [radio](../../navigation/functional_block/radio/README.md) / [lora](../../navigation/functional_block/radio/lora/README.md) / [example_0001](../functional_block_radio_lora/example/example_0001/README.md)<br>↳ Local bypass · C26 100n · +3V3 to GND<br>↳ Local bypass · C27 4u7 · +3V3 to GND | IC6 RFM9XW (unmatched) · ANT0   (unmatched) · [R17 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C26 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C27 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-12"></a>
### Four WS2812B pixels · D3 · BAS3010

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Four WS2812B pixels · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [example_0007](../functional_block_lighting_addressable_led/example/example_0007/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [1_mm](../../navigation/functional_block/connector/power_and_data/jst/1_mm/README.md) | D3 BAS3010 (unmatched) · D4 WS2812B (unmatched) · D5 WS2812B (unmatched) · D6 WS2812B (unmatched) · D7 WS2812B (unmatched) · [C19 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C20 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C21 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C22 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [R15 330](https://oom.lt/electronic_resistor_0402_330_ohm) · J5 WS2812_Out (unmatched) |

<a name="circuit-13"></a>
### Sounder and driver · T2 · N-Chn

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Sounder and driver · T2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0026](../functional_block_audio_buzzer/example/example_0026/README.md) | T2 N-Chn (unmatched) · [R11 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R12 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · LS1 SP-CSS-0575A-SMT (unmatched) |

<a name="circuit-14"></a>
### Status and input · D2 · red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Status and input · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0443](../functional_block_indicator_status/example/example_0443/README.md) | [D2 red](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · SW2 PTS645SH50SMTR92-Grey (unmatched) · [C17 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Circuit diagrams

[SAMD21 controller](oomp_normalized/presentation/modules/B1.svg) · [USB and input protection](oomp_normalized/presentation/modules/B2.svg) · [AP2111H supply](oomp_normalized/presentation/modules/B3.svg) · [SWD and reset](oomp_normalized/presentation/modules/B4.svg) · [CO₂ sensor options](oomp_normalized/presentation/modules/B5.svg) · [Qwiic port](oomp_normalized/presentation/modules/B6.svg) · [Pressure sensor options](oomp_normalized/presentation/modules/B7.svg) · [ATECC608A](oomp_normalized/presentation/modules/B8.svg) · [Light input](oomp_normalized/presentation/modules/B9.svg) · [WINC1500 radio](oomp_normalized/presentation/modules/B10.svg) · [RFM9XW radio](oomp_normalized/presentation/modules/B11.svg) · [Four WS2812B pixels](oomp_normalized/presentation/modules/B12.svg) · [Sounder and driver](oomp_normalized/presentation/modules/B13.svg) · [Status and input](oomp_normalized/presentation/modules/B14.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [USB-C CC termination resistor](oomp_normalized/presentation/classifications/component_role_connector_usb_cc_termination_resistor.svg) · [USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Input bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_input_bypass_capacitor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Output bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_output_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [Qwiic](oomp_normalized/presentation/classifications/connector_standard_i2c_qwiic.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

[Source at 74d2114c5f](https://github.com/watterott/CO2-Ampel/tree/74d2114c5f10070467c8033bf9d1b68115a52ff3) · [Source manifest](../../config/part_details/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 47 placements, 0 missing models and 0 placements to review. 27 footprints remain unmatched.

Original design from [watterott/CO2-Ampel](https://github.com/watterott/CO2-Ampel). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A SAMD21 reads CO₂ and light sensors and controls a four-pixel indicator and sounder. Two radio interfaces share SPI.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 302 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The CO₂ and pressure circuits each show two sensor options. Verify fitted devices and antenna connections.
<!-- catalogue-blocks:end -->
