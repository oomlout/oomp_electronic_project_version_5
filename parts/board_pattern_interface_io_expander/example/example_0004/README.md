<!-- pattern-examples:start -->
# Adafruit GPIO Expander Bonnet · example_0004

[board_pattern_interface_io_expander](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268)

[<img src="../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a60268 modules">](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/README.md#inside-the-board)

Source · adafruit · a60268 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · interface · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0132/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0043/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0044/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U1 · RT9080-3.3<br>Input bypass C3 · Output bypass C1 | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C2 · 0.1uF | [B5](../../../functional_block_analog_capacitor/example/example_0364/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K · 2 × DNP | [B6](../../../functional_block_analog_rail_bias/example/example_0463/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0134/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0133/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0465/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0464/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10K | [B11](../../../functional_block_analog_resistor/example/example_0236/README.md), [B12](../../../functional_block_analog_resistor/example/example_0237/README.md) |
| [Io expander](../../../../navigation/functional_block/communication/io_expander/mcp23017/README.md) | IC1 · MCP23017SS | [B13](../../../functional_block_communication_io_expander_mcp23017/example/example_0003/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B14](../../../functional_block_configuration_address/example/example_0105/README.md), [B15](../../../functional_block_configuration_address/example/example_0106/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SOLDERJUMPER · SOLDERJUMPER_2WAY | [B16](../../../functional_block_configuration_strap/example/example_0255/README.md), [B17](../../../functional_block_configuration_strap/example/example_0256/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 21 pads · 2.54 mm · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_0805/README.md), [B21](../../../functional_block_connector_header/example/example_0959/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | JP1 · 2 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_0336/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_0806/README.md), [B22](../../../functional_block_connector_header/example/example_0335/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP8 · 2 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_0807/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | 2 × 2 × 8 · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_0808/README.md), [B25](../../../functional_block_connector_header/example/example_0809/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 · 82 pads | [B26](../../../functional_block_connector_host_raspberry_pi/example/example_0015/README.md) |
<!-- pattern-examples:end -->
