<!-- pattern-examples:start -->
# Qwiic Alphanumeric Display · example_0001

[board_pattern_display_alphanumeric](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e)

[<img src="../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/oomp_normalized/presentation/module_square.svg" width="540" alt="32cc1e modules">](../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/README.md#inside-the-board)

Source · sparkfun · 32cc1e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/README.md) | U2 · XC9140<br>Local bypass C3 (inferred) · Output bypass C4 | [B1](../../../functional_block_power_supply_switching_converter_boost/example/example_0011/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_1173/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | D2 · 250mA/100V | [B2](../../../functional_block_configuration_address/example/example_0166/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0049/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 4.7k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0146/README.md) |
| [Led driver](../../../../navigation/functional_block/display/led_driver/vk16k33/README.md) | IC1 · VK16K33VK16K33 | [B5](../../../functional_block_display_led_driver_vk16k33/example/example_0001/README.md) |
| [Segment](../../../../navigation/functional_block/display/segment/README.md) | U1 · Alphanumeric Display | [B6](../../../functional_block_display_segment/example/example_0009/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B7](../../../functional_block_power_supply_bypass/example/example_1321/README.md), [B8](../../../functional_block_power_supply_bypass/example/example_1020/README.md) |
<!-- pattern-examples:end -->
