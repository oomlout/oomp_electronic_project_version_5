<!-- atlas-category:start -->
# Regulating element · Spark Fun Qwiic Bus Midpoint

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0425 · 893dfb

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/README.md) · [Board pattern](../../../board_pattern_interface_differential_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | LMR33630 | 1 → GND, 2 → VREG_IN, 3 → SW, 4 → Net-(U3-BOOT), 5 → Net-(U3-VCC), 6 → GND, 7 → Net-(U3-FB), 8 → Net-(U3-PGOOD), 9 → VREG_IN, 10 → VREG_IN, 11 → GND, 12 → SW | Primary device in power supply/switching converter/buck/lmr33630 | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
