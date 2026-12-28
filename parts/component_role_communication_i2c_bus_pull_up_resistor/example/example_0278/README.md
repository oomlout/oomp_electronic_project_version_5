<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun IoT RedBoard - RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0278 · 933e6f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 2.2k | 1 → /IO5_SCL, 2 → Net-(JP3-C) | Optional via JP3 to 3.3V_P. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0245/README.md) |
| R6 | 2.2k | 1 → /IO4_SDA, 2 → Net-(JP3-A) | Optional via JP3 to 3.3V_P. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0245/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
