<!-- pattern-examples:start -->
# Adafruit CAN Bus Feather Wing · example_0002

[board_pattern_interface_can](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=772258)

[<img src="../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="772258 modules">](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md#inside-the-board)

Source · adafruit · 772258 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 16MHz 9pF | [B1](../../../functional_block_clock_crystal/example/example_0033/README.md) |
| [Charge pump](../../../../navigation/functional_block/power_supply/charge_pump/README.md) | U1 · AP3602<br>Input bypass C2 (inferred) | [B2](../../../functional_block_power_supply_charge_pump/example/example_0008/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Can bus](../../../../navigation/functional_block/communication/can_bus/termination/README.md) | R4 · 120 | [B3](../../../functional_block_communication_can_bus_termination/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 47pF | [B4](../../../functional_block_analog_capacitor/example/example_0241/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0242/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B6](../../../functional_block_analog_rail_bias/example/example_0332/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0333/README.md) |
| [Can bus](../../../../navigation/functional_block/communication/can_bus/mcp2515/README.md) | IC2 · MCP2515/SO | [B8](../../../functional_block_communication_can_bus_mcp2515/example/example_0001/README.md) |
| [Can bus](../../../../navigation/functional_block/communication/can_bus/tja1051/README.md) | IC1 · TJA1051T/3<br>Local bypass C11 (inferred) · Local bypass C14 (inferred) | [B9](../../../functional_block_communication_can_bus_tja1051/example/example_0001/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0633/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × SOLDERJUMPER_CLOSED | [B10](../../../functional_block_configuration_strap/example/example_0173/README.md), [B11](../../../functional_block_configuration_strap/example/example_0174/README.md), [B12](../../../functional_block_configuration_strap/example/example_0175/README.md) |
| [Can](../../../../navigation/functional_block/connector/can/README.md) | X2 · DE-9 | [B13](../../../functional_block_connector_can/example/example_0002/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 · 30 pads | [B14](../../../functional_block_connector_feather/example/example_0008/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 12 pads · 2.54 mm · 16 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_0594/README.md), [B16](../../../functional_block_connector_header/example/example_0595/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP4 · 4 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_0596/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | NEOPIX1 · 3.5mm | [B18](../../../functional_block_connector_terminal/example/example_0068/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · RKB2 | [B19](../../../functional_block_input_switch/example/example_0187/README.md) |
| [5.0V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 2 × 10uF | [B20](../../../functional_block_power_supply_bypass/example/example_0476/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0476/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0425/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0425/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D1 · PESD1CAN | [B27](../../../functional_block_protection_transient_suppression/example/example_0003/README.md) |
<!-- pattern-examples:end -->
