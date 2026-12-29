<!-- atlas-category:start -->
# I²C · sparkfun esp32 environment sensor shield

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0013 · 0322ac

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | ESP32_THING_WO_ANT_KEEPOUT | 22 → SDA, 25 → SCL | Signal names on the same connector | [B30](../../../functional_block_connector_host_esp32/example/example_0002/README.md) |
| J13 | CONN_20NOSILK | 16 → SCL, 19 → SDA | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1332/README.md) |
| J8 | I2C_STANDARD | 3 → SDA, 4 → SCL | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_1517/README.md) |
| U1 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0010/README.md) |
| U2 | CCS811 | 9 → SDA, 10 → SCL | Signal names on the same device | [B3](../../../functional_block_sensor_environmental_ccs811/example/example_0004/README.md) |
| U3 | APDS-9301 | P4 → SCL, P5 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_optical_apds9301/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on sparkfun esp32 environment sensor shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
