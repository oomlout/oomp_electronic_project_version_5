<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod Lo Ra 1 W Function Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0866 · f350ea

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_function_lo_ra_1_w_micro_mod_lo_ra_1_w_function_board_current/README.md) · [Board pattern](../../../board_pattern_radio_lora/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_function_lo_ra_1_w_micro_mod_lo_ra_1_w_function_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B16](../../../functional_block_memory_eeprom/example/example_0023/README.md) |
| C13 | 0.22uF | 1 → 5V, 2 → GND | Inferred association with U4 at VCC on 5V | [B11](../../../functional_block_communication_radio_e19/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
