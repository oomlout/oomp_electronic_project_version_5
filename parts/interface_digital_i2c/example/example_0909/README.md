<!-- atlas-category:start -->
# I²C · Adafruit VCNL4020 Proximity and Light Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0909 · e418fa

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_vcnl4020_proximity_and_light_sensor_pcb_adafruit_vcnl4020_proximity_and_light_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_proximity/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_vcnl4020_proximity_and_light_sensor_pcb_adafruit_vcnl4020_proximity_and_light_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| JP1 | HEADER-1X670MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| R3 | 4.7K Pack | 6 → SDA, 7 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0277/README.md) |
| U1 | VCNL4020-GS08 | 2 → SDA, 4 → SCL | Signal names on the same device | [B4](../../../functional_block_sensor_optical_vcnl4020/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit VCNL4020 Proximity and Light Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
