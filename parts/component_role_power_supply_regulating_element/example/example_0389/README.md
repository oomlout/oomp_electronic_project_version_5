<!-- atlas-category:start -->
# Regulating element · Spark Fun Buck Boost

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0389 · 7b93a2

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current/README.md) · [Board pattern](../../../board_pattern_power_converter_buck_boost/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS63070 | P$1 → PS, P$2 → PG, P$3 → Net-(U1-VAUX), P$4 → GND, P$5 → FB, P$6 → GND, P$9 → Net-(L1-2), P$10 → GND, P$11 → Net-(L1-1), P$14 → ~{EN}, P$15 → GND, P$7/8 → VOUT, P$12/13 → VIN | Primary device in power supply/switching converter/buck boost/tps63070 | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
