<!-- atlas-category:start -->
# Regulating element · Spark Fun PWM Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0479 · 97870e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_pwm_shield_spark_fun_pwm_shield_current/README.md) · [Board pattern](../../../board_pattern_driver_shield_pwm/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pwm_shield_spark_fun_pwm_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | V_REG_LD1085D2 | 1 → Net-(U2-ADJ), 2 → 5V, 3 → VIN, TAB → 5V | Primary device in power supply/linear regulator | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0096/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
