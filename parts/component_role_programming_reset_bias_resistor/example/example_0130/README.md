<!-- atlas-category:start -->
# Reset bias resistor · Adafruit SHT31 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0130 · 5ccc33

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sht31_sensor_breakout_pcb_adafruit_sht31_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_humidity/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sht31_sensor_breakout_pcb_adafruit_sht31_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → VDD, 2 → RST | Reset connected to VDD | [B4](../../../functional_block_analog_rail_bias/example/example_0266/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
