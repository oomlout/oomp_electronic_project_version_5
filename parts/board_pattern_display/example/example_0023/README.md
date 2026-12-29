<!-- pattern-examples:start -->
# Spark Fun Micro Mod Input and Display Carrier · example_0023

[board_pattern_display](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9)

[<img src="../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/presentation/module_square.svg" width="540" alt="eaa3a9 modules">](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md#inside-the-board)

Source · sparkfun · eaa3a9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Buzzer](../../../../navigation/functional_block/audio/buzzer/README.md) | LS1 · Buzzer | [B1](../../../functional_block_audio_buzzer/example/example_0023/README.md) |
| [Backlight](../../../../navigation/functional_block/display/backlight/README.md) | Q1 · 1.1A/600mΩ | [B2](../../../functional_block_display_backlight/example/example_0015/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | D3 · APA102-5050 | [B3](../../../functional_block_indicator_addressable_led/example/example_0175/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7361c/README.md) | U5 · AP7361C-33FGE<br>Input bypass C1 · Input bypass C13 (inferred) · Input bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0003/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0963/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J6 · 4 pads · 1 mm | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0020/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 2.2k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0324/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B7](../../../functional_block_indicator_status_power/example/example_0345/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny84/README.md) | U2 · ATTINY84<br>Local bypass C12 (inferred) | [B8](../../../functional_block_controller_microcontroller_attiny84/example/example_0011/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/tft/README.md) | J5 · 2.4" TFT | [B9](../../../functional_block_display_panel_tft/example/example_0008/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100k · 2 × 5.1k | [B10](../../../functional_block_analog_rail_bias/example/example_2001/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_2002/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_2003/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_2004/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_2005/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | BYP0 · JUMPER-SMT_2_NO_SILK | [B15](../../../functional_block_configuration_strap/example/example_0556/README.md) |
| [Electrical standoff](../../../../navigation/functional_block/connector/electrical_standoff/README.md) | H5 · STAND-OFF | [B16](../../../functional_block_connector_electrical_standoff/example/example_0029/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J8 · 9 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_2855/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J7 · 2 × 5 · 1.27 mm | [B18](../../../functional_block_connector_header_swd/example/example_0045/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/micromod/README.md) | J1 · MICROMOD-2222-C | [B19](../../../functional_block_connector_micromod/example/example_0007/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB-C_Prog | [B20](../../../functional_block_connector_usb/example/example_0374/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · Joystick | [B21](../../../functional_block_input_switch/example/example_0593/README.md), [B22](../../../functional_block_input_switch/example/example_0594/README.md), [B23](../../../functional_block_input_switch/example/example_0595/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J2 · MICRO-SD | [B24](../../../functional_block_memory_removable/example/example_0104/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 0.22uF | [B26](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1330/README.md) |
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | S2 · BOOT | [B29](../../../functional_block_programming_boot/example/example_0027/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B30](../../../functional_block_programming_reset/example/example_0189/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 100k | [B31](../../../functional_block_programming_reset_bias/example/example_0169/README.md) |
| [Test points](../../../../navigation/functional_block/programming/test_points/README.md) | J4 · AVR_SPI_PROG_3X2TESTPOINTS | [B32](../../../functional_block_programming_test_points/example/example_0004/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B33](../../../functional_block_protection_overcurrent/example/example_0023/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3 | [B34](../../../functional_block_test_contact/example/example_1131/README.md) |
<!-- pattern-examples:end -->
