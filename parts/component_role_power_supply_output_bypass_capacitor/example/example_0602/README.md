<!-- atlas-category:start -->
# Output bypass capacitor · sparkfun nrf52832 breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0602 · f552a2

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 2.2uF | 1 → VDD, 2 → GND | Recorded association with U1 at OUT on VDD | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0154/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
