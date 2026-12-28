<!-- atlas-category:start -->
# I²C · Adafruit PCF8523 RTC HVSON

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0821 · c93838

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafruit_pcf8523_rtc_hvson_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafruit_pcf8523_rtc_hvson_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21.59 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | RTC_PCF8523/T | 5 → SDA, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_clock_realtime_pcf8523/example/example_0007/README.md) |
| IC2 | RTC_PCF8523/TK | 5 → SDA, 6 → SCL | Signal names on the same device | [B4](../../../functional_block_clock_realtime_pcf8523/example/example_0008/README.md) |
| JP2 | HEADER-1X576MIL | 2 → SCL, 3 → SDA | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0240/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit PCF8523 RTC HVSON](summary.svg)](summary.svg)
<!-- atlas-category:end -->
