<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Lo Ra Serial 915 MHz 1 W

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0431 · afe258

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_915_mhz_1_w_current/README.md) · [Board pattern](../../../board_pattern_radio_serial/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_915_mhz_1_w_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B14](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0009/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U3 at OUT on 3.3V | [B14](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0009/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
