<!-- atlas-category:start -->
# Local bypass capacitor · Dual H Bridge Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0086 · 168772

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VSYS, 2 → GND | Recorded association with U1 at VCC on VSYS | [B1](../../../functional_block_drive_motor_tb6612/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
