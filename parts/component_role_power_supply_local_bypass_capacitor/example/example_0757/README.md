<!-- atlas-category:start -->
# Local bypass capacitor · STM32F103 Bluepill

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0757 · d245e1

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100nF | 1 → +3.3V, 2 → GND | Inferred association with U2 at VDD on +3.3V | [B6](../../../functional_block_controller_microcontroller_stm32f103c8tx/example/example_0001/README.md) |
| C2 | 100nF | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDDA on +3.3V | [B6](../../../functional_block_controller_microcontroller_stm32f103c8tx/example/example_0001/README.md) |
| C3 | 100nF | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B6](../../../functional_block_controller_microcontroller_stm32f103c8tx/example/example_0001/README.md) |
| C4 | 1uF | 1 → +3.3V, 2 → GND | Recorded association with U2 at VDD on +3.3V | [B6](../../../functional_block_controller_microcontroller_stm32f103c8tx/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
