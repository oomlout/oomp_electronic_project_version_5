# Hardware/SparkFun_MicroMod_Input_and_Display_Carrier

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

OOMP matched **29 of 53 eligible references (54.7%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 93 other references. The PCB contains 107 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C6, C7, C12 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C13 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R9, R10 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R13 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_1206_10_ohm`](https://oom.lt/electronic_resistor_1206_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_u_dfn_8_diodes_incorporated_ap7361c_33fge_7`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_u_dfn_8_diodes_incorporated_ap7361c_33fge_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3216 | Need 16 V, 10% and tantalum evidence beyond case size and capacitance. |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D4 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D5 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D6 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D7 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D8 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| H5 | STAND-OFF | STAND-OFF-REFLOW-M2.5 | No supported OOMP component family could be inferred. |
| J1 | MICROMOD-2222-C | M.2-CONNECTOR-E | No supported OOMP component family could be inferred. |
| J2 | MICRO-SD | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| J3 | USB-C_Prog | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J5 | 2.4" TFT | FPC05040-17204 | No supported OOMP component family could be inferred. |
| J7 | CORTEX_JTAG_DEBUG | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| LS1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 1.1A/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | BOOT | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S3 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S4 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S6 | Joystick | JOYSTICK_MINI | No supported OOMP component family could be inferred. |
| U2 | ATTINY84 | SO14 | Check microcontroller revision |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Input_and_Display_Carrier)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [example_0023](../board_pattern_display/example/example_0023/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Micro Mod Input and Display Carrier modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0936/README.md) · [SPI](../interface_digital_spi/example/example_0404/README.md) · [UART](../interface_digital_uart/example/example_0478/README.md) · [USB data](../interface_digital_usb/example/example_0333/README.md) · [SWD](../interface_programming_swd/example/example_0144/README.md) |
| [Form factor](../form_factor/README.md) | [MicroMod carrier](../form_factor_micromod_carrier/example/example_0012/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0224/README.md) · [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0061/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0440/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0251/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0763/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0845/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0532/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0838/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0751/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0331/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0299/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Buzzer](#circuit-1) | [Backlight](#circuit-2) | [Addressable LED](#circuit-3) | [Linear regulator](#circuit-4) | [I²C · JST](#circuit-5) | [Pullups · I²C](#circuit-6) | [Indicator](#circuit-7) | [Microcontroller](#circuit-8) | [Panel](#circuit-9) | [Rail bias](#circuit-10) | [Strap](#circuit-11) | [Electrical standoff](#circuit-12) | [Power and data header](#circuit-13) | [SWD header](#circuit-14) | [Micromod](#circuit-15) | [USB](#circuit-16) | [Switch](#circuit-17) | [Removable](#circuit-18) | [3.3V rail bypass](#circuit-19) | [Boot](#circuit-20) | [Reset](#circuit-21) | [Reset bias](#circuit-22) | [Test points](#circuit-23) | [Overcurrent](#circuit-24) | [Test contacts](#circuit-25)

<a name="circuit-1"></a>
### Buzzer · LS1 · Buzzer

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buzzer · LS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0023](../functional_block_audio_buzzer/example/example_0023/README.md) | LS1 Buzzer (unmatched) · Q2 600mA/40V (unmatched) · [R13 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Backlight · Q1 · 1.1A/600mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [backlight](../../navigation/functional_block/display/backlight/README.md) / [example_0015](../functional_block_display_backlight/example/example_0015/README.md) | Q1 1.1A/600mΩ (unmatched) · [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R12 10](https://oom.lt/electronic_resistor_1206_10_ohm) |

<a name="circuit-3"></a>
### Addressable LED · D3 · APA102-5050

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Addressable LED · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0175](../functional_block_indicator_addressable_led/example/example_0175/README.md) | D3 APA102-5050 (unmatched) · D4 APA102-5050 (unmatched) · D5 APA102-5050 (unmatched) · D6 APA102-5050 (unmatched) · D7 APA102-5050 (unmatched) · D8 APA102-5050 (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U5 · AP7361C-33FGE

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7361c](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_ap7361c/example/example_0003/README.md)<br>↳ Input bypass · C1 0.1uF · VIN to GND<br>↳ Input bypass · C13 0.22uF · VIN to GND (inferred, 3.39 mm)<br>↳ Input bypass · C2 10uF · VIN to GND | [U5 AP7361C-33FGE](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_u_dfn_8_diodes_incorporated_ap7361c_33fge_7) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · D1 3.3V (unmatched) · MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) · UNK3V3_EN0 JUMPER-SMT_2_NO_SILK (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) (candidate) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Local bypass for U5 (inferred) · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0963](../functional_block_power_supply_bypass/example/example_0963/README.md) | [C13 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-5"></a>
### I²C · JST · J6 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C · JST · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0020](../functional_block_connector_i2c_qwiic/example/example_0020/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J6 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-6"></a>
### Pullups · I²C · R7 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pullups · I²C · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0324](../functional_block_communication_i2c_pullups/example/example_0324/README.md) | [R7 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R8 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-7"></a>
### Indicator · D2 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0345](../functional_block_indicator_status_power/example/example_0345/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-8"></a>
### Microcontroller · U2 · ATTINY84

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [example_0011](../functional_block_controller_microcontroller_attiny84/example/example_0011/README.md)<br>↳ Local bypass · C12 0.1uF · 3.3V to GND (inferred, 2.73 mm) | [U2 ATTINY84](https://oom.lt/electronic_ic_microcontroller_avr_8_bit_soic_14_microchip_attiny84a_ssu) (candidate) |
| [B25 · Local bypass for U2 (inferred) · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Panel · J5 · 2.4" TFT

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Panel · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [tft](../../navigation/functional_block/display/panel/tft/README.md) / [example_0008](../functional_block_display_panel_tft/example/example_0008/README.md) | J5 2.4" TFT (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Rail bias · 3 × 100k · 2 × 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2001](../functional_block_analog_rail_bias/example/example_2001/README.md) | [R10 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2002](../functional_block_analog_rail_bias/example/example_2002/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B12 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2003](../functional_block_analog_rail_bias/example/example_2003/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B13 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2004](../functional_block_analog_rail_bias/example/example_2004/README.md) | [R1 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B14 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2005](../functional_block_analog_rail_bias/example/example_2005/README.md) | [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-11"></a>
### Strap · BYP0 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Strap · BYP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0556](../functional_block_configuration_strap/example/example_0556/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-12"></a>
### Electrical standoff · H5 · STAND-OFF

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Electrical standoff · H5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0029](../functional_block_connector_electrical_standoff/example/example_0029/README.md) | H5 STAND-OFF (unmatched) |

<a name="circuit-13"></a>
### Power and data header · J8 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power and data header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2855](../functional_block_connector_header/example/example_2855/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J8 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-14"></a>
### SWD header · J7 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · SWD header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [swd](../../navigation/functional_block/connector/header/swd/README.md) / [example_0045](../functional_block_connector_header_swd/example/example_0045/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/swd/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J7 CORTEX_JTAG_DEBUG (unmatched) |

<a name="circuit-15"></a>
### Micromod · J1 · MICROMOD-2222-C

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Micromod · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [example_0007](../functional_block_connector_micromod/example/example_0007/README.md) | J1 MICROMOD-2222-C (unmatched) |

<a name="circuit-16"></a>
### USB · J3 · USB-C_Prog

| Circuit and taxonomy | Components |
|---|---|
| [B20 · USB · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0374](../functional_block_connector_usb/example/example_0374/README.md) | J3 USB-C_Prog (unmatched) |

<a name="circuit-17"></a>
### Switch · 2 × MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · Joystick

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch · S6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0593](../functional_block_input_switch/example/example_0593/README.md) | S6 Joystick (unmatched) |
| [B22 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0594](../functional_block_input_switch/example/example_0594/README.md) | S3 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B23 · Switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0595](../functional_block_input_switch/example/example_0595/README.md) | S4 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

