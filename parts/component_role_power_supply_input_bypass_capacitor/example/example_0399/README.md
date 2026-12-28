<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Lo Ra Serial 915 MHz 1 W

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0399 · afe258

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_915_mhz_1_w_current/README.md) · [Board pattern](../../../board_pattern_radio_serial/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_915_mhz_1_w_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 1.0uF | 1 → 5V, 2 → GND | Recorded association with U3 at IN on 5V | [B14](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0009/README.md) |
| C7 | 10uF | + → 5V, - → GND | Recorded association with U3 at IN on 5V | [B14](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0009/README.md) |
| C8 | 47uF | A → 5V, C → GND | Recorded association with U3 at IN on 5V | [B14](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0009/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
