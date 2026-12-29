<!-- atlas-category:start -->
# Regulating element · BLM Badge

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0723 · e2dc2f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TPS61023 | 1 → FB, 2 → TPS_EN, 3 → VBAT, 4 → GND, 5 → SW, 6 → 3.3V | Primary device in power supply/switching converter/boost/tps61023 | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0004/README.md) |
| U1 | AP2112K-3.3 | 1 → VBUS, 2 → GND, 3 → AP_EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0060/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
