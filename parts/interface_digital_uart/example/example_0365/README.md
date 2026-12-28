<!-- atlas-category:start -->
# UART · Adafruit Feather M4 Express CAN

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0365 · abf90f

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TCAN1051HGV | 1 → CAN1_TX, 4 → CAN1_RX | Signal names on the same device | [B25](../../../functional_block_communication_can_transceiver/example/example_0003/README.md) |
| JP1 | HEADER-1X16ROUND | 2 → TX_D1, 3 → RX_D0 | Signal names on the same connector | [B28](../../../functional_block_connector_header/example/example_0649/README.md) |
| U$14 | ATSAMD51J | 27 → CAN1_TX, 28 → CAN1_RX, 39 → TX_D1, 40 → RX_D0 | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atsamd51j/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Feather M4 Express CAN](summary.svg)](summary.svg)
<!-- atlas-category:end -->
