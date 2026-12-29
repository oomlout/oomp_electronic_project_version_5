<!-- atlas-category:start -->
# I²C · Adafruit BMP180

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0817 · c88f3e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bmp180_pcb_adafruit_bmp180_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bmp180_pcb_adafruit_bmp180_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 19.177 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X570MIL | 4 → SCL_5.0V, 5 → SDA_5.0V | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_1033/README.md) |
| U3 | BMP180 | P$5 → SCL_3.3V, P$6 → SDA_3.3V | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_bmp180/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit BMP180](summary.svg)](summary.svg)
<!-- atlas-category:end -->
