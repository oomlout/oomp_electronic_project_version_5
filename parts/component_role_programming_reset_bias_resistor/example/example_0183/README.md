<!-- atlas-category:start -->
# Reset bias resistor · ESP32 Lo Ra 1 Channel Gateway

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0183 · 7c83a9

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md) · [Board pattern](../../../board_pattern_radio_gateway_lora/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RESET, 2 → 3.3V | Reset connected to 3.3V | [B1](../../../functional_block_programming_boot/example/example_0026/README.md) |
| R4 | 10k | 1 → RFM_RST, 2 → 3.3V | Reset connected to 3.3V | [B20](../../../functional_block_programming_reset_bias/example/example_0124/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
