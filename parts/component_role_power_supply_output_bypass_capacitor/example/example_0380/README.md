<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Power Boost 1000 Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0380 · 9ee84d

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 2.2uF | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61030/example/example_0001/README.md) |
| C3 | 100uF | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61030/example/example_0001/README.md) |
| C6 | 100uF | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61030/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
