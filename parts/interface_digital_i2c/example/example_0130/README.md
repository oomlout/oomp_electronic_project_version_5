<!-- atlas-category:start -->
# I²C · Spark Fun Micro Mod DA16200 Function

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0130 · 1c50ce

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/README.md) · [Board pattern](../../../board_pattern_radio_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 38 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD_FUNCTION_STANDARD | 19 → I2C_SDA, 21 → I2C_SCL | Signal names on the same connector | [B17](../../../functional_block_connector_micromod/example/example_0003/README.md) |
| U1 | DA16200MOD | 24 → I2C_SCL, 25 → I2C_SDA | Signal names on the same device | [B14](../../../functional_block_communication_radio_da16200/example/example_0001/README.md) |
| U4 | EEPROM | 5 → I2C_SDA, 6 → I2C_SCL | Signal names on the same device | [B20](../../../functional_block_memory_eeprom/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Micro Mod DA16200 Function](summary.svg)](summary.svg)
<!-- atlas-category:end -->
