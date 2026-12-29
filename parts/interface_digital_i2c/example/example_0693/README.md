<!-- atlas-category:start -->
# I²C · Qwiic BME688

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0693 · acbc76

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_environmental_sensor_bme688_qwiic_bme688_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_environmental_sensor_bme688_qwiic_bme688_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_RA | 3 → SDI/SDA, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0140/README.md) |
| J3 | CONN_06NO_SILK_NO_POP | 1 → SCL/SCK, 2 → SDI/SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0140/README.md) |
| J4 | QWIIC_RA | 3 → SDI/SDA, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0140/README.md) |
| U1 | BME688LGA | 3 → SDI/SDA, 4 → SCL/SCK | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_bme688/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic BME688](summary.svg)](summary.svg)
<!-- atlas-category:end -->
