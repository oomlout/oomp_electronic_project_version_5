<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit 16x8 Monochrome LED Backpack

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0459 · f69bf0

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_16x8_monochrome_led_backpack_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_i2c/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_16x8_monochrome_led_backpack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → VDD, 2 → SCL | Direct pull-up to VDD | [B2](../../../functional_block_communication_i2c_pullups/example/example_0081/README.md) |
| R2 | 10K | 1 → VDD, 2 → SDA | Direct pull-up to VDD | [B2](../../../functional_block_communication_i2c_pullups/example/example_0081/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
