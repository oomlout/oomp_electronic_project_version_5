<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Verter TPS63060 2 A Boost Buck

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0136 · 35dcd4

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/README.md) · [Board pattern](../../../board_pattern_power_converter_buck_boost/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 22uF/10V X5R | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63060/example/example_0001/README.md) |
| C6 | 22uF/10V X5R | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63060/example/example_0001/README.md) |
| C7 | 22uF/10V X5R | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63060/example/example_0001/README.md) |
| C8 | 1uF/10V X5R | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63060/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
