<!-- atlas-category:start -->
# Regulating element · Bluetooth Mate

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0217 · 426b34

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | V_REG_LDOSMD | 1 → VCC, 2 → GND, 3 → VCC, 5 → 3.3V | Primary device in power supply/linear regulator | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0060/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
