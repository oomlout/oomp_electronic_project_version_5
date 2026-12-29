<!-- pattern-examples:start -->
# SAMD21 Pro RF · example_0014

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94df72)

[<img src="../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/presentation/module_square.svg" width="540" alt="94df72 modules">](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md#inside-the-board)

Source · sparkfun · 94df72 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0058/README.md) |
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · QWIIC_CONNECTORJS-1MM | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0093/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × BLUE · Green + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0722/README.md), [B4](../../../functional_block_indicator_activity/example/example_0723/README.md), [B5](../../../functional_block_indicator_activity/example/example_0724/README.md), [B7](../../../functional_block_indicator_activity/example/example_0725/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0278/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21g/README.md) | U4 · ATSAMD21G<br>Local bypass C10 (inferred) | [B8](../../../functional_block_controller_microcontroller_atsamd21g/example/example_0002/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0959/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U6 · 3.3V<br>Input bypass C5 · Output bypass C12 · Output bypass C13 · Output bypass C14 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0119/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 15pF + 3 more | [B10](../../../functional_block_analog_capacitor/example/example_1398/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1399/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1400/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1401/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1402/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1403/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1404/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · 1A/23V/620mV | [B17](../../../functional_block_analog_diode/example/example_0497/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 1M | [B18](../../../functional_block_analog_rail_bias/example/example_1605/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1777/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0943/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1606/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R1 · 1M | [B22](../../../functional_block_analog_resistor/example/example_0987/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V | [B23](../../../functional_block_analog_transistor/example/example_0270/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B24](../../../functional_block_clock_crystal/example/example_0147/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U3 · RFM95W | [B25](../../../functional_block_communication_radio/example/example_0019/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NO_SILK | [B26](../../../functional_block_configuration_strap/example/example_0832/README.md), [B27](../../../functional_block_configuration_strap/example/example_0833/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | J13 · U.FL | [B28](../../../functional_block_connector_antenna/example/example_0017/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B29](../../../functional_block_connector_header/example/example_2374/README.md), [B30](../../../functional_block_connector_header/example/example_2375/README.md) |
| [Radio feed header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | J4 · 1 pads | [B31](../../../functional_block_connector_header/example/example_2171/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B32](../../../functional_block_connector_header/example/example_2376/README.md), [B38](../../../functional_block_connector_header/example/example_2382/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J11 · 9 pads · 2.54 mm | [B33](../../../functional_block_connector_header/example/example_2377/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 9 pads · 2.54 mm · 10 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_2378/README.md), [B36](../../../functional_block_connector_header/example/example_2380/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J3 · 10 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_2379/README.md) |
| [External on/off header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J9 · 2 pads · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_2381/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J12 · 2 pads · 2 mm | [B39](../../../functional_block_connector_jst/example/example_0112/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_MICRO-B_HALF_PTH_MILL | [B40](../../../functional_block_connector_usb/example/example_0303/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | MOMENTARY-SWITCH-SPST-SMD-RIGHT-ANGLE · Power | [B41](../../../functional_block_input_switch/example/example_0612/README.md), [B42](../../../functional_block_input_switch/example/example_0613/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B44](../../../functional_block_power_supply_bypass/example/example_0959/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0959/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · INDUCTORFB-30OHM | [B46](../../../functional_block_power_supply_inductor/example/example_0069/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V/0.5A | [B47](../../../functional_block_protection_overcurrent/example/example_0060/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINT3 | [B48](../../../functional_block_test_contact/example/example_0867/README.md), [B49](../../../functional_block_test_contact/example/example_0868/README.md) |
<!-- pattern-examples:end -->
