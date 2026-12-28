<!-- atlas-category:start -->
# I²C · Adafruit INA237 Power Monitor PCB

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0458 · 717cfa

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina237_power_monitor_pcb_adafruit_ina237_power_monitor_pcb_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0139/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina237_power_monitor_pcb_adafruit_ina237_power_monitor_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0125/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0125/README.md) |
| IC1 | INA237 | 4 → SDA, 5 → SCL | Signal names on the same device | [B5](../../../functional_block_sensor_current_ina237/example/example_0001/README.md) |
| JP2 | HEADER-1X870MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0125/README.md) |
| R6 | 10K Pack | 1 → SCL, 2 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0188/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit INA237 Power Monitor PCB](summary.svg)](summary.svg)
<!-- atlas-category:end -->
