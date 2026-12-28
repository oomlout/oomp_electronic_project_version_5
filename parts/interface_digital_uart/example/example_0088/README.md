<!-- atlas-category:start -->
# UART · Adafruit RP2040 Tester Brains

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0088 · 2b4cf7

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/README.md) · [Board pattern](../../../board_pattern_programmer_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 104.013 × 69.85 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_DUALSMT | S1 → TXD, S2 → TXD, S3 → RXD, S4 → RXD | Signal names on the same connector | [B12](../../../functional_block_connector_pico/example/example_0001/README.md) |
| JP8 | HEADER-1X12OVAL | 10 → RXI, 11 → TXO | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_stemma_qt/example/example_0039/README.md) |
| SW2 | DPDT SLIDE | O1 → TXO, O2 → RXI, P1 → RXD, P2 → TXD, S1 → RXI, S2 → TXO | Signal names on the same device | [B14](../../../functional_block_input_switch/example/example_0090/README.md) |
| X3 | TESTER_PROGCABLE_FLIP | 11 → RXI, 12 → TXO | Signal names on the same connector | [B24](../../../functional_block_programming_debug_port/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit RP2040 Tester Brains](summary.svg)](summary.svg)
<!-- atlas-category:end -->
