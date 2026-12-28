<!-- atlas-category:start -->
# Regulating element · Adafruit Power Boost 500 Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0532 · a88429

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TPS61090RSAR | 1 → 5.0V, 3 → Net-(L1-2), 4 → Net-(L1-2), 5 → GND, 6 → GND, 7 → GND, 8 → VBAT, 9 → Net-(U1-LBI), 10 → GND, 11 → ENABLE, 12 → LBO, 13 → GND, 14 → Net-(U1-FB), 15 → 5.0V, 16 → 5.0V, P$18 → GND, P$19 → GND, P$20 → GND, P$21 → GND, P$22 → GND, THERMAL → GND | Primary device in power supply/switching converter/boost/tps61090 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
