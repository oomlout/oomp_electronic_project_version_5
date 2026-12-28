<!-- atlas-category:start -->
# UART · Adafruit Ultimate GPS USB C

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0181 · 53b5b4

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 39.624 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | FGPMMOPA6H | P$9 → GPS_TX, P$10 → GPS_RX | Signal names on the same device | [B12](../../../functional_block_communication_gnss_fgpmmopa6h/example/example_0001/README.md) |
| U3 | CP210X | 20 → GPS_TX, 21 → GPS_RX | Signal names on the same device | [B13](../../../functional_block_communication_usb_uart_cp210x/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Ultimate GPS USB C](summary.svg)](summary.svg)
<!-- atlas-category:end -->
