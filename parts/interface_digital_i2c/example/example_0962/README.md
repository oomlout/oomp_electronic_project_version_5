<!-- atlas-category:start -->
# I²C · Adafruit BNO055 and BMP280 BFF

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0962 · f03a49

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0308/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 20.701 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X7_CASTEL | 5 → SDA, 6 → SCL, 5C → SDA, 6C → SCL | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1204/README.md) |
| U$5 | IC1 | 19 → SCL, 20 → SDA | Signal names on the same device | [B3](../../../functional_block_sensor_motion_bno055/example/example_0003/README.md) |
| U1 | BMP280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bmp280/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit BNO055 and BMP280 BFF](summary.svg)](summary.svg)
<!-- atlas-category:end -->
