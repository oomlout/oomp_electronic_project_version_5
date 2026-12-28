<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Clock Generator 5 PV49 V60

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0179 · 5d777c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_clock_generator_5_p49_v60_spark_fun_clock_generator_5_pv49_v60_current/README.md) · [Board pattern](../../../board_pattern_clock_generator_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_clock_generator_5_p49_v60_spark_fun_clock_generator_5_pv49_v60_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → Net-(JP1-Pad3), 2 → SEL0/SCL | Optional via JP1 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0194/README.md) |
| R2 | 10k | 1 → Net-(JP1-Pad1), 2 → SEL1/SDA | Optional via JP1 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0194/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
