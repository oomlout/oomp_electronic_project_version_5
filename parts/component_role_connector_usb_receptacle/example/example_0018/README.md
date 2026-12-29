<!-- atlas-category:start -->
# USB receptacle · Adafruit USB C microlipo charger

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0018 · 10fe82

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_usb_c_microlipo_charger_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_usb_c_microlipo_charger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X2 | USB_C | A5 → CC1, A6 → D+, A7 → D-, B5 → CC2, B6 → D+, B7 → D-, A4B9 → 5V, B4A9 → 5V, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B9](../../../functional_block_connector_usb/example/example_0011/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
