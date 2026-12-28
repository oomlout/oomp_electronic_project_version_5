<!-- atlas-category:start -->
# UART · Adafruit Ultimate GPS Hat

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0389 · b9348e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_hat_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X23 | 3 → TXD, 4 → RXD | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0958/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | 8 → TXD, 10 → RXD | Signal names on the same connector | [B9](../../../functional_block_connector_host_raspberry_pi/example/example_0003/README.md) |
| U2 | FGPMMOPA6H | P$9 → RXD, P$10 → TXD | Signal names on the same device | [B4](../../../functional_block_communication_gps/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Ultimate GPS Hat](summary.svg)](summary.svg)
<!-- atlas-category:end -->
