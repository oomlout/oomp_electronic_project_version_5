<!-- atlas-category:start -->
# Address strap · Adafruit TFT 2.8in Resistive Touchshield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0052 · 5e9daf

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP_CLK1 | A1 | 1 → 3.3V, 2 → ADDR1 | Address selector candidate. Verify input function and jumper state | [B22](../../../functional_block_configuration_address/example/example_0037/README.md) |
| ICSP_CLK2 | A0 | 1 → 3.3V, 2 → ADDR0 | Address selector candidate. Verify input function and jumper state | [B21](../../../functional_block_configuration_address/example/example_0036/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
