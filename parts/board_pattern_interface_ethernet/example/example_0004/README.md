<!-- pattern-examples:start -->
# Adafruit Wiz5500 Ethernet Co Processor Breakout Board · example_0004

[board_pattern_interface_ethernet](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae)

[<img src="../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e20dae modules">](../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/README.md#inside-the-board)

Source · adafruit · e20dae · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 25MHz 8pF | [B1](../../../functional_block_clock_crystal_network/example/example_0012/README.md) |
| [Ethernet](../../../../navigation/functional_block/communication/ethernet/rx/README.md) | R10 · 49.9 | [B2](../../../functional_block_communication_ethernet_rx/example/example_0001/README.md) |
| [Ethernet](../../../../navigation/functional_block/communication/ethernet/tx/README.md) | R4 · 49.9 | [B3](../../../functional_block_communication_ethernet_tx/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C16 · Output bypass C14 (inferred) | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0059/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B5](../../../functional_block_analog_capacitor/example/example_0508/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0509/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 6 × 10K · 12.4K | [B7](../../../functional_block_analog_rail_bias/example/example_0625/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0630/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0631/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0626/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0627/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0628/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0629/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 470 | [B14](../../../functional_block_analog_resistor/example/example_0312/README.md), [B15](../../../functional_block_analog_resistor/example/example_0313/README.md) |
| [Buffer](../../../../navigation/functional_block/communication/buffer/74ahc1g125/README.md) | IC1 · 74AHC1G125<br>Local bypass C15 (inferred) | [B16](../../../functional_block_communication_buffer_74ahc1g125/example/example_0002/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0674/README.md) |
| [Ethernet](../../../../navigation/functional_block/communication/ethernet/README.md) | U$1 · W5500 | [B17](../../../functional_block_communication_ethernet/example/example_0003/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × SOLDERJUMPERREFLOW_NOPASTE | [B18](../../../functional_block_configuration_strap/example/example_0360/README.md), [B19](../../../functional_block_configuration_strap/example/example_0361/README.md), [B20](../../../functional_block_configuration_strap/example/example_0362/README.md) |
| [Ethernet](../../../../navigation/functional_block/connector/ethernet/README.md) | X1 · RB1-125BAG1A | [B21](../../../functional_block_connector_ethernet/example/example_0001/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 9 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1126/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U1 · 74HC4050PWR | [B23](../../../functional_block_level_translation_integrated_74hc4050/example/example_0031/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 10uF | [B24](../../../functional_block_power_supply_bypass/example/example_0731/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0731/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0731/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0731/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0732/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × ferrite | [B31](../../../functional_block_power_supply_ferrite/example/example_0096/README.md), [B32](../../../functional_block_power_supply_ferrite/example/example_0099/README.md) |
<!-- pattern-examples:end -->
