<!-- pattern-examples:start -->
# Adafruit 16x8 Monochrome LED Backpack · example_0024

[board_pattern_display](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_16x8_monochrome_led_backpack_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f69bf0)

[<img src="../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_16x8_monochrome_led_backpack_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f69bf0 modules">](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_16x8_monochrome_led_backpack_current/README.md#inside-the-board)

Source · adafruit · f69bf0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_16x8_monochrome_led_backpack_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | D1 · 1N4148 | [B1](../../../functional_block_configuration_address/example/example_0129/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0081/README.md) |
| [Led driver](../../../../navigation/functional_block/display/led_driver/ht16k33/README.md) | U2 · 28-SOIC<br>Local bypass C1 (inferred) · Local bypass C3 (inferred) | [B3](../../../functional_block_display_led_driver_ht16k33/example/example_0016/README.md), [B7](../../../functional_block_power_supply_bypass/example/example_0243/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_0243/README.md) |
| [Led matrix](../../../../navigation/functional_block/display/led_matrix/README.md) | 2 × DISP_SEGMENT_8X8_ROWCATHODEM12A881UR | [B4](../../../functional_block_display_led_matrix/example/example_0008/README.md), [B5](../../../functional_block_display_led_matrix/example/example_0009/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | CN1 · 4 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_0599/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 10uF | [B8](../../../functional_block_power_supply_bypass/example/example_0243/README.md) |
<!-- pattern-examples:end -->
