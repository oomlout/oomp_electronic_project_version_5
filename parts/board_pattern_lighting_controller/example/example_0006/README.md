<!-- pattern-examples:start -->
# Spectacle LED Control Board · example_0006

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b)

[<img src="../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d4099b modules">](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md#inside-the-board)

Source · sparkfun · d4099b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · SWITCH_SPST_4_PINRECT | [B1](../../../functional_block_programming_reset/example/example_0203/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 4.7K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0121/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0277/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D3 · RED | [B4](../../../functional_block_indicator_activity/example/example_0693/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) | U1 · CY8C4245LQI-483<br>Local bypass C2 · Local bypass C3 · Local bypass C4 | [B5](../../../functional_block_controller_microcontroller_cy8c4245/example/example_0004/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Output bypass C1 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0141/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D5 · BAT20J | [B7](../../../functional_block_analog_diode/example/example_0577/README.md) |
| [Switch](../../../../navigation/functional_block/analog/switch/sn74lvc1g66/README.md) | 2 × SN74LVC1G66<br>Local bypass C9 (inferred) · Local bypass C10 (inferred) | [B8](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0003/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_1217/README.md), [B9](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0004/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_1217/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | 2 × AUDIO_JACK_TRRSSMD_RA | [B10](../../../functional_block_connector_contact/example/example_0335/README.md), [B11](../../../functional_block_connector_contact/example/example_0344/README.md) |
| [Power and data · JST](../../../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | 3 × 3 pads · 2 mm | [B12](../../../functional_block_connector_header/example/example_2711/README.md), [B13](../../../functional_block_connector_header/example/example_2712/README.md), [B14](../../../functional_block_connector_header/example/example_2713/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J2 · 5 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_2332/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J9 · 6 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_2333/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB-MICROB | [B17](../../../functional_block_connector_usb/example/example_0359/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW2 · SWITCH_SPST_4_PINRECT | [B18](../../../functional_block_input_switch/example/example_0600/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 2.2uF | [B20](../../../functional_block_power_supply_bypass/example/example_1217/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_1354/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × PESD1CAN | [B23](../../../functional_block_protection_transient_suppression/example/example_0066/README.md), [B24](../../../functional_block_protection_transient_suppression/example/example_0065/README.md) |
<!-- pattern-examples:end -->
