<!-- atlas-category:start -->
# Reset bias resistor · Adafruit FXOS8700 FXAS21002 9 Do F Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0317 · ddf756

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → 3.3V, 2 → ACC_RST | Reset connected to 3.3V | [B10](../../../functional_block_analog_rail_bias/example/example_0616/README.md) |
| R6 | 10K | 1 → RST_3V, 2 → 3.3V | Reset connected to 3.3V | [B11](../../../functional_block_analog_rail_bias/example/example_0617/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
