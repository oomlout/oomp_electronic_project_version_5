<!-- atlas-category:start -->
# I²C · Adafruit OLED Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0242 · 39d4fe

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_oled_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_oled_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0322/README.md) |
| LCD1 | OLED 128x32 | 10 → SCL, 11 → SDA | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0005/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_feather/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit OLED Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
