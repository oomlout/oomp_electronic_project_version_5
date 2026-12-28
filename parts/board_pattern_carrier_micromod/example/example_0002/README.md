<!-- pattern-examples:start -->
# MM Mikro BUS Carrier · example_0002

[board_pattern_carrier_micromod](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1452b7)

[<img src="../../../oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1452b7 modules">](../../../oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/README.md#inside-the-board)

Source · sparkfun · 1452b7 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_micro_mod_mikro_bus_carrier_board_mm_mikro_bus_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7361c/README.md) | U2 · AP7361C-33FGEUDFN-8<br>Input bypass C13 (inferred) · Output bypass C10 · Output bypass C11 · Output bypass C9 | [B1](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0001/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0963/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B2](../../../functional_block_battery_charger_mcp73831/example/example_0037/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/cc_pulldown/README.md) | R2 · 5.1k | [B3](../../../functional_block_communication_usb_cc_pulldown/example/example_0012/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0051/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0196/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D4 · Yellow | [B6](../../../functional_block_indicator_activity/example/example_0386/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 4.7uF | [B7](../../../functional_block_analog_capacitor/example/example_0813/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0814/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3A/10V/280mV · 3.3V | [B9](../../../functional_block_analog_diode/example/example_0344/README.md), [B10](../../../functional_block_analog_diode/example/example_0345/README.md), [B11](../../../functional_block_analog_diode/example/example_0346/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 100k | [B12](../../../functional_block_analog_rail_bias/example/example_0918/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-SMT_2_NO_SILK · VE | [B13](../../../functional_block_configuration_strap/example/example_0499/README.md), [B14](../../../functional_block_configuration_strap/example/example_0500/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B15](../../../functional_block_connector_contact/example/example_0122/README.md) |
| [Electrical standoff](../../../../navigation/functional_block/connector/electrical_standoff/README.md) | H5 · STAND-OFF-REFLOW-M2.5_2.5MM_TALL | [B16](../../../functional_block_connector_electrical_standoff/example/example_0015/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J4 · 2 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_1582/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J6 · 9 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1441/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/micromod/README.md) | J15 · MICROMOD-2222-C | [B19](../../../functional_block_connector_micromod/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | J7 · 16 pads | [B20](../../../functional_block_connector_mikrobus/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_2-LAYER_PADS | [B21](../../../functional_block_connector_usb/example/example_0219/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BOOT | [B22](../../../functional_block_input_switch/example/example_0455/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B23](../../../functional_block_power_supply_bypass/example/example_1242/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1302/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J9 · CORTEX_JTAG_DEBUG_MINIMUM_PTH | [B26](../../../functional_block_programming_debug_port/example/example_0019/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B27](../../../functional_block_programming_reset/example/example_0126/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B28](../../../functional_block_protection_overcurrent/example/example_0014/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINTTP_15TH_THRU | [B29](../../../functional_block_test_contact/example/example_0549/README.md), [B30](../../../functional_block_test_contact/example/example_0550/README.md) |
<!-- pattern-examples:end -->
