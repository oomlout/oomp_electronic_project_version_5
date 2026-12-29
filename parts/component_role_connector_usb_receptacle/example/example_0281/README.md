<!-- atlas-category:start -->
# USB receptacle · reCamera B101 v1.2

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0281 · 4ee5db

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_b101_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_b101_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| USB1 | ST-USB-Y3120 | A5 → Net-(USB1-A5/CC1), A6 → USB_DP, A7 → USB_DN, B5 → Net-(USB1-B5/CC2), B6 → USB_DP, B7 → USB_DN, S1 → GND, S2 → GND, S3 → GND, S4 → GND, A4_B9 → +5V, B4_A9 → +5V, A1_B12 → GND, B1_A12 → GND | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb_type_c/example/example_0001/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
