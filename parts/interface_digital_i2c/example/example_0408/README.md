<!-- atlas-category:start -->
# I²C · Spark Fun STM32 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0408 · 6411bb

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | QWIIC_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0094/README.md) |
| J4 | CONN_12SM_SQ_NO_SILK | 1 → SDA, 2 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0094/README.md) |
| U4 | STM32F405RGT6 | 58 → SCL, 59 → SDA | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun STM32 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
