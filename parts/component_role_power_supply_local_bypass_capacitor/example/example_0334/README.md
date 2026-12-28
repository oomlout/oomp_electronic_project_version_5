<!-- atlas-category:start -->
# Local bypass capacitor · ATmega32u4 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0334 · 5aeb51

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with IC1 at AVCC on VCC | [B3](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0003/README.md) |
| C7 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VCC1 on VCC | [B3](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
