<!-- atlas-category:start -->
# I²C · Adafruit Feather RP2040 DVI

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0319 · 4cf6f1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QTRA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |
| IC1 | RP2040_QFN56 | 4 → SDA, 5 → SCL | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_rp2040/example/example_0010/README.md) |
| JP3 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |
| Q2 | BSS138 | 1 → SCL, 3 → SDA_5V, 4 → SDA, 6 → SCL_5V | Signal names on the same device | [B8](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0017/README.md) |
| X2 | 47151-0001 | 15 → SCL_5V, 16 → SDA_5V | Signal names on the same connector | [B31](../../../functional_block_connector_hdmi/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Feather RP2040 DVI](summary.svg)](summary.svg)
<!-- atlas-category:end -->
