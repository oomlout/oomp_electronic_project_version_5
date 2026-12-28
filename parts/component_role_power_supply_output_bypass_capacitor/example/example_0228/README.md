<!-- atlas-category:start -->
# Output bypass capacitor · Single Supply Logic Level Converter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0228 · 5c63b8

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 22uF | 1 → 5V, 2 → GND | Recorded association with U2 at VOUT on 5V | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61200/example/example_0001/README.md) |
| C7 | 10uF | + → VCCA, - → GND | Recorded association with U3 at OUT on VCCA | [B3](../../../functional_block_power_supply_linear_regulator_adjustable/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
