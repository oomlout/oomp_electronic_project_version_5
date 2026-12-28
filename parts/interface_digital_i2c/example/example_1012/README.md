<!-- atlas-category:start -->
# I²C · Adafruit DS3231 Pi RTC

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1012 · fc2ba5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_rtc_ds3231_pcb_adafruit_ds3231_pi_rtc_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_rtc_ds3231_pcb_adafruit_ds3231_pi_rtc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 19.9907 × 21.209 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | DS3231/SO | 15 → SDA, 16 → SCL | Signal names on the same device | [B1](../../../functional_block_clock_realtime_ds3231/example/example_0004/README.md) |
| RPI1 | RASPBERRYPI_2X3 | 3 → SDA, 5 → SCL, 3' → SDA, 5' → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_host_raspberry_pi/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DS3231 Pi RTC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
