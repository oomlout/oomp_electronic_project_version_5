<!-- atlas-category:start -->
# I²C · RGB LCD Shield Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0633 · 9e2667

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/README.md) · [Board pattern](../../../board_pattern_display_shield_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 80.772 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | MCP23017SS | 12 → SCL, 13 → SDA | Signal names on the same device | [B3](../../../functional_block_communication_io_expander_mcp23017/example/example_0005/README.md) |
| U1 | ARDUINOR3-NOIOREF-NOTEXT | SCL → SCL, SDA → SDA | Signal names on the same connector | [B6](../../../functional_block_connector_arduino/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on RGB LCD Shield Rev B](summary.svg)](summary.svg)
<!-- atlas-category:end -->
