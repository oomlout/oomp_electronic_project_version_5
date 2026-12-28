<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Badger Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0238 · 605436

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | A → 3.3V, C → GND | Recorded association with U1 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0005/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
