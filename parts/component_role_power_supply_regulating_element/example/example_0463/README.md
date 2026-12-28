<!-- atlas-category:start -->
# Regulating element · Spark Fun Mini FET Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0463 · 939aad

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_mini_fet_shield_spark_fun_mini_fet_shield_current/README.md) · [Board pattern](../../../board_pattern_driver_shield_mosfet/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mini_fet_shield_spark_fun_mini_fet_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS61200 | 1 → Net-(U1-VAUX), 2 → VCC, 3 → Net-(U1-L), 4 → GND, 5 → Net-(C3-+), 6 → Net-(C3-+), 7 → Net-(C3-+), 8 → Net-(C3-+), 9 → GND, 10 → Net-(U1-FB) | Primary device in power supply/switching converter/boost | [B1](../../../functional_block_power_supply_switching_converter_boost/example/example_0013/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
