<!-- pattern-examples:start -->
# exp Lo Ra BLE Thing Plus · example_0004

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11dbdf)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="11dbdf modules">](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/README.md#inside-the-board)

Source · sparkfun · 11dbdf · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal/example/example_0082/README.md) |
| [Diplexer](../../../../navigation/functional_block/rf/diplexer/README.md) | U6 · DPX202700DT-4162A1 | [B2](../../../functional_block_rf_diplexer/example/example_0001/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831<br>Local bypass C3 | [B3](../../../functional_block_battery_charger_mcp73831/example/example_0039/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J6 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0021/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × Yellow · BLUE + 1 more | [B5](../../../functional_block_indicator_activity/example/example_0433/README.md), [B6](../../../functional_block_indicator_activity/example/example_0372/README.md), [B8](../../../functional_block_indicator_activity/example/example_0434/README.md), [B9](../../../functional_block_indicator_activity/example/example_0374/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B7](../../../functional_block_indicator_status_power/example/example_0362/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C4 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0076/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 1nF | [B11](../../../functional_block_analog_capacitor/example/example_0803/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0804/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0802/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3A/10V/280mV | [B14](../../../functional_block_analog_diode/example/example_0345/README.md), [B15](../../../functional_block_analog_diode/example/example_0425/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1k · 10k + 1 more | [B16](../../../functional_block_analog_rail_bias/example/example_1667/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1424/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1553/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1554/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/nm180100/README.md) | U3 · NM180100 | [B20](../../../functional_block_communication_radio_nm180100/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U4 · CH340E_MSOP10<br>Local bypass C11 (inferred) · Local bypass C12 (inferred) | [B21](../../../functional_block_communication_usb_uart_ch340/example/example_0008/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_0956/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1191/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK | [B22](../../../functional_block_configuration_strap/example/example_0494/README.md), [B23](../../../functional_block_configuration_strap/example/example_0495/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 · 2 pads · 2 mm | [B24](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 12 pads · 2.54 mm · 16 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_1580/README.md), [B26](../../../functional_block_connector_header/example/example_1581/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J2 · 2 × 5 · 1.27 mm | [B27](../../../functional_block_connector_header_swd/example/example_0014/README.md) |
| [U fl](../../../../navigation/functional_block/connector/rf/u_fl/README.md) | J8 · U.FL | [B28](../../../functional_block_connector_rf_u_fl/example/example_0006/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB Female Type C Connector | [B29](../../../functional_block_connector_usb/example/example_0194/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · USER | [B30](../../../functional_block_input_switch/example/example_0490/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 1.0uF · 0.1uF + 1 more | [B31](../../../functional_block_power_supply_bypass/example/example_0956/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1190/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_1190/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1020/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B37](../../../functional_block_programming_reset/example/example_0107/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R11 · 100k | [B38](../../../functional_block_programming_reset_bias/example/example_0082/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 6 × TEST-POINTTP_15TH_THRU | [B39](../../../functional_block_test_contact/example/example_0547/README.md), [B40](../../../functional_block_test_contact/example/example_0601/README.md), [B41](../../../functional_block_test_contact/example/example_0602/README.md), [B42](../../../functional_block_test_contact/example/example_0603/README.md), [B43](../../../functional_block_test_contact/example/example_0604/README.md), [B44](../../../functional_block_test_contact/example/example_0548/README.md) |
<!-- pattern-examples:end -->
