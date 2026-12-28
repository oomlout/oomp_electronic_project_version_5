<!-- atlas-category:start -->
# Input bypass capacitor · mintyboostv3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0151 · 3f79f5

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → BATT+, 2 → GND | Recorded association with IC1 at VIN on BATT+ | [B1](../../../functional_block_power_supply_switching_converter_boost_lt1302/example/example_0001/README.md) |
| C3 | 220uF | + → BATT+, - → GND | Recorded association with IC1 at VIN on BATT+ | [B1](../../../functional_block_power_supply_switching_converter_boost_lt1302/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
