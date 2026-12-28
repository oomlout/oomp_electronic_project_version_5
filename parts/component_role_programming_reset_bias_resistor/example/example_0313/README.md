<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Pi Cowbell Camera Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0313 · db9d54

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md) · [Board pattern](../../../board_pattern_host_shield_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → 3.3V, 2 → CAM_RST | Reset connected to 3.3V | [B2](../../../functional_block_programming_reset_bias/example/example_0070/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
