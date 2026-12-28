<!-- atlas-category:start -->
# Reset switch · Adafruit USB Host Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0319 · fa5936

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | KMR2 | A → RESET, B → GND, A' → RESET, B' → GND | Switch connects reset to GND | [B13](../../../functional_block_programming_reset/example/example_0096/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
