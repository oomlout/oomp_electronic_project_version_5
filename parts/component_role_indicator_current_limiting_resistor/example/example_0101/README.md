<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit TSMP96000 Code Learning IR Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0101 · 204662

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tsmp96000_breakout_pcb_adafruit_tsmp96000_code_learning_ir_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_infrared_receiver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tsmp96000_breakout_pcb_adafruit_tsmp96000_code_learning_ir_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → VIN, 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0037/README.md) |
| R3 | 33K | 1 → Net-(D2-PadA), 2 → Net-(R3-Pad2) | Only D2 and R3 share Net-(D2-PadA) | [B1](../../../functional_block_indicator_status_power/example/example_0016/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
