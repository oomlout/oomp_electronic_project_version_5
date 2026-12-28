<!-- atlas-category:start -->
# Reset bias resistor · AS726x Spectral

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0353 · f4dbc1

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 10K | 1 → RST_3V, 2 → 3.3V | Reset connected to 3.3V | [B7](../../../functional_block_analog_rail_bias/example/example_0693/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
