<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit n RF52840 Bluefruit Feather Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0559 · e43785

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0007/README.md) |
| C5 | 10uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0007/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
