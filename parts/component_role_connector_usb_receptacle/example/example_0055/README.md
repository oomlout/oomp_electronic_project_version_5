<!-- atlas-category:start -->
# USB receptacle · u-blox NEO-F10N

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0055 · 3053ef

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/README.md) · [Board pattern](../../../board_pattern_communication_gnss/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle | S → Net-(J1-SHIELD), A5 → Net-(J1-CC1), A6 → /D+, A7 → /D-, B5 → Net-(J1-CC2), B6 → /D+, B7 → /D-, GND → GND, VBUS → VBUS | USB connector candidate with data pair | [B22](../../../functional_block_connector_usb/example/example_0215/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
