<!-- atlas-category:start -->
# Reset switch · Spark Fun XBee Serial Explorer

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0298 · e73d07

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/README.md) · [Board pattern](../../../board_pattern_radio_rs232/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S3 | TAC_SWITCHSMD | 1 → RESET, 2 → RESET, 3 → GND, 4 → GND | Switch connects reset to GND | [B19](../../../functional_block_input_switch/example/example_0707/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
