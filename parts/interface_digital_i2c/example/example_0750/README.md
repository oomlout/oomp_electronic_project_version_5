<!-- atlas-category:start -->
# I²C · Adafruit HMC5883 L Compass

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0750 · b879c5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_field/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X676MIL | 4 → SDA_5.0V, 5 → SCL_5.0V | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0957/README.md) |
| U1 | HMC5883L-T | 1 → SCL_3.3V, 16 → SDA_3.3V | Signal names on the same device | [B4](../../../functional_block_sensor_magnetic_hmc5883/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit HMC5883 L Compass](summary.svg)](summary.svg)
<!-- atlas-category:end -->
