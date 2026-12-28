<!-- atlas-category:start -->
# Output bypass capacitor · OBD II UART

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0599 · f478e0

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md) · [Board pattern](../../../board_pattern_interface_obd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0122/README.md) |
| C15 | 2.2uF | 1 → 5V, 2 → GND | Recorded association with U3 at OUT on 5V | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0123/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
