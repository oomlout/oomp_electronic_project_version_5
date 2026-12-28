<!-- atlas-category:start -->
# I²C · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0806 · c6430b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | THING_PLUS_LOGICAL | 1 → SDA/D15, 2 → SCL/D16 | Signal names on the same connector | [B45](../../../functional_block_connector_header_thing_plus/example/example_0010/README.md) |
| J3 | QWIIC_RA | 3 → SDA/D15, 4 → SCL/D16 | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0159/README.md) |
| U1 | R7FA6M5 | 1 → SCL/D16, 2 → SDA/D15 | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| U7 | MAX17048 | 7 → SCL/D16, 8 → SDA/D15 | Signal names on the same device | [B33](../../../functional_block_battery_fuel_gauge/example/example_0027/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Thing Plus - RA6M5](summary.svg)](summary.svg)
<!-- atlas-category:end -->
