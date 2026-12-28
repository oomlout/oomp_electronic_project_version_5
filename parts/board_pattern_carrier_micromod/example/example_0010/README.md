<!-- pattern-examples:start -->
# Machine Learning MM Carrier · example_0010

[board_pattern_carrier_micromod](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c)

[<img src="../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c7b93c modules">](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md#inside-the-board)

Source · sparkfun · c7b93c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0345/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0304/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | RED · Yellow | [B4](../../../functional_block_indicator_status_power/example/example_0324/README.md), [B5](../../../functional_block_indicator_status_power/example/example_0325/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · AP7361C-33FGE<br>Input bypass C1 · Input bypass C13 · Input bypass C2 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0106/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U3 · AP2127K-1.8V<br>Input bypass C22 · Output bypass C23 | [B7](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0033/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis2dh12/README.md) | U4 · LIS2DH12<br>Local bypass C29 · Local bypass C30 · Local bypass C31 | [B8](../../../functional_block_sensor_motion_lis2dh12/example/example_0003/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3.3V · 3A/10V/280mV + 1 more | [B9](../../../functional_block_analog_diode/example/example_0552/README.md), [B10](../../../functional_block_analog_diode/example/example_0553/README.md), [B11](../../../functional_block_analog_diode/example/example_0554/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 10k + 1 more | [B12](../../../functional_block_analog_rail_bias/example/example_1855/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1856/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1055/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R8 · 3.3k | [B15](../../../functional_block_analog_resistor/example/example_1152/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | ICS-43434 · SPH0641LM4H-1 | [B16](../../../functional_block_audio_microphone/example/example_0031/README.md), [B17](../../../functional_block_audio_microphone/example/example_0032/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT1 · ML414H | [B18](../../../functional_block_battery_backup/example/example_0024/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × JUMPER-SMT_2_NO_SILK · JUMPER-COMBO_2_NC_TRACE + 1 more | [B19](../../../functional_block_configuration_strap/example/example_0953/README.md), [B20](../../../functional_block_configuration_strap/example/example_0954/README.md), [B21](../../../functional_block_configuration_strap/example/example_0556/README.md), [B22](../../../functional_block_configuration_strap/example/example_0955/README.md), [B23](../../../functional_block_configuration_strap/example/example_0956/README.md) |
| [Camera](../../../../navigation/functional_block/connector/camera/README.md) | J7 · CAMERA-HIMAXFACEUP | [B24](../../../functional_block_connector_camera/example/example_0006/README.md) |
| [Electrical standoff](../../../../navigation/functional_block/connector/electrical_standoff/README.md) | H5 · STAND-OFF-REFLOW2.5MM_TALL | [B25](../../../functional_block_connector_electrical_standoff/example/example_0016/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J9 · 1 pads | [B26](../../../functional_block_connector_header/example/example_2658/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J10 · 6 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_2659/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J8 · 6 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_2660/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J5 · 5 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_2661/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J6 · 3 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2662/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J2 · 2 × 5 · 1.27 mm | [B31](../../../functional_block_connector_header_swd/example/example_0038/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/socket/micromod/README.md) | J4 · MICROMOD-2222-C | [B32](../../../functional_block_connector_socket_micromod/example/example_0010/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BOOT | [B33](../../../functional_block_input_switch/example/example_0455/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J11 · microSD | [B34](../../../functional_block_memory_removable/example/example_0095/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 0.22uF + 1 more | [B35](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1330/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1190/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B39](../../../functional_block_programming_reset/example/example_0126/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B40](../../../functional_block_protection_overcurrent/example/example_0023/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP7 · TEST-POINT3X5 | [B41](../../../functional_block_test_contact/example/example_0586/README.md) |
<!-- pattern-examples:end -->
