<!-- atlas-category:start -->
# Local bypass capacitor · Pro Mini Candy

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0487 · 8682bf

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_pro_mini_candy_pro_mini_candy_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_mini_candy_pro_mini_candy_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U1 at VCC on VCC | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0031/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → VCC | Recorded association with U1 at AVCC on VCC | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
