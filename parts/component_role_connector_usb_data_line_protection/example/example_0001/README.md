<!-- atlas-category:start -->
# USB data-line protection device · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0001 · 01de2e

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | ESD Diode | 1 → D+, 2 → GND, 3 → D-, 5 → V_USB | Protection device name, data pair and return | [B53](../../../functional_block_analog_diode/example/example_0327/README.md) |
| D8 | ESD Diode | 1 → D+_UBLOX, 2 → GND, 3 → D-_UBLOX, 5 → V_USB_2 | Protection device name, data pair and return | [B55](../../../functional_block_analog_diode/example/example_0329/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
