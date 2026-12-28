<!-- atlas-category:start -->
# UART · Lily Pad Simple

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0085 · 292920

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_arduino_simple_lily_pad_simple_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_arduino_simple_lily_pad_simple_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50 × 50 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 2 → TXO, 3 → RXI | Signal names on the same connector | [B10](../../../functional_block_connector_uart/example/example_0007/README.md) |
| U1 | ATMEGA328 | 30 → RXI, 31 → TXO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Lily Pad Simple](summary.svg)](summary.svg)
<!-- atlas-category:end -->
