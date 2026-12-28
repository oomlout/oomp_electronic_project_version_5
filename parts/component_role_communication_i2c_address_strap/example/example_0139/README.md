<!-- atlas-category:start -->
# Address strap · Adafruit 2.4in TFT Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0139 · e177d4

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP_CLK1 | A1 | 1 → ADDR1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B15](../../../functional_block_configuration_address/example/example_0121/README.md) |
| ICSP_CLK2 | A0 | 1 → ADDR0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B14](../../../functional_block_configuration_address/example/example_0120/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
