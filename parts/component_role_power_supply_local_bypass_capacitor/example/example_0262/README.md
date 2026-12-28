<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod Artemis Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0262 · 484015

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B21](../../../functional_block_communication_usb_uart_ch340/example/example_0018/README.md) |
| C18 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B21](../../../functional_block_communication_usb_uart_ch340/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
