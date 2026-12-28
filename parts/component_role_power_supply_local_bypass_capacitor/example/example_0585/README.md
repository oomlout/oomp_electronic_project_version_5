<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod Processor Board n RF52840

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0585 · a2973c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B2](../../../functional_block_controller_module_mdbt50q/example/example_0002/README.md) |
| C5 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B2](../../../functional_block_controller_module_mdbt50q/example/example_0002/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDD on 3.3V | [B2](../../../functional_block_controller_module_mdbt50q/example/example_0002/README.md) |
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B11](../../../functional_block_memory_flash/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
