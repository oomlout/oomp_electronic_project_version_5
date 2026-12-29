<!-- pattern-examples:start -->
# Bus Piratea · example_0001

[board_pattern_interface_bus_adapter](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59)

[<img src="../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/oomp_normalized/presentation/module_square.svg" width="540" alt="347e59 modules">](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/README.md#inside-the-board)

Source · sparkfun · 347e59 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · adapter · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 3 × 10k | [B1](../../../functional_block_configuration_resistor_network/example/example_0341/README.md), [B2](../../../functional_block_configuration_resistor_network/example/example_0342/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0343/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/pic24/README.md) | U3 · PIC24FJ64GA002<br>Local bypass C1 · Local bypass C2 | [B4](../../../functional_block_controller_microcontroller_pic24/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U1 · MIC5205 3V3 | [B5](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U2 · MIC5205 3V3 | [B6](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U4 · MIC5205 5V0<br>Input bypass C4 | [B7](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 10uF · 0.1uF | [B8](../../../functional_block_analog_capacitor/example/example_0936/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0940/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0937/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0938/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0939/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 0.27 · 2 × 1K + 1 more | [B13](../../../functional_block_analog_rail_bias/example/example_1083/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1084/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1085/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1086/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1087/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1088/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 2.0k | [B19](../../../functional_block_analog_resistor/example/example_0642/README.md), [B20](../../../functional_block_analog_resistor/example/example_0643/README.md), [B21](../../../functional_block_analog_resistor/example/example_0644/README.md) |
| [Switch](../../../../navigation/functional_block/analog/switch/README.md) | U6 · 4066<br>Local bypass C6 (inferred) | [B22](../../../functional_block_analog_switch/example/example_0009/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1170/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft232/README.md) | U5 · FT232RL-BASICSSOP | [B23](../../../functional_block_communication_usb_uart_ft232/example/example_0005/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 5 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_1643/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | JP1 · 10 pads | [B25](../../../functional_block_connector_header_io/example/example_0004/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB-MINIB-5PIN | [B26](../../../functional_block_connector_usb/example/example_0221/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | 4 × DNP · 4 × RED | [B27](../../../functional_block_indicator_status/example/example_0371/README.md), [B28](../../../functional_block_indicator_status/example/example_0372/README.md), [B29](../../../functional_block_indicator_status/example/example_0373/README.md), [B30](../../../functional_block_indicator_status/example/example_0374/README.md), [B31](../../../functional_block_indicator_status/example/example_0375/README.md), [B32](../../../functional_block_indicator_status/example/example_0376/README.md), [B33](../../../functional_block_indicator_status/example/example_0377/README.md), [B34](../../../functional_block_indicator_status/example/example_0378/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B35](../../../functional_block_power_supply_bypass/example/example_0982/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B36](../../../functional_block_power_supply_bypass/example/example_1170/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | L1 · 1A Ferrite | [B38](../../../functional_block_power_supply_ferrite/example/example_0132/README.md) |
<!-- pattern-examples:end -->
