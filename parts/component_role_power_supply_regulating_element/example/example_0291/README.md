<!-- atlas-category:start -->
# Regulating element · Single Supply Logic Level Converter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0291 · 5c63b8

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | TPS61200 | 1 → Net-(U2-VAUX), 2 → 5V, 3 → Net-(L1-1), 4 → GND, 5 → VIN, 6 → VIN, 7 → VIN, 8 → VIN, 9 → GND, 10 → FB, 11 → GND, 12 → GND, 13 → GND, 14 → GND, 15 → GND | Primary device in power supply/switching converter/boost/tps61200 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61200/example/example_0001/README.md) |
| U3 | MIC5205(ADJ) | 1 → 5V, 2 → GND, 3 → 5V, 4 → Net-(R1-1), 5 → VCCA | Primary device in power supply/linear regulator/adjustable | [B3](../../../functional_block_power_supply_linear_regulator_adjustable/example/example_0005/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
