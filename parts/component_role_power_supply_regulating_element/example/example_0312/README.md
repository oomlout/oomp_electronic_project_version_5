<!-- atlas-category:start -->
# Regulating element · ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0312 · 63cfd7

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | AMS1117-3.3 | 1 → GND, 2 → +3.3V, 3 → VBUS | Primary device in power supply/linear regulator/ams1117 | [B4](../../../functional_block_power_supply_linear_regulator_ams1117/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
