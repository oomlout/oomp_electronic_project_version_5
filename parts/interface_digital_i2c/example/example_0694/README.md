<!-- atlas-category:start -->
# I²C · Adafruit OPT4048 XYZ Color Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0694 · acd6e5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_opt4048_xyz_color_sensor_pcb_adafruit_opt4048_xyz_color_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_colour/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_opt4048_xyz_color_sensor_pcb_adafruit_opt4048_xyz_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0136/README.md) |
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0136/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0136/README.md) |
| R3 | 10K Pack | 6 → SDA, 7 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0215/README.md) |
| U1 | OPT4048 | 5 → SCL, 8 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_optical_opt4048/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit OPT4048 XYZ Color Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
