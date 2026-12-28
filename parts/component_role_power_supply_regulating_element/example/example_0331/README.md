<!-- atlas-category:start -->
# Regulating element · Li Power Boost Converter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0331 · 69fea7

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS61200 | 1 → Net-(U1-VAUX), 2 → VCC, 3 → Net-(L1-1), 4 → GND, 5 → VIN, 6 → VIN, 7 → UVLO, 8 → VIN, 9 → GND, 10 → FB, 11 → GND, 12 → GND, 13 → GND, 14 → GND, 15 → GND | Primary device in power supply/switching converter/boost/tps61200 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61200/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
