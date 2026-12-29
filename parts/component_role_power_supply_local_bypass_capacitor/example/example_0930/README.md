<!-- atlas-category:start -->
# Local bypass capacitor · Dual RS-232 adapter 1 REV0

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0930 · 280b17

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/README.md) · [Board pattern](../../../board_pattern_interface_rs232/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VOUT, 2 → GND | Recorded association with U1 at VCC on VOUT | [B2](../../../functional_block_communication_rs232_max3232/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → VOUT, 2 → GND | Recorded association with U2 at VCC on VOUT | [B3](../../../functional_block_communication_rs232_max3232/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
