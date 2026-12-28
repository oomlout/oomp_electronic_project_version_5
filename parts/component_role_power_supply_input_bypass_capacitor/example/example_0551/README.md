<!-- atlas-category:start -->
# Input bypass capacitor · OBD II UART

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0551 · f478e0

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md) · [Board pattern](../../../board_pattern_interface_obd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 10uF | A → 5V, C → GND | Recorded association with U1 at IN on 5V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0122/README.md) |
| C6 | 1uF | 1 → 5V, 2 → GND | Recorded association with U1 at IN on 5V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0122/README.md) |
| C10 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at IN on VCC | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0123/README.md) |
| C9 | 10uF | A → VCC, C → GND | Recorded association with U3 at IN on VCC | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0123/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
