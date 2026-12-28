<!-- atlas-category:start -->
# Regulating element · Spark Fun XBee Serial Explorer

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0744 · e73d07

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/README.md) · [Board pattern](../../../board_pattern_radio_rs232/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | LM117 | 1 → Net-(U3-ADJ), 2 → 3.3V, 3 → RAW | Primary device in power supply/linear regulator/adjustable | [B3](../../../functional_block_power_supply_linear_regulator_adjustable/example/example_0006/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
