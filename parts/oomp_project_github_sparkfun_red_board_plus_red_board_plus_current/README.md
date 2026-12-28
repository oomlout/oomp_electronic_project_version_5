# Hardware/RedBoard_Plus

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

OOMP matched **32 of 54 eligible references (59.3%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 188 other references. The PCB contains 179 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C8, C10, C12, C18 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9 | 2 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C17 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, LED2 | 2 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12, R16 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R11, R13 | 4 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_715_ohm`](https://oom.lt/electronic_resistor_0603_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y2 | 1 | [`electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf`](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 1A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| IC3 | LM1117 | SOT223 | No supported OOMP component family could be inferred. |
| J2 | ISP | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| J3 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| J5 | USB Female Type C Connector | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| JP2 | CONN_10SMD_COMBO-FEMALE | 1X10_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP10 | CONN_08SMD-COMBO-FEMALE | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP11 | JP11 | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP13 | CONN_06SMD-STRAIGHT-COMBO-FEMALE | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 310mA/60V/1.6Ω | SOT323 | Component family was inferred, but package size was not. |
| Q3 | 310mA/60V/1.6Ω | SOT323 | Component family was inferred, but package size was not. |
| S1 | Tall Switch | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | SWITCH-DPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | CH340G | SO016 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard_Plus)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [arduino](../../navigation/board_pattern/mcu_breakout/arduino/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/arduino/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Red Board Plus modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Level translation](#level-translation-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0177](../functional_block_connector_i2c_qwiic/example/example_0177/README.md) | [J4 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0434](../functional_block_connector_contact/example/example_0434/README.md) | JP14 USB_SOLDER_PADS (unmatched) |
| [B34 · AVR programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2151](../functional_block_connector_header/example/example_2151/README.md) | J2 ISP (unmatched) |
| [B35 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0017](../functional_block_connector_header_arduino/example/example_0017/README.md) | JP13 CONN_06SMD-STRAIGHT-COMBO-FEMALE (unmatched) |
| [B36 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0018](../functional_block_connector_header_arduino/example/example_0018/README.md) | JP10 CONN_08SMD-COMBO-FEMALE (unmatched) |
| [B37 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0019](../functional_block_connector_header_arduino/example/example_0019/README.md) | JP2 CONN_10SMD_COMBO-FEMALE (unmatched) |
| [B38 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0020](../functional_block_connector_header_arduino/example/example_0020/README.md) | J1 DNP (unmatched) |
| [B39 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0021](../functional_block_connector_header_arduino/example/example_0021/README.md) | JP12 DNP (unmatched) |
| [B40 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0022](../functional_block_connector_header_arduino/example/example_0022/README.md) | JP15 DNP (unmatched) |
| [B41 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0023](../functional_block_connector_header_arduino/example/example_0023/README.md) | JP18 DNP (unmatched) |
| [B42 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0024](../functional_block_connector_header_arduino/example/example_0024/README.md) | JP19 DNP (unmatched) |
| [B43 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0025](../functional_block_connector_header_arduino/example/example_0025/README.md) | JP11 JP11 (unmatched) |
| [B44 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [example_0012](../functional_block_connector_power_barrel/example/example_0012/README.md) | J3 5.5x2.1mm Barrel (unmatched) |
| [B45 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0280](../functional_block_connector_usb/example/example_0280/README.md) | [J5 USB Female Type C Connector](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0639](../functional_block_indicator_activity/example/example_0639/README.md) | [LED1 Blue](https://oom.lt/electronic_led_1206_blue) · [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0640](../functional_block_indicator_activity/example/example_0640/README.md) | [D2 GREEN](https://oom.lt/electronic_led_1206_green) · [R16 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0260](../functional_block_indicator_status_power/example/example_0260/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_1206_green) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0641](../functional_block_indicator_activity/example/example_0641/README.md) | [D3 YELLOW](https://oom.lt/electronic_led_1206_yellow) · [R12 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0089](../functional_block_level_translation_mosfet_bus_channel/example/example_0089/README.md) | Q2 310mA/60V/1.6Ω (unmatched) · [R11 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B7 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0090](../functional_block_level_translation_mosfet_bus_channel/example/example_0090/README.md) | Q3 310mA/60V/1.6Ω (unmatched) · [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · ATMEGA328P_TQFP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0029](../functional_block_controller_microcontroller_atmega328/example/example_0029/README.md) | U4 ATMEGA328P_TQFP (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · LM1117](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0082](../functional_block_power_supply_linear_regulator/example/example_0082/README.md) | IC3 LM1117 (unmatched) |
| [B10 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0105](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0105/README.md) | [U3 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C16 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B48 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1402](../functional_block_power_supply_bypass/example/example_1402/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B49 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1213](../functional_block_power_supply_bypass/example/example_1213/README.md) | [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B50 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1421](../functional_block_power_supply_bypass/example/example_1421/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B51 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1406](../functional_block_power_supply_bypass/example/example_1406/README.md) | C5 47uF (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1683](../functional_block_analog_capacitor/example/example_1683/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1684](../functional_block_analog_capacitor/example/example_1684/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1227](../functional_block_analog_capacitor/example/example_1227/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1228](../functional_block_analog_capacitor/example/example_1228/README.md) | [C17 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1229](../functional_block_analog_capacitor/example/example_1229/README.md) | [C7 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1230](../functional_block_analog_capacitor/example/example_1230/README.md) | [C9 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1687](../functional_block_analog_capacitor/example/example_1687/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0584](../functional_block_analog_diode/example/example_0584/README.md) | D1 1A/40V/500mV (unmatched) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2030](../functional_block_analog_rail_bias/example/example_2030/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1455](../functional_block_analog_rail_bias/example/example_1455/README.md) | [R13 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1456](../functional_block_analog_rail_bias/example/example_1456/README.md) | [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1457](../functional_block_analog_rail_bias/example/example_1457/README.md) | [R15 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1553](../functional_block_analog_rail_bias/example/example_1553/README.md) | [R7 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1554](../functional_block_analog_rail_bias/example/example_1554/README.md) | [R8 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1458](../functional_block_analog_rail_bias/example/example_1458/README.md) | [R14 715](https://oom.lt/electronic_resistor_0603_715_ohm) |
| [B26 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0248](../functional_block_analog_transistor/example/example_0248/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0129](../functional_block_clock_crystal/example/example_0129/README.md) | [Y2 12MHz](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf) |
| [B28 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0130](../functional_block_clock_crystal/example/example_0130/README.md) | Y1 16MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Ch340](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [example_0022](../functional_block_communication_usb_uart_ch340/example/example_0022/README.md) | U1 CH340G (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0757](../functional_block_configuration_strap/example/example_0757/README.md) | QW1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B31 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0758](../functional_block_configuration_strap/example/example_0758/README.md) | QW2 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B32 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1028](../functional_block_configuration_strap/example/example_1028/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B46 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0698](../functional_block_input_switch/example/example_0698/README.md) | S2 SWITCH-DPDT-SMD-AYZ0202 (unmatched) |
| [B47 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0571](../functional_block_input_switch/example/example_0571/README.md) | S1 Tall Switch (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B52 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0123](../functional_block_programming_reset_bias/example/example_0123/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B53 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0078](../functional_block_protection_overcurrent/example/example_0078/README.md) | F2 6V/2A (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B54 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1119](../functional_block_test_contact/example/example_1119/README.md) | TP1 TP-3x5 (unmatched) |
| [B55 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0777](../functional_block_test_contact/example/example_0777/README.md) | TP2 TP-3x5 (unmatched) |
| [B56 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1135](../functional_block_test_contact/example/example_1135/README.md) | TP3 TP-3x5 (unmatched) |
| [B57 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0778](../functional_block_test_contact/example/example_0778/README.md) | TP4 TP-3x5 (unmatched) |
| [B58 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0779](../functional_block_test_contact/example/example_0779/README.md) | TP5 TP-3x5 (unmatched) |
| [B59 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789ec8&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0780](../functional_block_test_contact/example/example_0780/README.md) | TP6 TP-3x5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and the four mirrored rows are DNP. Q2 and Q3 translate SCL and SDA for J4 through the Qwiic links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

59 blocks · 272 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B34) | AVR programming | CIPO and COPI reach U4 with SCK, reset, ground and VCC. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B35) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B36) | Shield rails | VIN, 5V, 3.3V, reset and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B37) | Upper digital | SCK, CIPO and COPI share the row with digital I/O and A4/SDA and A5/SCL. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B38) | Extra analog | A6 and A7 reach U4. DNP. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B39) | Upper digital | SCK, CIPO and COPI share the row with digital I/O and A4/SDA and A5/SCL. DNP. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B40) | Shield rails | VIN, 5V, 3.3V, reset and ground. DNP. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B41) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. DNP. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B42) | Lower digital | RX-I and TX-O with digital lines 2 to 7. DNP. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B43) | Lower digital | RX-I and TX-O with digital lines 2 to 7. |
<!-- catalogue-blocks:end -->
