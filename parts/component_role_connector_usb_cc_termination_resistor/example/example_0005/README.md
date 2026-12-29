<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit BQ24074

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0005 · 0edc6b

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B10](../../../functional_block_communication_usb_cc_pulldown/example/example_0004/README.md) |
| R6 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B11](../../../functional_block_communication_usb_cc_pulldown/example/example_0005/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
