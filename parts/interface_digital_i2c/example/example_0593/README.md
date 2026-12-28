<!-- atlas-category:start -->
# I²C · Datalogger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0593 · 92bf95

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 69.1388 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | rtc pins | 1 → RTC_SCL, 2 → RTC_SDA | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_0723/README.md) |
| IC2 | DS1307 | 5 → RTC_SDA, 6 → RTC_SCL | Signal names on the same device | [B1](../../../functional_block_clock_realtime_ds1307/example/example_0004/README.md) |
| JP9 | PINHD-1X6B | 5 → RTC_SDA, 6 → RTC_SCL | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_0720/README.md) |
| U$1 | ARDUINODUEMILANOVE-NOHOLES | A4 → RTC_SDA, A5 → RTC_SCL | Signal names on the same connector | [B8](../../../functional_block_connector_arduino/example/example_0016/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Datalogger Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
