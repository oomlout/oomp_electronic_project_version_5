<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod Asset Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0885 · f72512

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C52 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U13 at VDDIO on 1.8V | [B15](../../../functional_block_sensor_motion_icm20948/example/example_0005/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B87](../../../functional_block_communication_cellular/example/example_0009/README.md) |
| C15 | 68pF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B87](../../../functional_block_communication_cellular/example/example_0009/README.md) |
| C16 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B87](../../../functional_block_communication_cellular/example/example_0009/README.md) |
| C24 | 15pF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B87](../../../functional_block_communication_cellular/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
