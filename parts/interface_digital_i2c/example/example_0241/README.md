<!-- atlas-category:start -->
# I²C · Spark Fun Thing Plus NINA B306

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0241 · 39c3ab

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nina_b306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 66.04 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JUMPER-SMT_3_2-NC_TRACE_SILK | 1 → SDA_PU_PWR, 3 → SCL_PU_PWR | Signal names on the same device | [B4](../../../functional_block_communication_i2c_pullups/example/example_0154/README.md) |
| J2 | THING_PLUS_LOGICAL | 1 → IO43/SDA, 2 → IO42/SCL | Signal names on the same connector | [B30](../../../functional_block_connector_header_thing_plus/example/example_0003/README.md) |
| J6 | QWIIC_RA | 3 → IO43/SDA, 4 → IO42/SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0057/README.md) |
| U2 | U-BLOX_NINA_B306 | 42 → IO42/SCL, 43 → IO43/SDA | Signal names on the same device | [B8](../../../functional_block_controller_module_nina_b306/example/example_0001/README.md) |
| U5 | MAX17048 | 7 → IO42/SCL, 8 → IO43/SDA | Signal names on the same device | [B25](../../../functional_block_battery_fuel_gauge/example/example_0016/README.md) |
| U6 | ISM330DHCX | P13 → IO42/SCL, P14 → IO43/SDA | Signal names on the same device | [B11](../../../functional_block_sensor_motion_ism330/example/example_0002/README.md) |
| U7 | BME280 | 3 → IO43/SDA, 4 → IO42/SCL | Signal names on the same device | [B10](../../../functional_block_sensor_environmental_bme280/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Thing Plus NINA B306](summary.svg)](summary.svg)
<!-- atlas-category:end -->
