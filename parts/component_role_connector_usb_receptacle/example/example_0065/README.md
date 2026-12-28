<!-- atlas-category:start -->
# USB receptacle · ZED F9 P NEO D9 S Combo

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0065 · 38c0df

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/README.md) · [Board pattern](../../../board_pattern_gnss_dual_receiver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| USB-NEO0 | USB Female Type C Connector | A5 → Net-(USB-NEO0-CC1), A6 → D+_NEO, A7 → D-_NEO, B5 → Net-(USB-NEO0-CC2), B6 → D+_NEO, B7 → D-_NEO, GND → GND, GND2 → GND, SHLD1 → SHIELD_NEO, SHLD2 → SHIELD_NEO, SHLD3 → SHIELD_NEO, SHLD4 → SHIELD_NEO, VBUS1 → V_USB_2, VBUS2 → V_USB_2 | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0225/README.md) |
| USB-ZED0 | USB Female Type C Connector | A5 → Net-(USB-ZED0-CC1), A6 → D+_ZED, A7 → D-_ZED, B5 → Net-(USB-ZED0-CC2), B6 → D+_ZED, B7 → D-_ZED, GND → GND, GND2 → GND, SHLD1 → SHIELD_ZED, SHLD2 → SHIELD_ZED, SHLD3 → SHIELD_ZED, SHLD4 → SHIELD_ZED, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb/example/example_0226/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
