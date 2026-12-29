<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit bq25185 with 3.3 V Output

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0059 · 9b8a20

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B10](../../../functional_block_communication_usb_cc_pulldown/example/example_0008/README.md) |
| R6 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B11](../../../functional_block_communication_usb_cc_pulldown/example/example_0009/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
