<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic GPS Titan X1

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0397 · d0db7f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 4.7k | 1 → SCL, 2 → Net-(JP1-Pad3) | Optional via JP1 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0254/README.md) |
| R8 | 4.7k | 1 → SDA, 2 → Net-(JP1-Pad1) | Optional via JP1 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0254/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
