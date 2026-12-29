<!-- atlas-category:start -->
# Local bypass capacitor · CANdiy-FD-Shield_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0945 · 809c12

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 100n | 1 → VIO, 2 → GND | Recorded association with IC1 at VCC on VIO | [B2](../../../functional_block_communication_can_bus/example/example_0004/README.md) |
| C4 | 2u | 1 → VIO, 2 → GND | Recorded association with IC1 at VCC on VIO | [B2](../../../functional_block_communication_can_bus/example/example_0004/README.md) |
| C1 | 100n | 1 → 5V, 2 → GND | Recorded association with IC3 at VCC on 5V | [B3](../../../functional_block_communication_can_bus/example/example_0005/README.md) |
| C2 | 2u | 1 → 5V, 2 → GND | Recorded association with IC3 at VCC on 5V | [B3](../../../functional_block_communication_can_bus/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
