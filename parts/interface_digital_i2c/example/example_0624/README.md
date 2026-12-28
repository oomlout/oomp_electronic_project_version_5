<!-- atlas-category:start -->
# I²C · Adafrruit PCF8523 QT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0624 · 9af218

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafrruit_pcf8523_qt_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafrruit_pcf8523_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0123/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0123/README.md) |
| IC1 | RTC_PCF8523T | 5 → SDA, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_clock_realtime_pcf8523/example/example_0006/README.md) |
| JP2 | HEADER-1X570MIL | 2 → SDA, 3 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0123/README.md) |
| R1 | 10K | 3 → SDA, 4 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0184/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafrruit PCF8523 QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