<a name="circuit-18"></a>
### Removable · J2 · MICRO-SD

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Removable · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0104](../functional_block_memory_removable/example/example_0104/README.md) | J2 MICRO-SD (unmatched) |

<a name="circuit-19"></a>
### 3.3V rail bypass · 0.1uF · 0.22uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1330](../functional_block_power_supply_bypass/example/example_1330/README.md) | [C5 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-20"></a>
### Boot · S2 · BOOT

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Boot · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0027](../functional_block_programming_boot/example/example_0027/README.md) | S2 BOOT (unmatched) |

<a name="circuit-21"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0189](../functional_block_programming_reset/example/example_0189/README.md) | S1 Reset (unmatched) |

<a name="circuit-22"></a>
### Reset bias · R3 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0169](../functional_block_programming_reset_bias/example/example_0169/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-23"></a>
### Test points · J4 · AVR_SPI_PROG_3X2TESTPOINTS

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Test points · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [test_points](../../navigation/functional_block/programming/test_points/README.md) / [example_0004](../functional_block_programming_test_points/example/example_0004/README.md) | J4 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

<a name="circuit-24"></a>
### Overcurrent · F2 · 6V/2A

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Overcurrent · F2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0023](../functional_block_protection_overcurrent/example/example_0023/README.md) | F2 6V/2A (unmatched) |

<a name="circuit-25"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1131](../functional_block_test_contact/example/example_1131/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3 shield lands have no original signal. J1 M.2 connects SPI to J2/J5. U2 ATTINY84 reads buttons and shares SCL/SDA with the J4 programming pads. BYP can bridge F2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 296 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B17) | Host signals | RX1/TX1, A0/A1 and CAN-RX/TX reach J1 with V_USB, 3.3V and ground. CAN pins are logic, without a transceiver. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | SWD programming | Access MicroMod J1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D3](oomp_normalized/presentation/functional_blocks.html#B3) → [D4](oomp_normalized/presentation/functional_blocks.html#B3) → [D5](oomp_normalized/presentation/functional_blocks.html#B3) → [D6](oomp_normalized/presentation/functional_blocks.html#B3) → [D7](oomp_normalized/presentation/functional_blocks.html#B3) → [D8](oomp_normalized/presentation/functional_blocks.html#B3)

Input side · J1.42

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
