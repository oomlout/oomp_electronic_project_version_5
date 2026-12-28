<!-- atlas-category:start -->
# I²C bus pull-up resistor · ESP32 Lo Ra 1 Channel Gateway

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0235 · 7c83a9

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md) · [Board pattern](../../../board_pattern_radio_gateway_lora/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 2.2k | 1 → SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0225/README.md) |
| R9 | 2.2k | 1 → SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0225/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
