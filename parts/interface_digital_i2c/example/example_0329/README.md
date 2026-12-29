<!-- atlas-category:start -->
# I²C · adalogger featherwing

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0329 · 4f0b62

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | PCF8523T | 5 → SDA, 6 → SCL | Signal names on the same device | [B1](../../../functional_block_clock_realtime_pcf8523/example/example_0004/README.md) |
| JP1 | HEADER-1X11 | 10 → SCL, 11 → SDA | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0423/README.md) |
| MS1 | FEATHERWING_NODIM | 17 → SDA, 18 → SCL | Signal names on the same connector | [B11](../../../functional_block_connector_header_feather/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on adalogger featherwing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
