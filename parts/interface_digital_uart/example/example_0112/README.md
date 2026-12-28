<!-- atlas-category:start -->
# UART · Bus Piratea

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0112 · 347e59

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_adapter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 60 × 37 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | PIC24FJ64GA002 | 11 → RX, 14 → TX | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_pic24/example/example_0002/README.md) |
| U5 | FT232RL-BASICSSOP | 1 → TX, 5 → RX | Signal names on the same device | [B23](../../../functional_block_communication_usb_uart_ft232/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Bus Piratea](summary.svg)](summary.svg)
<!-- atlas-category:end -->
