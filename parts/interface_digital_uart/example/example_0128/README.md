<!-- atlas-category:start -->
# UART · Adafruit Ultimate GPS Featherwing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0128 · 3b55c3

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_featherwing_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X2ROUND | 1 → GPS_RX, 2 → GPS_TX | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0340/README.md) |
| MS1 | FEATHERWING | 14 → RX, 15 → TX | Signal names on the same connector | [B11](../../../functional_block_connector_feather/example/example_0006/README.md) |
| U1 | FGPMMOPA6H | P$9 → GPS_TX, P$10 → GPS_RX | Signal names on the same device | [B6](../../../functional_block_communication_gps/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Ultimate GPS Featherwing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
