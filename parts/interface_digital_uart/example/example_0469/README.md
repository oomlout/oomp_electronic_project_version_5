<!-- atlas-category:start -->
# UART · Open Segment

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0469 · e4f940

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_open_segment_open_segment_current/README.md) · [Board pattern](../../../board_pattern_display_controller_seven_segment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_segment_open_segment_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI_BASIC | RXI → TXO, TXO → RXI | Signal names on the same connector | [B17](../../../functional_block_connector_uart/example/example_0039/README.md) |
| JP2 | Connections | 7 → RXI, 8 → TXO | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_2825/README.md) |
| U2 | ATMEGA328 | 30 → RXI, 31 → TXO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0041/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Open Segment](summary.svg)](summary.svg)
<!-- atlas-category:end -->
