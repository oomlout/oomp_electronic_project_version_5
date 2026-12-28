<!-- atlas-category:start -->
# UART · Spark Fun GNSS NEO M9 N

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0511 · f8875f

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37.495 × 64.9478 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD_FUNCTION_STANDARD | 13 → TXO, 15 → RXI | Signal names on the same connector | [B24](../../../functional_block_connector_card_edge_micromod/example/example_0007/README.md) |
| R13 | 33 | P7 → TXO/POCI, P8 → RXI/PICO | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0379/README.md) |
| U$15 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 8 → TXO/POCI, 11 → RXI/PICO | Signal names on the same device | [B19](../../../functional_block_analog_switch/example/example_0014/README.md) |
| U$8 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 8 → TXO/POCI, 9 → TXO, 10 → RXI, 11 → RXI/PICO | Signal names on the same device | [B20](../../../functional_block_analog_switch/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun GNSS NEO M9 N](summary.svg)](summary.svg)
<!-- atlas-category:end -->
