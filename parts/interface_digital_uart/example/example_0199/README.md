<!-- atlas-category:start -->
# UART · EL Sequencer

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0199 · 5cf2a6

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md) · [Board pattern](../../../board_pattern_lighting/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 82.55 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | 5V_FTDI | 2 → TXO, 3 → FTDI_RXI | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_1951/README.md) |
| U3 | ATMEGA328P | 30 → RXI, 31 → TXO | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_atmega328p/example/example_0003/README.md) |
| U4-DNP0 | XBEE HEADER | 2 → RXI, 3 → TXO | Signal names on the same connector | [B49](../../../functional_block_connector_xbee/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on EL Sequencer](summary.svg)](summary.svg)
<!-- atlas-category:end -->
