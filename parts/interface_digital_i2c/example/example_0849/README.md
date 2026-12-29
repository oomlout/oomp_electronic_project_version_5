<!-- atlas-category:start -->
# I²C · Spark Fun Mini Moto

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0849 · d5fb5a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current/README.md) · [Board pattern](../../../board_pattern_drive_motor/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | M04X2 | 3 → SDA, 4 → SDA, 5 → SCL, 6 → SCL | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_2720/README.md) |
| U1 | DRV8830 | 9 → SDA, 10 → SCL | Signal names on the same device | [B1](../../../functional_block_drive_motor_drv8830/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Mini Moto](summary.svg)](summary.svg)
<!-- atlas-category:end -->
