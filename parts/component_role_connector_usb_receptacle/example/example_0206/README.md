<!-- atlas-category:start -->
# USB receptacle · Reference Station

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0206 · b441a6

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_4-LAYER_PADS | A5 → N$2, A6 → D+, A7 → D-, B5 → N$1, B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → SHIELD, SHLD2 → SHIELD, SHLD3 → SHIELD, SHLD4 → SHIELD, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0325/README.md) |
| J6 | USB_C_4-LAYER_PADS | A5 → N$34, A6 → D+_ZED, A7 → D-_ZED, B5 → N$33, B6 → D+_ZED, B7 → D-_ZED, GND → GND, GND2 → GND, SHLD1 → N$8, SHLD2 → N$8, SHLD3 → N$8, SHLD4 → N$8, VBUS1 → V_USB_2, VBUS2 → V_USB_2 | USB connector candidate with data pair | [B3](../../../functional_block_connector_usb/example/example_0327/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
