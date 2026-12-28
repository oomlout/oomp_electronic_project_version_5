<!-- atlas-category:start -->
# UART · GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0388 · b7e900

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | ARDUINO_R3_SHIELD | D8 → D8_SW_RX, D9 → D9_SW_TX, RX → HW_RX, TX → HW_TX | Signal names on the same connector | [B18](../../../functional_block_connector_arduino/example/example_0053/README.md) |
| JP13 | M08NO_SILK_FEMALE_PTH | 1 → HW_RX, 2 → HW_TX | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_2577/README.md) |
| JP14 | M10NO_SILK_PTH_FEMALE | 1 → D8_SW_RX, 2 → D9_SW_TX | Signal names on the same connector | [B30](../../../functional_block_connector_header/example/example_2581/README.md) |
| JP21 | M08NO_SILK_FEMALE_PTH | 4 → GPS_TX, 5 → GPS_RX | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_2578/README.md) |
| S2 | DPDT | 1 → HW_RX, 2 → TX, 4 → HW_TX, 5 → RX | Signal names on the same device | [B37](../../../functional_block_input_switch/example/example_0664/README.md) |
| U2 | GP3906-TLP | 9 → GPS_TX, 10 → GPS_RX | Signal names on the same device | [B8](../../../functional_block_communication_gps/example/example_0006/README.md) |
| U3 | TXB0108 | 9 → GPS_RX, 10 → GPS_TX, 11 → TX, 12 → RX | Signal names on the same device | [B38](../../../functional_block_level_translation_integrated_txb0108/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on GPS Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
