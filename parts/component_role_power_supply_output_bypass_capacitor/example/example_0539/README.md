<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Transceiver Breakout NRF24 LU1

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0539 · df1f47

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/README.md) · [Board pattern](../../../board_pattern_radio_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → VCC, C → GND | Recorded association with U1 at OUT on VCC | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0115/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
