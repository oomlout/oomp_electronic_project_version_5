<!-- atlas-category:start -->
# UART · Spark Fun Mini GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0280 · 842db6

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 40.005 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | M12NO_SILK | 11 → RX/0, 12 → TX/1 | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_2211/README.md) |
| J4 | M06NO_SILK_FEMALE_PTH | 3 → GPS_TX, 4 → GPS_RX | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_2210/README.md) |
| S1 | DPDT | 2 → RX, 3 → RX/0, 5 → TX, 6 → TX/1 | Signal names on the same device | [B8](../../../functional_block_input_switch/example/example_0586/README.md) |
| U1 | GP735 | 3 → GPS_TX, 4 → GPS_RX | Signal names on the same device | [B3](../../../functional_block_communication_gps/example/example_0005/README.md) |
| U2 | TXB0108 | 2 → GPS_TX, 3 → GPS_RX, 18 → TX, 19 → RX | Signal names on the same device | [B9](../../../functional_block_level_translation_integrated_txb0108/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Mini GPS Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
