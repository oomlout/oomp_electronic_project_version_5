<!-- atlas-category:start -->
# UART · ESP32 Function

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0156 · 49ad4d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 64.9854 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD_FUNCTION_STANDARD | 13 → 17/TX, 15 → 16/RX | Signal names on the same connector | [B10](../../../functional_block_connector_micromod/example/example_0005/README.md) |
| U2 | ESP-WROOM-3232D-NARROW | 27 → 16/RX, 28 → 17/TX, 34 → TX, 35 → RX | Signal names on the same device | [B6](../../../functional_block_controller_module_esp32/example/example_0002/README.md) |
| U4 | CP210X | 20 → RX, 21 → TX | Signal names on the same device | [B8](../../../functional_block_communication_usb_uart_cp2102/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ESP32 Function](summary.svg)](summary.svg)
<!-- atlas-category:end -->
