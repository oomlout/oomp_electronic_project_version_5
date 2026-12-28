<!-- atlas-category:start -->
# USB receptacle · Spark Fun Main Board Single

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0126 · 6fc0aa

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | USB_C_2-LAYER_PADS | A5 → Net-(J3-CC1), A6 → D+, A7 → D-, B5 → Net-(J3-CC2), B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → SHLD, SHLD2 → SHLD, SHLD3 → SHLD, SHLD4 → SHLD, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0214/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
