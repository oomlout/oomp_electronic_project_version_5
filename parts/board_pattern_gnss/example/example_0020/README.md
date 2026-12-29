<!-- pattern-examples:start -->
# Qwiic GPS RTK ublox NEO M8 P · example_0020

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83f40f)

[<img src="../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/oomp_normalized/presentation/module_square.svg" width="540" alt="83f40f modules">](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/README.md#inside-the-board)

Source · sparkfun · 83f40f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · Qwiic Right Angle | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0115/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0111/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0678/README.md), [B4](../../../functional_block_indicator_activity/example/example_0679/README.md), [B6](../../../functional_block_indicator_activity/example/example_0682/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C6 · Output bypass C4 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0077/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 47pF | [B8](../../../functional_block_analog_capacitor/example/example_1274/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1275/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 0.5A/40V/420mV | [B10](../../../functional_block_analog_diode/example/example_0481/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R15 · 100k | [B11](../../../functional_block_analog_rail_bias/example/example_0894/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 33 · 2 × 27 + 2 more | [B12](../../../functional_block_analog_resistor/example/example_0901/README.md), [B13](../../../functional_block_analog_resistor/example/example_0902/README.md), [B14](../../../functional_block_analog_resistor/example/example_0903/README.md), [B15](../../../functional_block_analog_resistor/example/example_0904/README.md), [B16](../../../functional_block_analog_resistor/example/example_0484/README.md), [B17](../../../functional_block_analog_resistor/example/example_0485/README.md), [B18](../../../functional_block_analog_resistor/example/example_0486/README.md), [B19](../../../functional_block_analog_resistor/example/example_0487/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · 6.8MM_COIN_CELL | [B20](../../../functional_block_battery_coin_cell/example/example_0029/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U1 · NEO-M8P | [B21](../../../functional_block_communication_gnss/example/example_0014/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP4 · JUMPER-SMT_2_NO_SILK | [B22](../../../functional_block_configuration_strap/example/example_0496/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | J13 · U.FL | [B23](../../../functional_block_connector_coax/example/example_0018/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP15 · 6 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_2208/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J6 · USB_MICRO-B_HALF_PTH_MILL | [B25](../../../functional_block_connector_usb/example/example_0290/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B26](../../../functional_block_power_supply_bypass/example/example_0959/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 30Ω/1.8A | [B27](../../../functional_block_power_supply_ferrite/example/example_0141/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D5 · PRTR5V0U2F | [B28](../../../functional_block_protection_transient_suppression/example/example_0025/README.md) |
<!-- pattern-examples:end -->
