<!-- atlas-category:start -->
# Output bypass capacitor · Gemma M0 Py Con

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0414 · ab3b8c

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_circuit_python_badge_readme_gemma_m0_py_con_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_circuit_python_badge_readme_gemma_m0_py_con_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0062/README.md) |
| C8 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0062/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
