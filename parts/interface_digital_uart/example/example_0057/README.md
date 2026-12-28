<!-- atlas-category:start -->
# UART · Spark Fun Micro Mod GNSS Function Board ZED F9 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0057 · 199a35

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37.495 × 65 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | 455-1750-1-ND | 1 → RX2/RTCM, 2 → TX2/RTCM | Signal names on the same connector | [B53](../../../functional_block_connector_header/example/example_1502/README.md) |
| J2 | MICROMOD_FUNCTION_STANDARD | 13 → MM_TX, 15 → MM_RX, 47 → TX_READY | Signal names on the same connector | [B51](../../../functional_block_connector_card_edge_micromod/example/example_0003/README.md) |
| U4 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 8 → ZED_TX/POCI, 9 → MM_TX, 10 → MM_RX, 11 → ZED_RX/PICO | Signal names on the same device | [B38](../../../functional_block_analog_switch/example/example_0004/README.md) |
| U5 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 8 → ZED_TX/POCI, 11 → ZED_RX/PICO | Signal names on the same device | [B39](../../../functional_block_analog_switch/example/example_0005/README.md) |
| U7 | 74LVC541A | 5 → ZED_TX_READY, 6 → ZED_TX2/RTCM, 7 → RX2/RTCM, 13 → ZED_RX2/RTCM, 14 → TX2/RTCM, 15 → TX_READY | Signal names on the same device | [B64](../../../functional_block_logic_buffer/example/example_0027/README.md) |
| U8 | U-BLOX_ZED-F9P | 26 → ZED_RX2/RTCM, 27 → ZED_TX2/RTCM, 42 → ZED_TX/POCI, 43 → ZED_RX/PICO, 46 → ZED_TX_READY | Signal names on the same device | [B44](../../../functional_block_communication_gnss/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Micro Mod GNSS Function Board ZED F9 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->
