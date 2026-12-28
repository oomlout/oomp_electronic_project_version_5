<!-- atlas-category:start -->
# I²C · weather bit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0298 · 489b92

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_bit_weather_bit_weather_bit_current/README.md) · [Board pattern](../../../board_pattern_host_shield_microbit_weather/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_bit_weather_bit_weather_bit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J8 | Qwiic (vertical) | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0075/README.md) |
| J9 | 1X04_SMD_STRAIGHT_COMBO | 1 → SCL, 2 → SDA, 1-2 → SCL, 2-2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0075/README.md) |
| U1 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0012/README.md) |
| U2 | micro:bit | P$33 → SCL, P$34 → SDA | Signal names on the same connector | [B43](../../../functional_block_connector_host_microbit/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on weather bit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
