<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun RFM22 SHield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0327 · 87cf11

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → 3.3V, C → GND | Recorded association with U1 at OUT on 3.3V | [B2](../../../functional_block_power_supply_linear_regulator_mic5202/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B2](../../../functional_block_power_supply_linear_regulator_mic5202/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
