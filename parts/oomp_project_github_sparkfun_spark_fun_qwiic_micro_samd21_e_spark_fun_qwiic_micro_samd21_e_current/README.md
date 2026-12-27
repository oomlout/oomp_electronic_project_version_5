# Hardware/SparkFun_Qwiic_Micro_SAMD21E

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **20 of 28 eligible references (71.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 78 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3 | 3 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J5 | USB_MICRO-B_HALF_PTH_MILL | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| J6 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | 3.1A/30V/105mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDT-SMD-RIGHT-ANGLE | SWITCH_SPST_SMD_A | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U2 | W25Q32FV | SOIC-8 | No supported OOMP component family could be inferred. |
| U3 | ATSAMD21E18A-U | QFN-32_SAMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Micro_SAMD21E)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [samd](../../navigation/board_pattern/mcu_breakout/samd/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/samd/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Qwiic Micro SAMD21 E modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/programming/reset/sparkfun/spar_c822b8/README.md) | S2 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B17 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/programming/debug_port/sparkfun/spar_c822b8/README.md) | [J4 CONN_041.27MM_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · VIN1 input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [sparkfun](../../navigation/functional_block/power_supply/source_selection/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/power_supply/source_selection/sparkfun/spar_c822b8/README.md) | Q1 3.1A/30V/105mΩ (unmatched) · [D1 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B7 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_c822b8/README.md) | [U1 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B16 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_c822b8/README.md) | S1 SWITCH-SPDT-SMD-RIGHT-ANGLE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_c822b8/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/battery/sparkfun/spar_268023/README.md) | J6 JST_2MM_MALE (unmatched) |
| [B11 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/connector/header/sparkfun/spar_c822b8/README.md) | [J3 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B12 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/connector/uart/sparkfun/spar_c822b8/README.md) | [J7 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/connector/usb/sparkfun/spar_c822b8/README.md) | J5 USB_MICRO-B_HALF_PTH_MILL (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/indicator/activity/sparkfun/spar_c822b8/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/indicator/status/power/sparkfun/spar_c822b8/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) · JP1 LED (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATSAMD21E18A-U](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e18au](../../navigation/functional_block/controller/microcontroller/atsamd21e18au/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atsamd21e18au/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/controller/microcontroller/atsamd21e18au/sparkfun/spar_c822b8/README.md) | U3 ATSAMD21E18A-U (unmatched) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c822b8/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [sparkfun](../../navigation/functional_block/configuration/chip_select/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/configuration/chip_select/sparkfun/spar_c822b8/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/memory/flash/sparkfun/spar_c822b8/README.md) | U2 W25Q32FV (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_c822b8](../../navigation/functional_block/test/contact/sparkfun/spar_c822b8/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_c822b8_b19](../../navigation/functional_block/test/contact/sparkfun/spar_c822b8_b19/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_c822b8_b20](../../navigation/functional_block/test/contact/sparkfun/spar_c822b8_b20/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J4 exposes SWD and reset. J7 takes UART, J3 carries DAC, SPI and GPIO, J1/J2 expose I2C. FLASH_CS and the flash data pins are separate from J3. S1 gates VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 125 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B3) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_RIGHT_ANGLE / U3 ATSAMD21E18A-U |
| [J3](oomp_normalized/presentation/functional_blocks.html#B11) | SPI access | Access the synchronous serial bus · Exposes D5, D6, D7, DAC, MISO, MOSI, SCK · connects to U3 ATSAMD21E18A-U |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | UART serial | Connect serial transmit and receive lines · Exposes RX, TX · connects to U3 ATSAMD21E18A-U |
<!-- catalogue-blocks:end -->
