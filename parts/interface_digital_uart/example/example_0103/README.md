<!-- atlas-category:start -->
# UART · Monochron Ratt

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0103 · 31474c

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.218 × 70.612 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA168-20P | 2 → RXD, 3 → TXD | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega168/example/example_0002/README.md) |
| JP1 | BRK1 | 2 → RXD, 3 → TXD | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_0285/README.md) |
| JP3 | FTDI | 4 → RXD, 5 → TXD | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_0287/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Monochron Ratt](summary.svg)](summary.svg)
<!-- atlas-category:end -->
