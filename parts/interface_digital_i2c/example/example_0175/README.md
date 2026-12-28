<!-- atlas-category:start -->
# I²C · RP2040 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0175 · 27c9b5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | Qwiic | 3 → I2C1_SDA, 4 → I2C1_SCL/GPIO23 | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0135/README.md) |
| J8 | CONN_12NO_SILK | 11 → I2C1_SCL/GPIO23, 12 → I2C1_SDA | Signal names on the same connector | [B31](../../../functional_block_connector_header_thing_plus/example/example_0005/README.md) |
| U2 | MAX17048 | 7 → I2C1_SCL/GPIO23, 8 → I2C1_SDA | Signal names on the same device | [B27](../../../functional_block_battery_fuel_gauge/example/example_0013/README.md) |
| U5 | RP2040 | 8 → I2C1_SDA, 9 → I2C1_SCL/GPIO23, 35 → I2C1_SCL/GPIO23 | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on RP2040 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
