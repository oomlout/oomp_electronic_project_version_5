<!-- atlas-category:start -->
# UART · ESP32 S2 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0049 · 16a614

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 64.77 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_161X16_SM_SQ_NOSILK | 14 → 33/RX1, 15 → 34/TX1 | Signal names on the same connector | [B34](../../../functional_block_connector_header/example/example_1485/README.md) |
| J7 | CONN_04X2_SMT_NO_POSTS_NS | 5 → RX0, 6 → TX0 | Signal names on the same connector | [B33](../../../functional_block_connector_header/example/example_1484/README.md) |
| U1 | ESP32-S2-WROOM | 27 → 33/RX1, 28 → 34/TX1, 37 → TX0, 38 → RX0 | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_esp32/example/example_0040/README.md) |
| U2 | CP210X | 20 → TX0, 21 → RX0 | Signal names on the same device | [B29](../../../functional_block_communication_usb_uart_cp2102/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ESP32 S2 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
