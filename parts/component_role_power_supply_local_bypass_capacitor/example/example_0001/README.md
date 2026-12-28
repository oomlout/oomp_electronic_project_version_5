<!-- atlas-category:start -->
# Local bypass capacitor · arduino block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0001 · 0020e4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → GND, 2 → VCC | Recorded association with U4 at VCC on VCC | [B1](../../../functional_block_controller_microcontroller_atmega328/example/example_0009/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → VCC | Recorded association with U4 at VCC on VCC | [B1](../../../functional_block_controller_microcontroller_atmega328/example/example_0009/README.md) |
| C5 | 0.1uF | 1 → GND, 2 → 1.8V | Recorded association with U5 at VCCA on 1.8V | [B2](../../../functional_block_level_translation_integrated_txb0104/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
