<!-- atlas-category:start -->
# Output bypass capacitor · Blue SMi RF Chip Ant

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0193 · 4cdfb9

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/README.md) · [Board pattern](../../../board_pattern_radio_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | A → 3.3V, C → GND | Recorded association with U3 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0064/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
