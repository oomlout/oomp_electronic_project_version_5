<!-- pattern-examples:start -->
# Qwiic GPS RTK2 ublox ZED-F9P · example_0017

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6f2213)

[<img src="../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6f2213 modules">](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/README.md#inside-the-board)

Source · sparkfun · 6f2213 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0271/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0100/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0111/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B4](../../../functional_block_indicator_activity/example/example_0678/README.md), [B5](../../../functional_block_indicator_activity/example/example_0679/README.md), [B7](../../../functional_block_indicator_activity/example/example_0607/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0362/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C6 · Output bypass C2 · Output bypass C4 · Output bypass C5 · Output bypass C7 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0101/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 47pF | [B9](../../../functional_block_analog_capacitor/example/example_1187/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1188/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 0.5A/40V/420mV | [B11](../../../functional_block_analog_diode/example/example_0481/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R15 · 100k | [B12](../../../functional_block_analog_rail_bias/example/example_0894/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 12 × 33 · 2 × 27 + 1 more | [B13](../../../functional_block_analog_resistor/example/example_0902/README.md), [B14](../../../functional_block_analog_resistor/example/example_0833/README.md), [B15](../../../functional_block_analog_resistor/example/example_0834/README.md), [B16](../../../functional_block_analog_resistor/example/example_0835/README.md), [B17](../../../functional_block_analog_resistor/example/example_0836/README.md), [B18](../../../functional_block_analog_resistor/example/example_0484/README.md), [B19](../../../functional_block_analog_resistor/example/example_0837/README.md), [B20](../../../functional_block_analog_resistor/example/example_0838/README.md), [B21](../../../functional_block_analog_resistor/example/example_0839/README.md), [B22](../../../functional_block_analog_resistor/example/example_0840/README.md), [B23](../../../functional_block_analog_resistor/example/example_0841/README.md), [B24](../../../functional_block_analog_resistor/example/example_0842/README.md), [B25](../../../functional_block_analog_resistor/example/example_0485/README.md), [B26](../../../functional_block_analog_resistor/example/example_0486/README.md), [B27](../../../functional_block_analog_resistor/example/example_0487/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · 6.8MM_COIN_CELL | [B28](../../../functional_block_battery_coin_cell/example/example_0026/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U3 · ZED-F9P | [B29](../../../functional_block_communication_gnss/example/example_0012/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-SMT_2_NO_SILK | [B30](../../../functional_block_configuration_strap/example/example_0735/README.md), [B31](../../../functional_block_configuration_strap/example/example_0496/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | 2 × SMA | [B32](../../../functional_block_connector_coax/example/example_0013/README.md), [B33](../../../functional_block_connector_coax/example/example_0014/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J6 · 6 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_2063/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J1 · 6 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_2064/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | FB1 · 120NH | [B36](../../../functional_block_power_supply_inductor/example/example_0060/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R19 · 33 | [B37](../../../functional_block_programming_reset_bias/example/example_0121/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D6 · PRTR5V0U2F | [B38](../../../functional_block_protection_transient_suppression/example/example_0058/README.md) |
<!-- pattern-examples:end -->
