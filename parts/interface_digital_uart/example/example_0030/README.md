<!-- atlas-category:start -->
# UART · ESP32 Thing Plus UFL

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0030 · 0fbcce

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | CP210X | 20 → RX, 21 → TX | Signal names on the same device | [B18](../../../functional_block_communication_usb_uart_cp2102/example/example_0006/README.md) |
| U5 | ESP-WROOM-32EU | 34 → TX, 35 → RX | Signal names on the same device | [B4](../../../functional_block_controller_module_esp32/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ESP32 Thing Plus UFL](summary.svg)](summary.svg)
<!-- atlas-category:end -->
