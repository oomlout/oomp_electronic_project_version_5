<!-- pattern-examples:start -->
# Spark Fun RFM22 SHield · example_0012

[board_pattern_radio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11)

[<img src="../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="87cf11 modules">](../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/README.md#inside-the-board)

Source · sparkfun · 87cf11 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Red | [B1](../../../functional_block_indicator_status_power/example/example_0218/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5202/README.md) | U1 · MIC5202-3.3V<br>Output bypass C1 · Output bypass C2 | [B2](../../../functional_block_power_supply_linear_regulator_mic5202/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 470pF | [B3](../../../functional_block_analog_capacitor/example/example_1342/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 10K | [B4](../../../functional_block_analog_rail_bias/example/example_1529/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/rfm22/README.md) | U2 · RFM22 | [B5](../../../functional_block_communication_radio_rfm22/example/example_0002/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × NC · NO | [B6](../../../functional_block_configuration_strap/example/example_0797/README.md), [B7](../../../functional_block_configuration_strap/example/example_0798/README.md), [B8](../../../functional_block_configuration_strap/example/example_0799/README.md), [B9](../../../functional_block_configuration_strap/example/example_0800/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U4 · 28 pads · 2.54 mm | [B10](../../../functional_block_connector_arduino/example/example_0047/README.md) |
| [Antenna feed header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | JP2 · 1 pads | [B11](../../../functional_block_connector_header/example/example_2231/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 3 × 1 pads | [B12](../../../functional_block_connector_header/example/example_2232/README.md), [B13](../../../functional_block_connector_header/example/example_2233/README.md), [B16](../../../functional_block_connector_header/example/example_2236/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | JP4 · 1 pads | [B14](../../../functional_block_connector_header/example/example_2234/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | JP5 · 1 pads | [B15](../../../functional_block_connector_header/example/example_2235/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U3 · 74HC4050 LVL CONVERTER<br>Local bypass C3 (inferred) | [B17](../../../functional_block_level_translation_integrated_74hc4050/example/example_0038/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_1305/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · Reset | [B19](../../../functional_block_programming_reset/example/example_0172/README.md) |
<!-- pattern-examples:end -->
