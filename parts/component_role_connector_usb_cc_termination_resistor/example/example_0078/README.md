<!-- atlas-category:start -->
# USB-C CC termination resistor · BLM Badge

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0078 · e2dc2f

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B4](../../../functional_block_communication_usb_cc_pulldown/example/example_0011/README.md) |
| R6 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B4](../../../functional_block_communication_usb_cc_pulldown/example/example_0011/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
