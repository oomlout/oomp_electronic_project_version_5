<!-- atlas-category:start -->
# USB data · Satellite Transceiver Breakout Swarm M138

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0331 · e8a91b

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/README.md) · [Board pattern](../../../board_pattern_interface_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 88.9 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | PRTR5V0U2F | 1 → D+_IN, 3 → D-_IN, 4 → D-, 6 → D+ | Signal names on the same device | [B1](../../../functional_block_communication_usb_uart_ch340/example/example_0031/README.md) |
| J1 | USB_C_2-LAYER_PADS | A6 → D+_IN, A7 → D-_IN, B6 → D+_IN, B7 → D-_IN | Signal names on the same connector | [B32](../../../functional_block_connector_usb/example/example_0372/README.md) |
| JP1 | USB_SOLDER_PADS | D+ → D+_IN, D- → D-_IN | Signal names on the same connector | [B28](../../../functional_block_connector_contact/example/example_0436/README.md) |
| U1 | CH340E_MSOP10 | 1 → D+, 2 → D- | Signal names on the same device | [B1](../../../functional_block_communication_usb_uart_ch340/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Satellite Transceiver Breakout Swarm M138](summary.svg)](summary.svg)
<!-- atlas-category:end -->
