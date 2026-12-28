<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun XBee Serial Explorer

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0754 · e73d07

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/README.md) · [Board pattern](../../../board_pattern_radio_rs232/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → 3.3V, 2 → Net-(D2-PadA) | Only D2 and R1 share Net-(D2-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0917/README.md) |
| R3 | 1K | 1 → 3.3V, 2 → Net-(D3-PadA) | Only D3 and R3 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0915/README.md) |
| R4 | 1K | 1 → Net-(D4-PadA), 2 → RSSI | Only D4 and R4 share Net-(D4-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0916/README.md) |
| R11 | 1K | 1 → Net-(D5-PadA), 2 → 3.3V | Only D5 and R11 share Net-(D5-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0344/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
