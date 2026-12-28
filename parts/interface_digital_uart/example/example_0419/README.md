<!-- atlas-category:start -->
# UART · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0419 · c84430

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CONN_05X20.05_IN_PTH_SILK | 4 → RX/PA06, 5 → TX/PA05 | Signal names on the same connector | [B48](../../../functional_block_connector_header/example/example_2668/README.md) |
| U1 | MGM240P | 12 → TX/PA05, 13 → RX/PA06 | Signal names on the same device | [B9](../../../functional_block_controller_module_mgm240p/example/example_0001/README.md) |
| U3 | EFM32GG12B410F1024GL120 | A1 → DBG_RX, A2 → DBG_TX, K1 → TX/PA05, L2 → TX/PA05 | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Thing Plus MGM240 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->
