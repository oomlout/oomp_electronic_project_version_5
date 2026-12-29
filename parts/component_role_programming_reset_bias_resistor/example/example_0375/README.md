<!-- atlas-category:start -->
# Reset bias resistor · ESP-WROOM02-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0375 · 550245

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_esp8266/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → +3V3, 2 → RESET | Reset connected to +3V3 | [B4](../../../functional_block_communication_usb_uart/example/example_0013/README.md) |
| R5 | 10k | 1 → RST, 2 → +3V3 | Reset connected to +3V3 | [B5](../../../functional_block_programming_boot/example/example_0033/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
