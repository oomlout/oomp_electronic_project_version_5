<!-- atlas-category:start -->
# Regulating element · OBD II UART

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0780 · f478e0

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md) · [Board pattern](../../../board_pattern_interface_obd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 3.3V | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0122/README.md) |
| U2 | V_REG_317DPACK | 1 → Net-(U2-ADJ), 3 → VBAT, 4 → VCC | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0124/README.md) |
| U3 | 5V Reg. | 1 → VCC, 2 → GND, 3 → VCC, 4 → Net-(U3-BP), 5 → 5V | Primary device in power supply/linear regulator | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0123/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
