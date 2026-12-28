<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun TLC5940 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0331 · 8abfba

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/README.md) · [Board pattern](../../../board_pattern_lighting_led_driver/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → 5V, C → GND | Recorded association with U2 at OUT on 5V | [B2](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0014/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
