<!-- atlas-category:start -->
# Regulating element · Adafruit Verter TPS63060 2 A Boost Buck

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0178 · 35dcd4

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/README.md) · [Board pattern](../../../board_pattern_power_converter_buck_boost/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS63060 | 1 → Net-(L1-1), 2 → VIN, 3 → ENABLE, 4 → PS, 5 → PG, 6 → Net-(U1-VAUX), 7 → GND, 8 → Net-(U1-FB), 9 → 5.0V, 10 → Net-(L1-2), THERMAL@1 → GND, THERMAL@5 → GND, THERMAL@6 → GND, THERMAL@7 → GND, THERMAL@8 → GND, THERMAL@9 → GND, THERMAL@10 → GND, THERMAL@11 → GND, THERMAL@12 → GND, THERMAL@13 → GND, THERMAL@14 → GND | Primary device in power supply/switching converter/buck boost/tps63060 | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63060/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
