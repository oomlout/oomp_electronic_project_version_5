<!-- atlas-category:start -->
# Local bypass capacitor · ATmega328P Arduino Nano

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0051 · 10a0b7

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 100n | 1 → +5V, 2 → GND | Recorded association with U1 at VCC on +5V | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0008/README.md) |
| C7 | 100n | 1 → GND, 2 → +5V | Inferred association with U1 at AVCC on +5V | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
