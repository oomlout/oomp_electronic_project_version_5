<!-- atlas-category:start -->
# I²C · Adafruit 128x64 OLED Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0722 · b35e43

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_i2c/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| MS1 | FEATHERWING_NODIM | 17 → SDA, 18 → SCL | Signal names on the same connector | [B9](../../../functional_block_connector_feather/example/example_0022/README.md) |
| OLED1 | OLED_128X64_SH1107 | 10 → SCL, 11 → SDA | Signal names on the same device | [B2](../../../functional_block_display_panel_sh1107/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 128x64 OLED Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
