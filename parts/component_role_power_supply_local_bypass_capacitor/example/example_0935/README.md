<!-- atlas-category:start -->
# Local bypass capacitor · stm32_board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0935 · 7ba59d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_stm32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1u | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C3 | 10u | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C4 | 100n | 1 → +3.3V, 2 → GND | Recorded association with U2 at VBAT on +3.3V | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C5 | 100n | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C6 | 100n | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C7 | 100n | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C8 | 10n | 1 → +3.3VA, 2 → GND | Recorded association with U2 at VDDA on +3.3VA | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |
| C9 | 1u | 1 → +3.3VA, 2 → GND | Recorded association with U2 at VDDA on +3.3VA | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
