<!-- atlas-category:start -->
# Regulating element · ESP32 Lo Ra 1 Channel Gateway

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0392 · 7c83a9

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md) · [Board pattern](../../../board_pattern_radio_gateway_lora/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 3.3V | 1 → V_USB, 2 → GND, 3 → V_USB, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0107/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
