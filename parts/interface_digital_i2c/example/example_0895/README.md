<!-- atlas-category:start -->
# I²C · Adafruit 2.4in TFT Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0895 · e177d4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.578 × 64.77 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| IC1 | TSC2007PW | 11 → SDA, 12 → SCL | Signal names on the same device | [B23](../../../functional_block_input_touch_tsc2007/example/example_0003/README.md) |
| MS2 | FEATHERWING_SMTDUAL | 17 → SDA, 18 → SCL, 17' → SDA, 18' → SCL | Signal names on the same connector | [B20](../../../functional_block_connector_feather/example/example_0029/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 2.4in TFT Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
