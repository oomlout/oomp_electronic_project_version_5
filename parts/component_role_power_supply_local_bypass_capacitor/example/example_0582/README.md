<!-- atlas-category:start -->
# Local bypass capacitor · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0582 · a081ce

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C16 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B13](../../../functional_block_sensor_motion_lis2dh12/example/example_0001/README.md) |
| C17 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B13](../../../functional_block_sensor_motion_lis2dh12/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDA on 3.3V | [B50](../../../functional_block_programming_debug_controller/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
