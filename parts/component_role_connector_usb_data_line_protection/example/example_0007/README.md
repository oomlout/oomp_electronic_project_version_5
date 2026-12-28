<!-- atlas-category:start -->
# USB data-line protection device · ZED F9 P NEO D9 S Combo

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0007 · 38c0df

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/README.md) · [Board pattern](../../../board_pattern_gnss_dual_receiver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U5 | ESD Diode | 2 → GND, 4 → D-_NEO, 5 → V_USB_2, 6 → D+_NEO | Protection device name, data pair and return | [B67](../../../functional_block_protection_transient_suppression/example/example_0042/README.md) |
| U6 | ESD Diode | 2 → GND, 4 → D-_ZED, 5 → V_USB, 6 → D+_ZED | Protection device name, data pair and return | [B68](../../../functional_block_protection_transient_suppression/example/example_0043/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
