<!-- atlas-category:start -->
# I²C · Qwiic PIR

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0971 · f3fad8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_pir_qwiic_pir_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_presence/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_pir_qwiic_pir_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JUMPER-SMT_3_2-NC_TRACE_SILK | 1 → SCL_PU1, 3 → SDA_PU1 | Signal names on the same device | [B4](../../../functional_block_communication_i2c_pullups/example/example_0134/README.md) |
| J1 | CONN_041X04_NO_SILK | 1 → SCL, 2 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0189/README.md) |
| J2 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0189/README.md) |
| J3 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0189/README.md) |
| J7 | ISP | 3 → SCL, 4 → SDA | Signal names on the same connector | [B10](../../../functional_block_programming_isp/example/example_0031/README.md) |
| U4 | ATTINY84-ARDUINO | 7 → SDA, 9 → SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic PIR](summary.svg)](summary.svg)
<!-- atlas-category:end -->
