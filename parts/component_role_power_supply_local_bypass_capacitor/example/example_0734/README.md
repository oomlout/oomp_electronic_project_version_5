<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod SAMD51

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0734 · c9570e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B2](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md) |
| C9 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B12](../../../functional_block_memory_flash/example/example_0062/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
