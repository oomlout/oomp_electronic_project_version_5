<!-- atlas-category:start -->
# Local bypass capacitor · mini-motor-controller

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0936 · 8e0110

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md) · [Board pattern](../../../board_pattern_drive_stepper/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 100n | 1 → GND, 2 → +3V3 | Recorded association with U2 at VDD on +3V3 | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
