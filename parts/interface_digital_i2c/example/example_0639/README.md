<!-- atlas-category:start -->
# I²C · Adafruit 2.8 inch TFT w Capacitive Touch

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0639 · 9f757f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_with_capacitive_touch_pcb_adafruit_2_8_inch_tft_w_capacitive_touch_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_parallel_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_with_capacitive_touch_pcb_adafruit_2_8_inch_tft_w_capacitive_touch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 62.484 × 81.28 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X20ROUND | 10 → SCL_5V, 11 → SDA_5V | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0771/README.md) |
| JP2 | HEADER-1X20ROUND | 13 → SDA_5V, 14 → SCL_5V | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_0772/README.md) |
| U$10 | 2.8" CTP ILI9341 | 44 → SCL_3V, 45 → SDA_3V | Signal names on the same device | [B9](../../../functional_block_display_panel_ili9341/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 2.8 inch TFT w Capacitive Touch](summary.svg)](summary.svg)
<!-- atlas-category:end -->
