<!-- pattern-examples:start -->
# 16x8 mono LED Feather Wing · example_0022

[board_pattern_display](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e718e4)

[<img src="../../../oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e718e4 modules">](../../../oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/README.md#inside-the-board)

Source · adafruit · e718e4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | D1 · 1N4148 | [B1](../../../functional_block_configuration_address/example/example_0125/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0019/README.md) |
| [Led driver](../../../../navigation/functional_block/display/led_driver/ht16k33/README.md) | U2 · 28-SOIC<br>Local bypass C3 (inferred) | [B3](../../../functional_block_display_led_driver_ht16k33/example/example_0015/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_0243/README.md) |
| [Led matrix](../../../../navigation/functional_block/display/led_matrix/README.md) | 2 × DISP_SEGMENT_8X8_ROWCATHODE | [B4](../../../functional_block_display_led_matrix/example/example_0006/README.md), [B5](../../../functional_block_display_led_matrix/example/example_0007/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/README.md) | MS1 · 30 pads | [B6](../../../functional_block_connector_feather/example/example_0030/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF | [B7](../../../functional_block_power_supply_bypass/example/example_0243/README.md), [B8](../../../functional_block_power_supply_bypass/example/example_0243/README.md) |
<!-- pattern-examples:end -->
