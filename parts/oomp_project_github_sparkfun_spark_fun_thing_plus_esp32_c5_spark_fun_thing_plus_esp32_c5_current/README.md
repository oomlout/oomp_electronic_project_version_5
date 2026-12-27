# Hardware/SparkFun_Thing_Plus_ESP32_C5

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

OOMP matched **37 of 47 eligible references (78.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 148 other references. The PCB contains 133 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8, C10 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5, C6, C7, C9 | 7 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so`](https://oom.lt/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J2 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J4 | 1 | [`electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit`](https://oom.lt/electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R5, R6, R13, R14 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R11, R12 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2, U4 | 2 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | WS2812B | SparkFun-LED:WS2812_2020 | Component family was inferred, but package size was not. |
| J3 | JST_2mm | SparkFun-Connector:JST_1x02_P2.0mm_Horizontal_SMD | Component family was inferred, but package size was not. |
| JP2 | MEAS | SparkFun-Jumper:Jumper_2_PTH_SMD_Combo-NC | No supported OOMP component family could be inferred. |
| SW1 | SMD_4.6x2.8mm_h2.5mm | SparkFun-Switch:Push_SMD_4.6x2.8mm_h2.5mm | No supported OOMP component family could be inferred. |
| SW2 | SMD_4.6x2.8mm_h2.5mm | SparkFun-Switch:Push_SMD_4.6x2.8mm_h2.5mm | No supported OOMP component family could be inferred. |
| U1 | ESP32-C5-WROOM-1 | SparkFun-RF:ESP32-C5-WROOM-1-NARROW | No supported OOMP component family could be inferred. |
| U3 | ThingPlus | SparkFun-Board:ThingPlus_With_Connectors | No supported OOMP component family could be inferred. |
| U5 | MCP73831 | SparkFun-Semiconductor-Standard:SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | MAX17048 | SparkFun-Semiconductor-Standard:DFN-8_2x2mm_P0.5mm_EP1.2x0.8mm | No supported OOMP component family could be inferred. |
| U7 | LM66200 | SparkFun-Semiconductor-Standard:SOT-583-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Thing_Plus_ESP32-C5)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [esp32](../../navigation/board_pattern/mcu_breakout/esp32/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/esp32/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Thing Plus - ESP32-C5 modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Lighting](#lighting-blocks) | [Memory](#memory-blocks) | [Protection](#protection-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB configuration](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/connector/usb/sparkfun/spar_69d444/README.md) | [J2 USB_C_Receptacle](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) · [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_69d444/README.md) | [J1 Qwiic_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) |
| [B33 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/connector/battery/sparkfun/spar_69d444/README.md) | J3 JST_2mm (unmatched) |
| [B34 · Thing plus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [thing_plus](../../navigation/functional_block/connector/header/thing_plus/README.md) / [sparkfun](../../navigation/functional_block/connector/header/thing_plus/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/connector/header/thing_plus/sparkfun/spar_69d444/README.md) | U3 ThingPlus (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/battery/charger/sparkfun/spar_69d444/README.md) | U5 MCP73831 (unmatched) · [R12 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B22 · Fuel gauge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [fuel_gauge](../../navigation/functional_block/battery/fuel_gauge/README.md) / [sparkfun](../../navigation/functional_block/battery/fuel_gauge/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/battery/fuel_gauge/sparkfun/spar_69d444/README.md) | U6 MAX17048 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/indicator/status/power/sparkfun/spar_69d444/README.md) | [D4 Red](https://oom.lt/electronic_led_0603_red) · [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP4 SYS (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_69d444_b5](../../navigation/functional_block/indicator/status/power/sparkfun/spar_69d444_b5/README.md) | [D5 Red](https://oom.lt/electronic_led_0603_red) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP5 PER (unmatched) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/indicator/activity/sparkfun/spar_69d444/README.md) | [D6 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R11 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP8 CHG (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ESP32-C5-WROOM-1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/esp32/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/controller/microcontroller/esp32/sparkfun/spar_69d444/README.md) | U1 ESP32-C5-WROOM-1 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · RT9080-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/spar_69d444/README.md) | [U2 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C3 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B9 · RT9080-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/README.md) / [spar_69d444_b9](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/spar_69d444_b9/README.md) | [U4 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C4 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C5 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B39 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_382cdb](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_382cdb/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B40 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_69d444/README.md) | [C6 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B41 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_69d444_b41](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_69d444_b41/README.md) | [C9 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/analog/capacitor/sparkfun/spar_69d444/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_69d444_b11](../../navigation/functional_block/analog/capacitor/sparkfun/spar_69d444_b11/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_69d444_b12](../../navigation/functional_block/analog/capacitor/sparkfun/spar_69d444_b12/README.md) | [C7 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B13 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/analog/diode/sparkfun/spar_69d444/README.md) | [D1 DT1042-04SO](https://oom.lt/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_69d444/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_69d444_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_69d444_b15/README.md) | [R13 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_69d444_b16](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_69d444_b16/README.md) | [R14 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_69d444_b17](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_69d444_b17/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_69d444_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_69d444_b18/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_69d444_b19](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_69d444_b19/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/analog/resistor/sparkfun/spar_69d444/README.md) | [R10 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_69d444_b21](../../navigation/functional_block/analog/resistor/sparkfun/spar_69d444_b21/README.md) | [R9 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444/README.md) | JP11 DO (unmatched) |
| [B24 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b24](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b24/README.md) | JP6 I2C (unmatched) |
| [B25 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b25](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b25/README.md) | JP3 LP (unmatched) |
| [B26 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b26](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b26/README.md) | JP2 MEAS (unmatched) |
| [B27 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b27](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b27/README.md) | JP7 QPOW (unmatched) |
| [B28 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b28](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b28/README.md) | JP12 RGB (unmatched) |
| [B29 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b29](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b29/README.md) | JP10 SD_DET (unmatched) |
| [B30 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b30](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b30/README.md) | JP1 SHLD (unmatched) |
| [B31 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b31](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b31/README.md) | JP13 ST (unmatched) |
| [B32 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_69d444_b32](../../navigation/functional_block/configuration/strap/sparkfun/spar_69d444_b32/README.md) | JP9 ~{ALRT} (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/input/switch/sparkfun/spar_69d444/README.md) | SW1 SMD_4.6x2.8mm_h2.5mm (unmatched) |
| [B36 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_69d444_b36](../../navigation/functional_block/input/switch/sparkfun/spar_69d444_b36/README.md) | SW2 SMD_4.6x2.8mm_h2.5mm (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [sparkfun](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/lighting/addressable_led/ws2812/sparkfun/spar_69d444/README.md) | D2 WS2812B (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/memory/removable/sparkfun/spar_69d444/README.md) | [J4 microSD_Friction](https://oom.lt/electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [polarity](../../navigation/functional_block/protection/polarity/README.md) / [sparkfun](../../navigation/functional_block/protection/polarity/sparkfun/README.md) / [spar_69d444](../../navigation/functional_block/protection/polarity/sparkfun/spar_69d444/README.md) | U7 LM66200 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IO8 to IO10 share J4. JP10 can join card detect. JP6 and JP7 set the Qwiic supply path. Check JP11 for LED_DO.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

42 blocks · 220 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B34) | Thing Plus I/O | IO23 and IO24 carry SDA and SCL. IO11 and IO12 carry UART. J4 shares PICO, POCI and SCK. Check JP11. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D2](oomp_normalized/presentation/functional_blocks.html#B37)

Input side · JP12.1

Output side · JP11.1
<!-- catalogue-blocks:end -->
