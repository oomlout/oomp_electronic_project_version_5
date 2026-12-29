<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit 0.54 Alphanumeric STEMMA QT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0121 · 4145b6

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_0_54_alphanumeric_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_display_alphanumeric/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_0_54_alphanumeric_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → VDDIO, 2 → SCL | Direct pull-up to VDDIO | [B3](../../../functional_block_communication_i2c_pullups/example/example_0020/README.md) |
| R2 | 10K | 1 → VDDIO, 2 → SDA | Direct pull-up to VDDIO | [B3](../../../functional_block_communication_i2c_pullups/example/example_0020/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
