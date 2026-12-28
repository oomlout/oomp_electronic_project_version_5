<!-- atlas-category:start -->
# USB data · ESP32 S2 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0039 · 16a614

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 64.77 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ESP32-S2-WROOM | 22 → ESP32_D-, 23 → ESP32_D+ | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_esp32/example/example_0040/README.md) |
| U2 | CP210X | 3 → CP210X_D+, 4 → CP210X_D- | Signal names on the same device | [B29](../../../functional_block_communication_usb_uart_cp2102/example/example_0009/README.md) |
| U5 | TC7USB40MU | 1 → CP210X_D+, 2 → ESP32_D+, 6 → ESP32_D-, 7 → CP210X_D- | Signal names on the same device | [B39](../../../functional_block_interface_usb_switch/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ESP32 S2 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
