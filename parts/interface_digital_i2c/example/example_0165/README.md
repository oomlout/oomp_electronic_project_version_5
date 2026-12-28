<!-- atlas-category:start -->
# I²C · adafruit rgblcdplate

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0165 · 265590

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_16x2_lcd_pi_plate_adafruit_rgblcdplate_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_16x2_lcd_pi_plate_adafruit_rgblcdplate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85 × 56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | MCP23017SP2 | 12 → SCL, 13 → SDA | Signal names on the same device | [B3](../../../functional_block_communication_io_expander_mcp23017/example/example_0001/README.md) |
| U$4 | RASPBERRYPI_BB | 3 → SDA, 5 → SCL | Signal names on the same connector | [B7](../../../functional_block_connector_host_raspberry_pi/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on adafruit rgblcdplate](summary.svg)](summary.svg)
<!-- atlas-category:end -->
