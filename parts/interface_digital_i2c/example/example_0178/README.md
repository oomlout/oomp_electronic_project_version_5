<!-- atlas-category:start -->
# I²C · Adafruit 3.5 inch 480x320 Capacitive Touch Display

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0178 · 295755

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 66.04 × 96.52 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X20ROUND | 10 → CTP_SCL_5V, 11 → CTP_SDA_5V | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0211/README.md) |
| JP2 | HEADER-1X20ROUND | 13 → CTP_SDA_5V, 14 → CTP_SCL_5V | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_0212/README.md) |
| X1 | EYE_SPI_DISPLAY_FLIP | 13 → CTP_SCL_5V, 14 → CTP_SDA_5V | Signal names on the same connector | [B15](../../../functional_block_connector_flex/example/example_0002/README.md) |
| X2 | DISP_LCD_3.5IN_320X480CTP_50PIN | 44 → CTP_SCL_3V, 45 → CTP_SDA_3V | Signal names on the same connector | [B4](../../../functional_block_display_panel/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 3.5 inch 480x320 Capacitive Touch Display](summary.svg)](summary.svg)
<!-- atlas-category:end -->
