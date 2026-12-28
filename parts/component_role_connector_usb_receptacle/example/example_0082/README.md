<!-- atlas-category:start -->
# USB receptacle · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0082 · 440156

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | USB_C_Receptacle | S → Net-(J7-SHIELD), A5 → Net-(J7-CC1), A6 → USB2_D+, A7 → USB2_D-, B5 → Net-(J7-CC2), B6 → USB2_D+, B7 → USB2_D-, GND → GND, VBUS → VUSB2 | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0239/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
