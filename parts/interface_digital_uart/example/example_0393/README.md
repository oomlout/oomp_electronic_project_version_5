<!-- atlas-category:start -->
# UART · Mr Roboto

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0393 · bda88a

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/README.md) · [Board pattern](../../../board_pattern_display_controller_lcd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 60.96 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP9 | Program | 2 → TX-O, 3 → RX-I | Signal names on the same connector | [B15](../../../functional_block_connector_uart/example/example_0034/README.md) |
| U1 | ATmega328 | 30 → RX-I, 31 → TX-O | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0035/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Mr Roboto](summary.svg)](summary.svg)
<!-- atlas-category:end -->
