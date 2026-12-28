<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Transparent Graphical OLED Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0025 · 0cb288

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_transparent_graphical_oled_spark_fun_transparent_graphical_oled_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_transparent_graphical_oled_spark_fun_transparent_graphical_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 2.2k | 1 → SDIN/SDA, 2 → Net-(JP5-Pad3) | Optional via JP5 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0110/README.md) |
| R9 | 2.2k | 1 → SCLK/SCL, 2 → Net-(JP5-Pad1) | Optional via JP5 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0110/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
