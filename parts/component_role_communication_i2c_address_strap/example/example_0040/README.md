<!-- atlas-category:start -->
# Address strap · Spark Fun SX1509 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0040 · 4153c5

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ4 | JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL | 1 → Net-(R5-Pad1), 2 → ADDR0, 3 → GND | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0175/README.md) |
| SJ5 | JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL | 1 → Net-(R6-Pad1), 2 → ADDR1, 3 → GND | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0176/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
