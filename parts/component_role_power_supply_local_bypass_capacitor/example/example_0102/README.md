<!-- atlas-category:start -->
# Local bypass capacitor · OSHCamp 2023 Badge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0102 · 1a3356

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 47u | 1 → VCC, 2 → GND | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| C12 | 4u7 | 1 → GND, 2 → VCC | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| C13 | 100n | 1 → GND, 2 → VCC | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| C14 | 4u7 | 1 → GND, 2 → VCC | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| C15 | 100n | 1 → GND, 2 → VCC | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| C16 | 100n | 1 → GND, 2 → VCC | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| C17 | 100n | 1 → GND, 2 → VCC | Recorded association with IC3 at VDDD on VCC | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
