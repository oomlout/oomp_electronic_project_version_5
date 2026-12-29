<!-- atlas-category:start -->
# UART · Simultaneous RFID Tag Reader

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0399 · c0e8d2

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/README.md) · [Board pattern](../../../board_pattern_radio_rfid_reader/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 77.47 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | FTDI | 4 → RXI, 5 → TXO | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_2616/README.md) |
| S1 | Serial Select | 2 → TXO, 5 → RXI | Signal names on the same device | [B16](../../../functional_block_input_switch/example/example_0670/README.md) |
| U2 | TXB0104 | 12 → RXI, 13 → TXO | Signal names on the same device | [B17](../../../functional_block_level_translation_integrated_txb0104/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Simultaneous RFID Tag Reader](summary.svg)](summary.svg)
<!-- atlas-category:end -->
