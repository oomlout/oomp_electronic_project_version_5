<!-- atlas-category:start -->
# Reset switch · Spark Fun Digi XBee Explorer USB C

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0114 · 565d7b

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL | 1 → ~{RESET}, 2 → ~{RESET}, 3 → GND, 4 → GND | Switch connects reset to GND | [B17](../../../functional_block_input_switch/example/example_0583/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
