<!-- atlas-category:start -->
# USB data-line protection device · ESP-WROOM02-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0021 · 550245

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_esp8266/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | D_ESD5V3U2U-03F | 1 → D_N, 2 → D_P, 3 → GND | Protection device name, data pair and return | [B2](../../../functional_block_connector_usb_micro_b/example/example_0005/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
