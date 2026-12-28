<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod STM32 Processor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0772 · d861a8

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD4 on 3.3V | [B2](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md) |
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD2 on 3.3V | [B2](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md) |
| C13 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD3 on 3.3V | [B2](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD4 on 3.3V | [B2](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
