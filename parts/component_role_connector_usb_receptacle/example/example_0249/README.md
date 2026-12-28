<!-- atlas-category:start -->
# USB receptacle · Satellite Transceiver Breakout Swarm M138

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0249 · e8a91b

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/README.md) · [Board pattern](../../../board_pattern_interface_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_2-LAYER_PADS | A5 → Net-(J1-CC1), A6 → D+_IN, A7 → D-_IN, B5 → Net-(J1-CC2), B6 → D+_IN, B7 → D-_IN, GND → GND, GND2 → GND, SHLD1 → SHLD, SHLD2 → SHLD, SHLD3 → SHLD, SHLD4 → SHLD, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B32](../../../functional_block_connector_usb/example/example_0372/README.md) |
| JP1 | USB_SOLDER_PADS | D+ → D+_IN, D- → D-_IN, GND → GND, VBUS → V_USB | USB connector candidate with data pair | [B28](../../../functional_block_connector_contact/example/example_0436/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
