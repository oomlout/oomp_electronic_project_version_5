<!-- atlas-category:start -->
# Local bypass capacitor · Arduino Pro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0190 · 32d0db

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U1 at AVCC on VCC | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0013/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → VCC | Recorded association with U1 at VCC on VCC | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
