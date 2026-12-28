<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod Sno Processor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0144 · 278db7

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VCCIO on 3.3V | [B15](../../../functional_block_communication_usb_uart_ft230/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
