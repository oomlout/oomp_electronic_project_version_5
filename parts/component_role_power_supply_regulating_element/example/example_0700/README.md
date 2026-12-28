<!-- atlas-category:start -->
# Regulating element · SparkFun HSTX to DVI Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0700 · dcd7eb

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_dvi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP3602 | 1 → 5V, 2 → GND, 3 → 3.3V, 4 → Net-(U1-C-), 5 → 3.3V, 6 → Net-(U1-C+) | Primary device in power supply/charge pump | [B1](../../../functional_block_power_supply_charge_pump/example/example_0021/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
