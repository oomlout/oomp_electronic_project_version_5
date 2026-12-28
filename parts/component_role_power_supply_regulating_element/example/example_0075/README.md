<!-- atlas-category:start -->
# Regulating element · Adafruit Air Lift Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0075 · 160f09

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_air_lift_feather_wing_pcb_adafruit_air_lift_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_air_lift_feather_wing_pcb_adafruit_air_lift_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | RT9080-3.3 | 1 → Net-(Q3-S), 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator/rt9080 | [B5](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
