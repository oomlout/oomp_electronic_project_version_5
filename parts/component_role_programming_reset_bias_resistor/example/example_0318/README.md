<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Transceiver Breakout NRF24 LU1

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0318 · df1f47

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/README.md) · [Board pattern](../../../board_pattern_radio_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_lu1_rp_sma_spark_fun_transceiver_breakout_nrf24_lu1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10k | 1 → VCC, 2 → /RESET | Reset connected to VCC | [B20](../../../functional_block_programming_reset_bias/example/example_0166/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
