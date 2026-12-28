<!-- atlas-category:start -->
# USB receptacle · Adafruit Metro M7 i MX RT1011 with Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0083 · 44a5cf

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X4 | USB C | A5 → Net-(X4-CC1), A6 → D+, A7 → D-, B5 → Net-(X4-CC2), B6 → D+, B7 → D-, A4B9 → VBUS_UNFUSE, B4A9 → VBUS_UNFUSE, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B40](../../../functional_block_connector_usb/example/example_0050/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
