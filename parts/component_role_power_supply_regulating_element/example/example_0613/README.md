<!-- atlas-category:start -->
# Regulating element · Metro Mini 328 STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0613 · c07e74

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | MIC5225-5.0 | 1 → VIN, 2 → GND, 3 → VIN, 5 → +5V | Primary device in power supply/linear regulator/mic522550 | [B8](../../../functional_block_power_supply_linear_regulator_mic522550/example/example_0003/README.md) |
| U4 | AP2112K-3.3 | 1 → +5V, 2 → GND, 3 → +5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0054/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
