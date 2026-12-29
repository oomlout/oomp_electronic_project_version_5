<!-- pattern-examples:start -->
# Adafruit Power Boost Shield · example_0012

[board_pattern_power_converter_boost](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a69ce1)

[<img src="../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a69ce1 modules">](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/README.md#inside-the-board)

Source · adafruit · a69ce1 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C4 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0022/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0579/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/README.md) | U4 · TPS61030RSAR | [B2](../../../functional_block_power_supply_switching_converter_boost/example/example_0005/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 2 more | [B3](../../../functional_block_indicator_activity/example/example_0231/README.md), [B4](../../../functional_block_indicator_activity/example/example_0232/README.md), [B5](../../../functional_block_indicator_activity/example/example_0233/README.md), [B6](../../../functional_block_indicator_activity/example/example_0234/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR120 | [B7](../../../functional_block_analog_diode/example/example_0209/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2K · 340K | [B8](../../../functional_block_analog_rail_bias/example/example_0471/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0472/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | T1 · MMUN2133LT1G | [B10](../../../functional_block_analog_transistor/example/example_0054/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B11](../../../functional_block_configuration_address/example/example_0073/README.md), [B12](../../../functional_block_configuration_address/example/example_0074/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × SOLDERJUMPER | [B13](../../../functional_block_configuration_strap/example/example_0258/README.md), [B14](../../../functional_block_configuration_strap/example/example_0259/README.md), [B15](../../../functional_block_configuration_strap/example/example_0260/README.md), [B16](../../../functional_block_configuration_strap/example/example_0261/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U2 · 32 pads · 2.54 mm | [B17](../../../functional_block_connector_arduino/example/example_0019/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | BATT_IN0 · 2 pads · 2 mm | [B18](../../../functional_block_connector_battery/example/example_0024/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | ANALOG0 · 6 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_0823/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · MicroUSB | [B20](../../../functional_block_connector_usb/example/example_0117/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | OS102011MA1Q · SPST_TACT-KMR2 | [B21](../../../functional_block_input_switch/example/example_0304/README.md), [B22](../../../functional_block_input_switch/example/example_0274/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B23](../../../functional_block_power_supply_bypass/example/example_0581/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0240/README.md) |
| [VOUT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 100uF/6V · 2.2uF | [B24](../../../functional_block_power_supply_bypass/example/example_0582/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0583/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 500mA | [B28](../../../functional_block_programming_reset/example/example_0063/README.md) |
<!-- pattern-examples:end -->
