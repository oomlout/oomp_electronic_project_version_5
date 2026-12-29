<!-- atlas-category:start -->
# UART · KitTen

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0539 · 18e808

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/README.md) · [Board pattern](../../../board_pattern_mcu_avr/example/example_0063/README.md) · [Source pins and placement](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H3 | Digital_0_7 | 1 → D0_RX, 2 → D1_TX | Signal names on the same connector | [B2](../../../functional_block_connector_arduino_shield/example/example_0015/README.md) |
| H6 | USB-TTL | 4 → D0_RX, 5 → D1_TX | Signal names on the same connector | [B3](../../../functional_block_programming_avr/example/example_0004/README.md) |
| IC1 | ATMEGA328P | 2 → D0_RX, 3 → D1_TX | Signal names on the same device | [B1](../../../functional_block_controller_avr/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on KitTen](summary.svg)](summary.svg)
<!-- atlas-category:end -->
