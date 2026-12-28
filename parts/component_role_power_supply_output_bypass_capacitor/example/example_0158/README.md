<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Tranceiver Breakout n RF24 L01

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0158 · 40cc16

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_spark_fun_tranceiver_breakout_n_rf24_l01_current/README.md) · [Board pattern](../../../board_pattern_radio_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_spark_fun_tranceiver_breakout_n_rf24_l01_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | A → VCC, C → GND | Recorded association with U2 at OUT on VCC | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0059/README.md) |
| C8 | 10nF | 1 → GND, 2 → VCC | Recorded association with U2 at OUT on VCC | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0059/README.md) |
| C9 | 1nF | 1 → GND, 2 → VCC | Recorded association with U2 at OUT on VCC | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0059/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
