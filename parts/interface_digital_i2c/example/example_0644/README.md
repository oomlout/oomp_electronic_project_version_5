<!-- atlas-category:start -->
# I²C · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0644 · a081ce

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J6 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0080/README.md) |
| J7 | CAMERA-HIMAXBOTTOM-CONTACT | 21 → SCL, 22 → SDA | Signal names on the same connector | [B28](../../../functional_block_connector_fpc/example/example_0021/README.md) |
| U2 | ARTEMIS_MODULESMD | D8 → SCL, D9 → SDA | Signal names on the same device | [B10](../../../functional_block_controller_module_artemis/example/example_0009/README.md) |
| U3 | LIS2DH12 | 1 → SCL, 4 → SDA | Signal names on the same device | [B13](../../../functional_block_sensor_motion_lis2dh12/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Artemis Dev Kit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
