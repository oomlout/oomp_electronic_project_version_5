<!-- atlas-category:start -->
# Regulating element · Adafruit Pi Cowbell Camera Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0693 · db9d54

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md) · [Board pattern](../../../board_pattern_host_shield_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TLV74315 | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.5V | Primary device in power supply/linear regulator/vregsot23 | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| U2 | TLV74328 | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 2.8V | Primary device in power supply/linear regulator/vregsot23 | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
