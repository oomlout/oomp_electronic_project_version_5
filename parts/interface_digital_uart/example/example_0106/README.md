<!-- atlas-category:start -->
# UART · Arduino Pro

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0106 · 32d0db

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP9 | Program | 2 → TX-O, 3 → RX-I | Signal names on the same connector | [B19](../../../functional_block_connector_uart/example/example_0011/README.md) |
| U1 | ATMEGA328 | 30 → RX-I, 31 → TX-O | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Arduino Pro](summary.svg)](summary.svg)
<!-- atlas-category:end -->
