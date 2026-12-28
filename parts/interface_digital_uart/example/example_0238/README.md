<!-- atlas-category:start -->
# UART · Adafruit RS 232 Full Pinout Level Shifter Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0238 · 6ff8dd

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rs_232_level_shifter_breakout_pcb_adafruit_rs_232_full_pinout_level_shifter_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_rs232/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rs_232_level_shifter_breakout_pcb_adafruit_rs_232_full_pinout_level_shifter_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 31.75 × 29.337 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | MAX3243CAI | 7 → RS_RXD, 10 → RS_TXD, 13 → TXD, 16 → RXD | Signal names on the same device | [B1](../../../functional_block_communication_rs232_max3243/example/example_0001/README.md) |
| JP2 | HEADER-1X1276MIL | 4 → RXD, 5 → TXD | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0549/README.md) |
| X2 | DE9-F | 2 → RS_RXD, 3 → RS_TXD | Signal names on the same connector | [B7](../../../functional_block_connector_de9/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit RS 232 Full Pinout Level Shifter Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
