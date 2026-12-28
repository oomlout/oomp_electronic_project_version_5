<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Power Boost 500 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0415 · ab4e62

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_boost/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 2.2uF | 1 → 5.0V, 2 → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0002/README.md) |
| C5 | 100uF/6V | + → 5.0V, - → GND | Recorded association with U1 at VOUT on 5.0V | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
