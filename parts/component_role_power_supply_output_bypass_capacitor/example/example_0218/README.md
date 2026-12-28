<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun DC DC Converter Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0218 · 58af3b

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_dc_dc_converter_breakout_spark_fun_dc_dc_converter_breakout_current/README.md) · [Board pattern](../../../board_pattern_power_converter_module/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_dc_dc_converter_breakout_spark_fun_dc_dc_converter_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100uF-25V | + → VOUT, - → GND | Recorded association with U1 at VOUT on VOUT | [B1](../../../functional_block_power_supply_switching_converter_module/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → VOUT, 2 → GND | Recorded association with U1 at VOUT on VOUT | [B1](../../../functional_block_power_supply_switching_converter_module/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
