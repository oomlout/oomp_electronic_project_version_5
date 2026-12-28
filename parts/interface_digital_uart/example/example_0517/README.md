<!-- atlas-category:start -->
# UART · UDB5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0517 · f9d0af

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_udb5_udb5_current/README.md) · [Board pattern](../../../board_pattern_controller_autopilot/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_udb5_udb5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | ST | 3 → TX2, 4 → RX2 | Signal names on the same connector | [B66](../../../functional_block_connector_header/example/example_3010/README.md) |
| JP6 | SG | 1 → GPS_TX, 2 → GPS_RX | Signal names on the same connector | [B64](../../../functional_block_connector_header/example/example_3008/README.md) |
| U1 | DSPIC33FJ256GP710_ | 49 → RX2, 50 → TX2, 51 → GPS_RX, 52 → GPS_TX | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_dspic33/example/example_0001/README.md) |
| U6 | D2523T_ | 5 → GPS_TX, 6 → GPS_RX | Signal names on the same device | [B40](../../../functional_block_communication_gnss/example/example_0027/README.md) |
| U9 | EM406 | 3 → GPS_RX, 4 → GPS_TX | Signal names on the same device | [B41](../../../functional_block_communication_gnss/example/example_0028/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on UDB5](summary.svg)](summary.svg)
<!-- atlas-category:end -->
