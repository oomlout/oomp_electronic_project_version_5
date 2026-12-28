<!-- atlas-category:start -->
# I²C · SparkFun Portability Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1023 · fe42b9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_display/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | 1x10 | 7 → SCL, 8 → SDA | Signal names on the same connector | [B30](../../../functional_block_connector_contact/example/example_0455/README.md) |
| U2 | MAX17048 | 7 → SCL, 8 → SDA | Signal names on the same device | [B25](../../../functional_block_battery_fuel_gauge/example/example_0033/README.md) |
| U4 | PCA9554PW | 14 → SCL, 15 → SDA | Signal names on the same device | [B33](../../../functional_block_logic_io_expander/example/example_0002/README.md) |
| U5 | OLED_1.3" | 18 → SCL, 19 → SDA, 20 → SDA | Signal names on the same device | [B5](../../../functional_block_display_oled/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Portability Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
