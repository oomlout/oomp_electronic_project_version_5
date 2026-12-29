<!-- atlas-category:start -->
# USB receptacle · Spark Fun Digi XBee Development Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0164 · 938029

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DIRECT_USB0 | USB Female Type C Connector | A5 → Net-(DIRECT_USB0-CC1), A6 → DIRECT_D+, A7 → DIRECT_D-, B5 → Net-(DIRECT_USB0-CC2), B6 → DIRECT_D+, B7 → DIRECT_D-, GND → GND, GND2 → GND, SHLD1 → SHLD1, SHLD2 → SHLD1, SHLD3 → SHLD1, SHLD4 → SHLD1, SHLD5 → SHLD1, SHLD6 → SHLD1, SHLD7 → SHLD1, SHLD8 → SHLD1, VBUS1 → V_USB_2, VBUS2 → V_USB_2 | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0300/README.md) |
| UART0 | USB Female Type C Connector | A5 → Net-(UART0-CC1), A6 → D+, A7 → D-, B5 → Net-(UART0-CC2), B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → SHLD, SHLD2 → SHLD, SHLD3 → SHLD, SHLD4 → SHLD, SHLD5 → SHLD, SHLD6 → SHLD, SHLD7 → SHLD, SHLD8 → SHLD, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B3](../../../functional_block_connector_usb/example/example_0301/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
