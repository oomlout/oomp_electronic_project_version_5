<!-- atlas-category:start -->
# UART · Qwiic Spectral Sensor AS7265x

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0092 · 2e133d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.5599 × 40.6399 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_CONNECTORJS-1MM | 3 → TX/SDA, 4 → RX/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0046/README.md) |
| J2 | Serial Interface | 2 → TX/SDA, 3 → RX/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0046/README.md) |
| J4 | QWIIC_CONNECTORJS-1MM | 3 → TX/SDA, 4 → RX/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0046/README.md) |
| J8 | PTH | 3 → TX/SDA, 4 → RX/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0046/README.md) |
| U1 | AS72651 | 11 → RX/SCL, 12 → TX/SDA | Signal names on the same device | [B10](../../../functional_block_sensor_optical_as72651/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Qwiic Spectral Sensor AS7265x](summary.svg)](summary.svg)
<!-- atlas-category:end -->
