<!-- atlas-category:start -->
# USB data · ZED F9 P NEO D9 S Combo

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0081 · 38c0df

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/README.md) · [Board pattern](../../../board_pattern_gnss_dual_receiver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U5 | ESD Diode | 4 → D-_NEO, 6 → D+_NEO | Signal names on the same device | [B67](../../../functional_block_protection_transient_suppression/example/example_0042/README.md) |
| U6 | ESD Diode | 4 → D-_ZED, 6 → D+_ZED | Signal names on the same device | [B68](../../../functional_block_protection_transient_suppression/example/example_0043/README.md) |
| USB-NEO0 | USB Female Type C Connector | A6 → D+_NEO, A7 → D-_NEO, B6 → D+_NEO, B7 → D-_NEO | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0225/README.md) |
| USB-ZED0 | USB Female Type C Connector | A6 → D+_ZED, A7 → D-_ZED, B6 → D+_ZED, B7 → D-_ZED | Signal names on the same connector | [B2](../../../functional_block_connector_usb/example/example_0226/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ZED F9 P NEO D9 S Combo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
