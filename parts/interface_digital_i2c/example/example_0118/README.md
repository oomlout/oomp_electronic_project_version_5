<!-- atlas-category:start -->
# I²C · Spark Fun Micro Mod GNSS Function Board ZED F9 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0118 · 199a35

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37.495 × 65 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | MICROMOD_FUNCTION_STANDARD | 19 → MM_SDA, 21 → MM_SCL | Signal names on the same connector | [B51](../../../functional_block_connector_card_edge_micromod/example/example_0003/README.md) |
| U3 | EEPROM | 5 → MM_SDA, 6 → MM_SCL | Signal names on the same device | [B67](../../../functional_block_memory_eeprom/example/example_0005/README.md) |
| U4 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 1 → ZED_SDA/~{CS}, 2 → MM_SDA, 3 → MM_SCL, 4 → ZED_SCL/SCK | Signal names on the same device | [B38](../../../functional_block_analog_switch/example/example_0004/README.md) |
| U5 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 1 → ZED_SDA/~{CS}, 4 → ZED_SCL/SCK | Signal names on the same device | [B39](../../../functional_block_analog_switch/example/example_0005/README.md) |
| U8 | U-BLOX_ZED-F9P | 44 → ZED_SDA/~{CS}, 45 → ZED_SCL/SCK | Signal names on the same device | [B44](../../../functional_block_communication_gnss/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Micro Mod GNSS Function Board ZED F9 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->
