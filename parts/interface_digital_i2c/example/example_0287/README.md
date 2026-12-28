<!-- atlas-category:start -->
# I²C · Adafruit Pi Cowbell Adalogger

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0287 · 45a2c8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_adalogger_pcb_adafruit_pi_cowbell_adalogger_current/README.md) · [Board pattern](../../../board_pattern_host_shield_datalogger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_adalogger_pcb_adafruit_pi_cowbell_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_THM | 6 → SDA, 7 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_pico/example/example_0003/README.md) |
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0062/README.md) |
| IC1 | RTC_PCF8523/T | 5 → SDA, 6 → SCL | Signal names on the same device | [B1](../../../functional_block_clock_realtime_pcf8523/example/example_0003/README.md) |
| JP3 | HEADER-1X15 | 9 → SCL, 10 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0062/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Pi Cowbell Adalogger](summary.svg)](summary.svg)
<!-- atlas-category:end -->
