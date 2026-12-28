<!-- atlas-category:start -->
# I²C · Micro Mod Weather Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0367 · 58bfda

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 67.31 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J14 | I2C_STANDARD_NO_SILK | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| J15 | MICROMOD-2222-C | 12 → I2C_SDA, 14 → I2C_SCL | Signal names on the same connector | [B52](../../../functional_block_connector_socket_micromod/example/example_0005/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| U1 | BME280 | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same device | [B8](../../../functional_block_sensor_environmental_bme280/example/example_0013/README.md) |
| U2 | VEML6075 | 2 → I2C_SDA, 3 → I2C_SCL | Signal names on the same device | [B9](../../../functional_block_sensor_optical_veml6075/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Micro Mod Weather Carrier](summary.svg)](summary.svg)
<!-- atlas-category:end -->
