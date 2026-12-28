<!-- atlas-category:start -->
# Regulating element · ATmega328P Arduino Uno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0640 · c82784

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_atmega328p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | AMS1117-5V | 1 → GND, 2 → +5V, 3 → VCC | Primary device in power supply/linear regulator/ams1117 | [B7](../../../functional_block_power_supply_linear_regulator_ams1117/example/example_0004/README.md) |
| U4 | AMS1117-3.3V | 1 → GND, 2 → +3.3V, 3 → +5V | Primary device in power supply/linear regulator/ams1117 | [B6](../../../functional_block_power_supply_linear_regulator_ams1117/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
