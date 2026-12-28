<!-- atlas-category:start -->
# I²C · Spark Fun GNSS NEO M9 N

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0993 · f8875f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37.495 × 64.9478 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD_FUNCTION_STANDARD | 19 → SDA, 21 → SCL | Signal names on the same connector | [B24](../../../functional_block_connector_card_edge_micromod/example/example_0007/README.md) |
| R13 | 33 | P3 → SCL_LV, P4 → SDA_LV, P5 → SDA/SPI_~{CS}, P6 → SCL/SCK | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0379/README.md) |
| U$15 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 1 → SDA/SPI_~{CS}, 4 → SCL/SCK | Signal names on the same device | [B19](../../../functional_block_analog_switch/example/example_0014/README.md) |
| U$8 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 1 → SDA/SPI_~{CS}, 2 → SDA, 3 → SCL, 4 → SCL/SCK | Signal names on the same device | [B20](../../../functional_block_analog_switch/example/example_0015/README.md) |
| U1 | U-BLOX_NEO-M9N | 18 → SDA_LV, 19 → SCL_LV | Signal names on the same device | [B22](../../../functional_block_communication_gnss/example/example_0026/README.md) |
| U3 | EEPROM | 5 → SDA, 6 → SCL | Signal names on the same device | [B29](../../../functional_block_memory_eeprom/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun GNSS NEO M9 N](summary.svg)](summary.svg)
<!-- atlas-category:end -->
