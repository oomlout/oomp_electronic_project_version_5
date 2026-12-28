<!-- atlas-category:start -->
# UART · Spark Fun Thing Plus NINA B306

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0122 · 39c3ab

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nina_b306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 66.04 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | THING_PLUS_LOGICAL | 14 → IO7/NINA_TX/DEV_RX, 15 → IO5/NINA_RX/DEV_TX | Signal names on the same connector | [B30](../../../functional_block_connector_header_thing_plus/example/example_0003/README.md) |
| U2 | U-BLOX_NINA_B306 | 5 → IO5/NINA_RX/DEV_TX, 7 → IO7/NINA_TX/DEV_RX | Signal names on the same device | [B8](../../../functional_block_controller_module_nina_b306/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Thing Plus NINA B306](summary.svg)](summary.svg)
<!-- atlas-category:end -->
