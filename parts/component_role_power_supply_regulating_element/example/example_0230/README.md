<!-- atlas-category:start -->
# Regulating element · Adafruit Bluefruit LE Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0230 · 47254b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5225-3.3 | 1 → Net-(U2-EN), 2 → GND, 3 → Net-(U2-EN), 5 → +3V3 | Primary device in power supply/linear regulator/mic522533 | [B8](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0010/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
