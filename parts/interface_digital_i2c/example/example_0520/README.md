<!-- atlas-category:start -->
# I²C · Qwiic Spectral Sensor AS726x

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0520 · 80ec79

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as726_x_qwiic_spectral_sensor_as726x_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as726_x_qwiic_spectral_sensor_as726x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic Right Angle | 3 → TX/SDA, 4 → RX/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0112/README.md) |
| J2 | Serial Interface | RXI → TX/SDA, TXO → RX/SCL | Signal names on the same connector | [B8](../../../functional_block_connector_contact/example/example_0284/README.md) |
| J4 | Qwiic Right Angle | 3 → TX/SDA, 4 → RX/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0112/README.md) |
| J8 | I2C_STANDARD_NO_SILK | 3 → TX/SDA, 4 → RX/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0112/README.md) |
| U1 | IR | 11 → RX/SCL, 12 → TX/SDA | Signal names on the same device | [B3](../../../functional_block_sensor_optical_as726x/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic Spectral Sensor AS726x](summary.svg)](summary.svg)
<!-- atlas-category:end -->
