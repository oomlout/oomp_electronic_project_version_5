<!-- pattern-examples:start -->
# Adafruit ADS122 C04 24 Bit ADC · example_0013

[board_pattern_analog_adc](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=993167)

[<img src="../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/oomp_normalized/presentation/module_square.svg" width="540" alt="993167 modules">](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/README.md#inside-the-board)

Source · adafruit · 993167 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0122/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0183/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0075/README.md) |
| [Converter](../../../../navigation/functional_block/analog/converter/ads122c04/README.md) | IC1 · ADC_ADS122C04RTE<br>Local bypass C1 (inferred) · Local bypass C5 (inferred) | [B4](../../../functional_block_analog_converter_ads122c04/example/example_0001/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_0679/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0098/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 10K | [B5](../../../functional_block_analog_rail_bias/example/example_0435/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B6](../../../functional_block_configuration_address/example/example_0061/README.md), [B7](../../../functional_block_configuration_address/example/example_0062/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0745/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × FERRITE | [B12](../../../functional_block_power_supply_ferrite/example/example_0077/README.md), [B13](../../../functional_block_power_supply_ferrite/example/example_0078/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R4 · 10K | [B14](../../../functional_block_programming_reset_bias/example/example_0067/README.md) |
<!-- pattern-examples:end -->
