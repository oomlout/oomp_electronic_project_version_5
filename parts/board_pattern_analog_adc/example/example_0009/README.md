<!-- pattern-examples:start -->
# Adafruit ADS7128 8 Channel ADC and GPIO Expander · example_0009

[board_pattern_analog_adc](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=362da6)

[<img src="../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/oomp_normalized/presentation/module_square.svg" width="540" alt="362da6 modules">](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/README.md#inside-the-board)

Source · adafruit · 362da6 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0049/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0067/README.md) |
| [Converter](../../../../navigation/functional_block/analog/converter/ads7128/README.md) | U1 · ADS7128<br>Local bypass C3 (inferred) · Local bypass C6 (inferred) · Local bypass C7 (inferred) | [B3](../../../functional_block_analog_converter_ads7128/example/example_0001/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0275/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0279/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0280/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 5ohm | [B4](../../../functional_block_analog_rail_bias/example/example_0170/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B5](../../../functional_block_configuration_address/example/example_0024/README.md), [B6](../../../functional_block_configuration_address/example/example_0025/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPERCLOSED | [B7](../../../functional_block_configuration_strap/example/example_0090/README.md), [B8](../../../functional_block_configuration_strap/example/example_0091/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP2 · 8 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0048/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B10](../../../functional_block_indicator_status/example/example_0155/README.md) |
| [DVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0274/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0276/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B14](../../../functional_block_power_supply_bypass/example/example_0277/README.md) |
| [DECAP rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0278/README.md) |
<!-- pattern-examples:end -->
