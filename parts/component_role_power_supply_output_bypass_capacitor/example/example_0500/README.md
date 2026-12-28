<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Red Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0500 · cdf6ac

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 68uF | A → VCC, C → GND | Inferred association with U3 at OUT on VCC | [B1](../../../functional_block_power_supply_switching_converter_boost_ncp1400/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
