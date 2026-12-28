<!-- atlas-category:start -->
# Local bypass capacitor · OBD II UART

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0872 · f478e0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md) · [Board pattern](../../../board_pattern_interface_obd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at AVDD on 3.3V | [B56](../../../functional_block_communication_obd/example/example_0001/README.md) |
| C5 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VDD on 3.3V | [B56](../../../functional_block_communication_obd/example/example_0001/README.md) |
| C11 | 1uF | 1 → 5V, 2 → GND | Inferred association with IC4 at VDD on 5V | [B55](../../../functional_block_communication_can_bus/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
