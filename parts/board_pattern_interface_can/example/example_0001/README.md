<!-- pattern-examples:start -->
# Adafruit Pi Cowbell CAN Bus · example_0001

[board_pattern_interface_can](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239)

[<img src="../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="411239 modules">](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/README.md#inside-the-board)

Source · adafruit · 411239 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Can](../../../../navigation/functional_block/communication/can/termination/README.md) | R4 · 120 | [B1](../../../functional_block_communication_can_termination/example/example_0001/README.md) |
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 16MHz 9pF | [B2](../../../functional_block_clock_crystal_network/example/example_0004/README.md) |
| [Charge pump](../../../../navigation/functional_block/power_supply/charge_pump/README.md) | U1 · AP3602<br>Input bypass C2 (inferred) | [B3](../../../functional_block_power_supply_charge_pump/example/example_0004/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0314/README.md) |
| [Can](../../../../navigation/functional_block/protection/can/README.md) | D1 · PESD1CAN | [B4](../../../functional_block_protection_can/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B5](../../../functional_block_analog_rail_bias/example/example_0209/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0210/README.md) |
| [Can](../../../../navigation/functional_block/communication/can/mcp2515/README.md) | IC2 · MCP2515/ST | [B7](../../../functional_block_communication_can_mcp2515/example/example_0001/README.md) |
| [Can](../../../../navigation/functional_block/communication/can/transceiver/README.md) | IC1 · TJA1051T/3<br>Local bypass C11 (inferred) | [B8](../../../functional_block_communication_can_transceiver/example/example_0001/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_0311/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × SOLDERJUMPER_CLOSED | [B9](../../../functional_block_configuration_strap/example/example_0098/README.md), [B10](../../../functional_block_configuration_strap/example/example_0099/README.md), [B11](../../../functional_block_configuration_strap/example/example_0100/README.md) |
| [Can](../../../../navigation/functional_block/connector/can/README.md) | CAN0 · 3.5mm | [B12](../../../functional_block_connector_can/example/example_0001/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 20 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0369/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP2 · 20 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0370/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP5 · 4 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_0371/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B16](../../../functional_block_connector_i2c_stemma_qt/example/example_0056/README.md) |
| [Pico](../../../../navigation/functional_block/connector/pico/README.md) | CB1 · PICOWBELL_THM | [B17](../../../functional_block_connector_pico/example/example_0002/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · RKB2 | [B18](../../../functional_block_input_switch/example/example_0132/README.md) |
| [5.0V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B19](../../../functional_block_power_supply_bypass/example/example_0310/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0312/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C14 · 10uF | [B22](../../../functional_block_power_supply_bypass/example/example_0313/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10K | [B24](../../../functional_block_programming_reset_bias/example/example_0020/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MM | [B25](../../../functional_block_test_contact/example/example_0113/README.md) |
<!-- pattern-examples:end -->
