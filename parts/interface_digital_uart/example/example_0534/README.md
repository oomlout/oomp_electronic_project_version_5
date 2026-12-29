<!-- atlas-category:start -->
# UART · goatgdo

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0534 · 1e3066

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/README.md) · [Board pattern](../../../board_pattern_controller/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 32.9439 × 53.33 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | ESP-12E/F | RXD/IO3 → /ICSP_RX, TXD/IO1 → /ICSP_TX | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_esp8266/example/example_0007/README.md) |
| J4 | ICSP | 1 → /ICSP_TX, 2 → /ICSP_RX | Signal names on the same connector | [B4](../../../functional_block_programming_boot/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on goatgdo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
