<!-- atlas-category:start -->
# USB receptacle · ESP32 S2 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0031 · 16a614

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB-C | A5 → CC1, A6 → N$3, A7 → N$5, B5 → CC2, B6 → N$3, B7 → N$5, GND → GND, GND2 → GND, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with configuration channel | [B37](../../../functional_block_connector_usb/example/example_0199/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
