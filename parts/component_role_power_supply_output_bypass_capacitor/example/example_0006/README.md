<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0006 · 01de2e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C60 | 2.2uF | 1 → 3.3V_SW2, 2 → GND | Recorded association with U12 at OUT on 3.3V_SW2 | [B11](../../../functional_block_power_supply_linear_regulator/example/example_0038/README.md) |
| C61 | 0.1uF | 1 → 3.3V_SW2, 2 → GND | Recorded association with U12 at OUT on 3.3V_SW2 | [B11](../../../functional_block_power_supply_linear_regulator/example/example_0038/README.md) |
| C6 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B12](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B12](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0001/README.md) |
| C14 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0002/README.md) |
| C15 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
