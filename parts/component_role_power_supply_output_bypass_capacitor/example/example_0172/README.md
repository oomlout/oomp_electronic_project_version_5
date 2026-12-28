<!-- atlas-category:start -->
# Output bypass capacitor · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0172 · 440156

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0061/README.md) |
| C17 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0061/README.md) |
| C18 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0061/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0061/README.md) |
| C5 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0061/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
