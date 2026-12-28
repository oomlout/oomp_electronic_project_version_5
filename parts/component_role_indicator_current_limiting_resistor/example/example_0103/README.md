<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit I2 C Quad Rotary Encoder Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0103 · 209126

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/README.md) · [Board pattern](../../../board_pattern_input_encoder_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → Net-(D1-PadC), 2 → INT | Only D1 and R5 share Net-(D1-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0038/README.md) |
| R1 | 10K | 1 → VCC, 2 → Net-(D2-PadA) | Only D2 and R1 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0093/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
