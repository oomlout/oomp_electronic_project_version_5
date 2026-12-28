<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun HSTX to DVI Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0533 · dcd7eb

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_dvi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 5V, 2 → GND | Inferred association with U1 at VOUT on 5V | [B1](../../../functional_block_power_supply_charge_pump/example/example_0021/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
