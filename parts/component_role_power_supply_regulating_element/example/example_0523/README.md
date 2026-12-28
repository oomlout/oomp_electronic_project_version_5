<!-- atlas-category:start -->
# Regulating element · Adafruit GPIO Expander Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0523 · a60268

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | RT9080-3.3 | 1 → 5.0V, 2 → GND, 3 → 5.0V, 5 → 3.3V | Primary device in power supply/linear regulator/rt9080 | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0006/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
