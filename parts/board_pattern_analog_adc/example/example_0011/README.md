<!-- pattern-examples:start -->
# SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219) · example_0011

[board_pattern_analog_adc](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5)

[<img src="../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6b40b5 modules">](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/README.md#inside-the-board)

Source · sparkfun_x · 6b40b5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Power LED](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B1](../../../functional_block_indicator_status_power/example/example_0376/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0203/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0348/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF_0603_25V_20% · 2.2uF | [B4](../../../functional_block_analog_capacitor/example/example_1865/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0880/README.md) |
| [Converter](../../../../navigation/functional_block/analog/converter/ads1219/README.md) | U1 · ADS1219IPW | [B6](../../../functional_block_analog_converter_ads1219/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R4 · 10k | [B7](../../../functional_block_analog_rail_bias/example/example_2239/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP1 · ~ | [B8](../../../functional_block_configuration_strap/example/example_1200/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 8 × ~ | [B9](../../../functional_block_configuration_address/example/example_0272/README.md), [B10](../../../functional_block_configuration_address/example/example_0273/README.md), [B11](../../../functional_block_configuration_address/example/example_0274/README.md), [B12](../../../functional_block_configuration_address/example/example_0275/README.md), [B13](../../../functional_block_configuration_address/example/example_0276/README.md), [B14](../../../functional_block_configuration_address/example/example_0277/README.md), [B15](../../../functional_block_configuration_address/example/example_0278/README.md), [B16](../../../functional_block_configuration_address/example/example_0279/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 6 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_1544/README.md), [B18](../../../functional_block_connector_header/example/example_1545/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J4 · 6 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1546/README.md) |
| [+3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF_0603_25V_20% · 2.2uF | [B20](../../../functional_block_power_supply_bypass/example/example_1468/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_1469/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 10k | [B22](../../../functional_block_programming_reset_bias/example/example_0184/README.md) |
<!-- pattern-examples:end -->
