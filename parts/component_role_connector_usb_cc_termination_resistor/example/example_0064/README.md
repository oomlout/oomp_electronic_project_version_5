<!-- atlas-category:start -->
# USB-C CC termination resistor · USB C Host Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0064 · b037fb

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 56k | 1 → CC2, 2 → VDD | USB configuration channel connected to VDD | [B13](../../../functional_block_analog_rail_bias/example/example_1697/README.md) |
| R9 | 56k | 1 → CC1, 2 → VDD | USB configuration channel connected to VDD | [B14](../../../functional_block_analog_rail_bias/example/example_1698/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
