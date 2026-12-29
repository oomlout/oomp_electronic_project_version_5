<!-- pattern-examples:start -->
# Adafruit PCF8591 · example_0001

[board_pattern_analog_adc_dac](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pcf8591_pcb_adafruit_pcf8591_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ede1f3)

[<img src="../../../oomp_project_github_adafruit_adafruit_pcf8591_pcb_adafruit_pcf8591_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ede1f3 modules">](../../../oomp_project_github_adafruit_adafruit_pcf8591_pcb_adafruit_pcf8591_current/README.md#inside-the-board)

Source · adafruit · ede1f3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pcf8591_pcb_adafruit_pcf8591_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0191/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0285/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0286/README.md) |
| [Converter](../../../../navigation/functional_block/analog/converter/pcf8591/README.md) | IC1 · PCF8591T<br>Local bypass C1 (inferred) | [B4](../../../functional_block_analog_converter_pcf8591/example/example_0001/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0679/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 1K | [B5](../../../functional_block_analog_rail_bias/example/example_0653/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 3 × SOLDERJUMPER | [B6](../../../functional_block_configuration_address/example/example_0028/README.md), [B8](../../../functional_block_configuration_address/example/example_0115/README.md), [B9](../../../functional_block_configuration_address/example/example_0116/README.md) |
| [Clock select](../../../../navigation/functional_block/configuration/clock_select/README.md) | SJ4 · SOLDERJUMPER | [B7](../../../functional_block_configuration_clock_select/example/example_0002/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 7 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_1183/README.md) |
| [Power](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B11](../../../functional_block_indicator_status_power/example/example_0126/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
<!-- pattern-examples:end -->
