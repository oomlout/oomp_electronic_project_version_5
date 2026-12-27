# Hardware/Qwiic_Pocket_Dev_ESP32_C6

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

OOMP matched **29 of 38 eligible references (76.3%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 97 other references. The PCB contains 96 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| R1, R9, R10 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4 | 3 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8, R11, R12 | 4 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13, R14 | 2 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| D3 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J1 | USB Female Type C Connector | USB-C-16P_4LAYER-PADS | Component family was inferred, but package size was not. |
| J5 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| RESET0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | ESP32-C6-MINI-1 | ESP32-C6-MINI-1 | No supported OOMP component family could be inferred. |
| U2 | RT9080-33GJ5 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Pocket_Dev_Board_ESP32_C6)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wifi](../../navigation/board_pattern/mcu_breakout/wifi/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wifi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Pocket Dev ESP32 C6 modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Test](#test-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-C CC bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/spar_341865/README.md) | [R6 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B9 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_341865/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R4 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LiPo charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_341865/README.md) | U3 MCP73831 (unmatched) · [R10 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B4 · Battery divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [voltage_sense](../../navigation/functional_block/battery/voltage_sense/README.md) / [sparkfun](../../navigation/functional_block/battery/voltage_sense/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/battery/voltage_sense/sparkfun/spar_341865/README.md) | [R13 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) · [R14 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/indicator/activity/sparkfun/spar_341865/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · CHG0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_341865_b10](../../navigation/functional_block/indicator/activity/sparkfun/spar_341865_b10/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R2 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B11 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/indicator/status/power/sparkfun/spar_341865/README.md) | [D1 LED-RED_0603-KB](https://oom.lt/electronic_led_0603_red) · [R1 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Boot switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/programming/boot/sparkfun/spar_341865/README.md) | BOOT0 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) · C6 DNP (unmatched) |
| [B6 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/programming/reset/sparkfun/spar_341865/README.md) | RESET0 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) · [R11 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Regulator input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [sparkfun](../../navigation/functional_block/power_supply/source_selection/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/power_supply/source_selection/sparkfun/spar_341865/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) · [D3 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B13 · RT9080-33GJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/spar_341865/README.md) | U2 RT9080-33GJ5 (unmatched) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_341865/README.md) | [C3 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_341865_b23](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_341865_b23/README.md) | [C4 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_341865/README.md) | [J4 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B18 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/battery/sparkfun/spar_268023/README.md) | J5 JST_2MM_MALE (unmatched) |
| [B19 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/connector/header/sparkfun/spar_341865/README.md) | [J2 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B20 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_341865_b20](../../navigation/functional_block/connector/header/sparkfun/spar_341865_b20/README.md) | [J3 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B21 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/connector/usb/sparkfun/spar_341865/README.md) | [J1 USB Female Type C Connector](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · ESP32-C6-MINI-1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/esp32/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/controller/microcontroller/esp32/sparkfun/spar_341865/README.md) | U1 ESP32-C6-MINI-1 (unmatched) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_341865/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Enable bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable_bias/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/configuration/enable_bias/sparkfun/spar_341865/README.md) | [R8 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B16 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/pullup/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/configuration/pullup/sparkfun/spar_341865/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/configuration/strap/sparkfun/spar_341865/README.md) | SHLD0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_341865](../../navigation/functional_block/test/contact/sparkfun/spar_341865/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_341865_b25](../../navigation/functional_block/test/contact/sparkfun/spar_341865_b25/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_341865_b26](../../navigation/functional_block/test/contact/sparkfun/spar_341865_b26/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_4fd133_b16](../../navigation/functional_block/test/contact/sparkfun/spar_4fd133_b16/README.md) | TP4 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J3 expose GPIO, TX, RX and supply rails. J4 reaches IO6 and IO7. IO12 and IO13 carry USB. TP3 and TP4 expose boot and EN. IO8 has a separate pull-up.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 169 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | Connect external digital inputs or outputs · Exposes 3.3V, GND, IO2, IO3, IO4, IO5 · connects to U1 ESP32-C6-MINI-1 |
| [J3](oomp_normalized/presentation/functional_blocks.html#B20) | UART serial | Connect serial transmit and receive lines · Exposes IO16/TX, IO17/RX, IO18, IO19, V_BATT, V_USB · connects to U1 ESP32-C6-MINI-1 |
<!-- catalogue-blocks:end -->
