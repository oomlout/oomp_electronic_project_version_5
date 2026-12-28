<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit ANO Rotary Encoder to I2 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0588 · b4b4d2

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ano_rotary_navigation_encoder_to_i2_c_adafruit_ano_rotary_encoder_to_i2_c_current/README.md) · [Board pattern](../../../board_pattern_input_encoder_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ano_rotary_navigation_encoder_to_i2_c_adafruit_ano_rotary_encoder_to_i2_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 10K | 1 → VCC, 2 → Net-(D1-PadA) | Only D1 and R7 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0093/README.md) |
| R4 | 10K | 1 → VCC, 2 → Net-(D2-PadA) | Only D2 and R4 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0261/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
