<!-- atlas-category:start -->
# UART · RP2040 Mikro BUS

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0343 · a476ca

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 93.98 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CONN_161X16_NO_SILK | 14 → UART0_RX, 15 → UART0_TX | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_2461/README.md) |
| J9 | MIKROBUS_SMD_BLACK1 | 13 → UART0_TX, 14 → UART0_RX | Signal names on the same connector | [B33](../../../functional_block_connector_mikrobus/example/example_0002/README.md) |
| U5 | RP2040 | 2 → UART0_TX, 3 → UART0_RX | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on RP2040 Mikro BUS](summary.svg)](summary.svg)
<!-- atlas-category:end -->
