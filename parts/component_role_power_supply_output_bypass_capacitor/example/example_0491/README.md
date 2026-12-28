<!-- atlas-category:start -->
# Output bypass capacitor · GNSS DAN-F10N

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0491 · c9636b

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0030/README.md) |
| C16 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0030/README.md) |
| C17 | 33pF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0030/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
