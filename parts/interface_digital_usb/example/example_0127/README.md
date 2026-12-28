<!-- atlas-category:start -->
# USB data · Adafruit Ultimate GPS USB C

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0127 · 53b5b4

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 39.624 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X4ROUND | 2 → D-, 3 → D+ | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_0443/README.md) |
| U3 | CP210X | 3 → D+, 4 → D- | Signal names on the same device | [B13](../../../functional_block_communication_usb_uart_cp210x/example/example_0002/README.md) |
| X2 | USB Type C | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B16](../../../functional_block_connector_usb/example/example_0063/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Adafruit Ultimate GPS USB C](summary.svg)](summary.svg)
<!-- atlas-category:end -->
