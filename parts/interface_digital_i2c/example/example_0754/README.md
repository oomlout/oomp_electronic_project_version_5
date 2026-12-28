<!-- atlas-category:start -->
# I²C · SparkFun Thing Plus - RP2350 (Ding and Dent)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0754 · b96645

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | THING_PLUS_LOGICAL | 1 → SDA, 2 → SCL | Signal names on the same connector | [B35](../../../functional_block_connector_header_thing_plus/example/example_0007/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0152/README.md) |
| U1 | RP2350A | 9 → SDA, 10 → SCL | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0005/README.md) |
| U8 | MAX17048 | 7 → SCL, 8 → SDA | Signal names on the same device | [B30](../../../functional_block_battery_fuel_gauge/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Thing Plus - RP2350 (Ding and Dent)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
