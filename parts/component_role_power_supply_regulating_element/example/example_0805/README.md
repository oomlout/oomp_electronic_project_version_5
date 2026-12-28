<!-- atlas-category:start -->
# Regulating element · UDB5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0805 · f9d0af

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_udb5_udb5_current/README.md) · [Board pattern](../../../board_pattern_controller_autopilot/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_udb5_udb5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | V_REG_LDOSMD | 1 → VCC, 2 → GND, 3 → VCC, 5 → 5V | Primary device in power supply/linear regulator | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0125/README.md) |
| U5 | V_REG_NCP50X | EN → VCC, ADJ → Net-(R1-Pad1), GND → GND, VIN → VCC, VOUT → 3.3V | Primary device in power supply/linear regulator | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0126/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
