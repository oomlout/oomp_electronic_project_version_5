<!-- atlas-category:start -->
# I²C · DA16200 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0841 · d1a3bf

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | THING_PLUS | 1 → I2C_SDA, 2 → I2C_SCL | Signal names on the same connector | [B36](../../../functional_block_connector_header_thing_plus/example/example_0012/README.md) |
| J3 | Qwiic | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0170/README.md) |
| U1 | DA16200MOD | 32 → I2C_SCL, 33 → I2C_SDA | Signal names on the same device | [B6](../../../functional_block_controller_module_da16200/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on DA16200 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
