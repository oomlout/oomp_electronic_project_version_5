<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Digi XBee Development Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0475 · 938029

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 4.7k | 1 → 3.3V, 2 → Net-(D2-PadA) | Only D2 and R11 share Net-(D2-PadA) | [B8](../../../functional_block_indicator_status_power/example/example_0283/README.md) |
| R12 | 2.2k | 1 → D5/ASSOCIATE, 2 → Net-(D3-PadA) | Only D3 and R12 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0715/README.md) |
| R2 | 2.2k | 1 → D10/RSSI_PWM, 2 → Net-(D4-PadA) | Only D4 and R2 share Net-(D4-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0718/README.md) |
| R4 | 4.7k | 1 → VIN, 2 → Net-(D7-PadA) | Only D7 and R4 share Net-(D7-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0716/README.md) |
| R9 | 330 | 1 → D4/SPI_PICO, 2 → Net-(D8-PadA) | Only D8 and R9 share Net-(D8-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0717/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
