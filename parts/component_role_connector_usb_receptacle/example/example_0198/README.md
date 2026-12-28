<!-- atlas-category:start -->
# USB receptacle · USB C Host Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0198 · b037fb

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB-C | A5 → CC1, A6 → D_P, A7 → D_N, B5 → CC2, B6 → D_P, B7 → D_N, GND → GND, GND2 → GND, SHLD1 → Net-(J1-SHLD-PadSHLD1), SHLD2 → Net-(J1-SHLD-PadSHLD1), SHLD3 → Net-(J1-SHLD-PadSHLD1), SHLD4 → Net-(J1-SHLD-PadSHLD1), VBUS1 → VBUS, VBUS2 → VBUS | USB connector candidate with data pair | [B22](../../../functional_block_connector_usb/example/example_0320/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
