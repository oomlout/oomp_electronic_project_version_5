<!-- atlas-category:start -->
# USB receptacle · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0002 · 01de2e

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_4-LAYER_PADS | A5 → Net-(J1-CC1), A6 → D+, A7 → D-, B5 → Net-(J1-CC2), B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → SHIELD, SHLD2 → SHIELD, SHLD3 → SHIELD, SHLD4 → SHIELD, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb/example/example_0182/README.md) |
| J6 | USB_C_4-LAYER_PADS | A5 → Net-(J6-CC1), A6 → D+_UBLOX, A7 → D-_UBLOX, B5 → Net-(J6-CC2), B6 → D+_UBLOX, B7 → D-_UBLOX, GND → GND, GND2 → GND, SHLD1 → Net-(J6-SHLD-PadSHLD1), SHLD2 → Net-(J6-SHLD-PadSHLD1), SHLD3 → Net-(J6-SHLD-PadSHLD1), SHLD4 → Net-(J6-SHLD-PadSHLD1), VBUS1 → V_USB_2, VBUS2 → V_USB_2 | USB connector candidate with data pair | [B5](../../../functional_block_connector_usb/example/example_0183/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
