<!-- atlas-category:start -->
# Reset switch · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0231 · b2418a

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | 1 → VDD, 2 → VDD, 3 → RESET, 4 → RESET | Switch connects reset to VDD | [B5](../../../functional_block_programming_reset/example/example_0187/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
