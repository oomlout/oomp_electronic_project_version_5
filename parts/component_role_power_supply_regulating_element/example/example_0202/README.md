<!-- atlas-category:start -->
# Regulating element · mintyboostv3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0202 · 3f79f5

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | LT1302 | 1 → GND, 2 → Net-(IC1-VC), 3 → GND, 4 → +5V, 5 → Net-(IC1-IT), 6 → BATT+, 7 → Net-(IC1-SW), 8 → GND | Primary device in power supply/switching converter/boost/lt1302 | [B1](../../../functional_block_power_supply_switching_converter_boost_lt1302/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
