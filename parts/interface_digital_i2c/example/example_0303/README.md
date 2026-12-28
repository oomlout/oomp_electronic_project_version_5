<!-- atlas-category:start -->
# I²C · ESP32 Function

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0303 · 49ad4d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 64.9854 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD_FUNCTION_STANDARD | 19 → I2C_SDA, 21 → I2C_SCL | Signal names on the same connector | [B10](../../../functional_block_connector_micromod/example/example_0005/README.md) |
| U1 | EEPROM | 5 → I2C_SDA, 6 → I2C_SCL | Signal names on the same device | [B12](../../../functional_block_memory_eeprom/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ESP32 Function](summary.svg)](summary.svg)
<!-- atlas-category:end -->
