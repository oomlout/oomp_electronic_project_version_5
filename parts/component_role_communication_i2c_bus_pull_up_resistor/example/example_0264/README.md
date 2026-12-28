<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Trellis 4x4 3mm HT16 K33

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0264 · 8e0c24

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_trellis_adafruit_trellis_4x4_3mm_ht16_k33_current/README.md) · [Board pattern](../../../board_pattern_input/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_trellis_adafruit_trellis_4x4_3mm_ht16_k33_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B1](../../../functional_block_communication_i2c_pullups/example/example_0049/README.md) |
| R2 | 10K | 1 → VCC, 2 → SDA | Direct pull-up to VCC | [B1](../../../functional_block_communication_i2c_pullups/example/example_0049/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
