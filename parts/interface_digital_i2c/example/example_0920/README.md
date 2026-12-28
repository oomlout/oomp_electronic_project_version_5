<!-- atlas-category:start -->
# I²C · Adafruit STEMMA Soil Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0920 · e56f1b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0298/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 13.97 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATSAMD10D14A | 15 → SDA_3V, 16 → SCL_3V | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsamd10d14a/example/example_0001/README.md) |
| Q3 | 2N7002D | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| R6 | 10K | 4 → SCL_3V, 6 → SCL, 7 → SDA, 8 → SDA_3V | Signal names on the same device | [B1](../../../functional_block_configuration_resistor_network/example/example_0196/README.md) |
| X1 | STEMMA_I2C_RASMT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_i2c/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit STEMMA Soil Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
