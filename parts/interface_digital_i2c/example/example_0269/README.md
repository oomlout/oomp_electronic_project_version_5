<!-- atlas-category:start -->
# I²C · Qwiic Mux

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0269 · 40c8f9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 54.61 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → SDA0, 4 → SCL0 | Signal names on the same connector | [B9](../../../functional_block_connector_i2c_qwiic/example/example_0063/README.md) |
| J10 | QWIIC_RIGHT_ANGLE | 3 → SDA3, 4 → SCL3 | Signal names on the same connector | [B10](../../../functional_block_connector_i2c_qwiic/example/example_0064/README.md) |
| J2 | SMD | 3 → MAIN_SDA, 4 → MAIN_SCL | Signal names on the same connector | [B17](../../../functional_block_connector_i2c_qwiic/example/example_0071/README.md) |
| J23 | QWIIC_RIGHT_ANGLE | 3 → SDA4, 4 → SCL4 | Signal names on the same connector | [B11](../../../functional_block_connector_i2c_qwiic/example/example_0065/README.md) |
| J24 | QWIIC_RIGHT_ANGLE | 3 → SDA5, 4 → SCL5 | Signal names on the same connector | [B12](../../../functional_block_connector_i2c_qwiic/example/example_0066/README.md) |
| J25 | QWIIC_RIGHT_ANGLE | 3 → SDA6, 4 → SCL6 | Signal names on the same connector | [B13](../../../functional_block_connector_i2c_qwiic/example/example_0067/README.md) |
| J26 | QWIIC_RIGHT_ANGLE | 3 → SDA7, 4 → SCL7 | Signal names on the same connector | [B14](../../../functional_block_connector_i2c_qwiic/example/example_0068/README.md) |
| J3 | SMD | 3 → MAIN_SDA, 4 → MAIN_SCL | Signal names on the same connector | [B17](../../../functional_block_connector_i2c_qwiic/example/example_0071/README.md) |
| J8 | QWIIC_RIGHT_ANGLE | 3 → SDA1, 4 → SCL1 | Signal names on the same connector | [B15](../../../functional_block_connector_i2c_qwiic/example/example_0069/README.md) |
| J9 | QWIIC_RIGHT_ANGLE | 3 → SDA2, 4 → SCL2 | Signal names on the same connector | [B16](../../../functional_block_connector_i2c_qwiic/example/example_0070/README.md) |
| U2 | PCA9548A | 4 → SDA0, 5 → SCL0, 6 → SDA1, 7 → SCL1, 8 → SDA2, 9 → SCL2, 10 → SDA3, 11 → SCL3, 13 → SDA4, 14 → SCL4, 15 → SDA5, 16 → SCL5, 17 → SDA6, 18 → SCL6, 19 → SDA7, 20 → SCL7, 22 → MAIN_SCL, 23 → MAIN_SDA | Signal names on the same device | [B23](../../../functional_block_communication_i2c_multiplexer_pca9548a/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic Mux](summary.svg)](summary.svg)
<!-- atlas-category:end -->
