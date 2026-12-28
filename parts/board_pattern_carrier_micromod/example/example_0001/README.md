<!-- pattern-examples:start -->
# Micro Mod Datalogging Carrier Board · example_0001

[board_pattern_carrier_micromod](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0833c8)

[<img src="../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0833c8 modules">](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md#inside-the-board)

Source · sparkfun · 0833c8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0345/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0027/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0010/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | RED · Yellow | [B4](../../../functional_block_indicator_status_power/example/example_0161/README.md), [B6](../../../functional_block_indicator_status_power/example/example_0162/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · Yellow | [B5](../../../functional_block_indicator_activity/example/example_0364/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · AP7361C-33<br>Input bypass C1 · Input bypass C13 · Input bypass C2 | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0040/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0069/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Output bypass C46 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0070/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 4.7uF | [B10](../../../functional_block_analog_capacitor/example/example_0777/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1437/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3A/10V/280mV · 3.3V + 1 more | [B12](../../../functional_block_analog_diode/example/example_0372/README.md), [B13](../../../functional_block_analog_diode/example/example_0386/README.md), [B14](../../../functional_block_analog_diode/example/example_0553/README.md), [B15](../../../functional_block_analog_diode/example/example_0554/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 100k · 10k + 1 more | [B16](../../../functional_block_analog_rail_bias/example/example_0840/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0841/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0842/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0843/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1856/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1055/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 2.2k · 3.3k | [B22](../../../functional_block_analog_resistor/example/example_0464/README.md), [B23](../../../functional_block_analog_resistor/example/example_0465/README.md), [B24](../../../functional_block_analog_resistor/example/example_1152/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT1 · ML414H | [B25](../../../functional_block_battery_backup/example/example_0024/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-COMBO_2_NC_TRACE · 2 × JUMPER-SMT_2_NO_SILK + 1 more | [B26](../../../functional_block_configuration_strap/example/example_0468/README.md), [B27](../../../functional_block_configuration_strap/example/example_0469/README.md), [B28](../../../functional_block_configuration_strap/example/example_0556/README.md), [B29](../../../functional_block_configuration_strap/example/example_0557/README.md), [B30](../../../functional_block_configuration_strap/example/example_0470/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 · 2 pads · 2 mm | [B31](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [Electrical standoff](../../../../navigation/functional_block/connector/electrical_standoff/README.md) | H5 · STAND-OFF-REFLOW2.5MM_TALL | [B32](../../../functional_block_connector_electrical_standoff/example/example_0016/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B33](../../../functional_block_connector_header/example/example_2658/README.md), [B34](../../../functional_block_connector_header/example/example_1349/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 6 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_1582/README.md), [B36](../../../functional_block_connector_header/example/example_1350/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J8 · 6 pads · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_1351/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J12 · 6 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_1352/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J5 · 4 pads · 2.54 mm | [B39](../../../functional_block_connector_header/example/example_1353/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J2 · 2 × 5 · 1.27 mm | [B40](../../../functional_block_connector_header_swd/example/example_0038/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/socket/micromod/README.md) | J6 · MICROMOD-2222-C | [B41](../../../functional_block_connector_socket_micromod/example/example_0001/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BOOT | [B42](../../../functional_block_input_switch/example/example_0455/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J11 · microSD | [B43](../../../functional_block_memory_removable/example/example_0059/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 0.22uF + 1 more | [B44](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_1330/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1190/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 4.7uF | [B47](../../../functional_block_power_supply_bypass/example/example_0937/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B48](../../../functional_block_programming_reset/example/example_0126/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B49](../../../functional_block_protection_overcurrent/example/example_0023/README.md) |
<!-- pattern-examples:end -->
