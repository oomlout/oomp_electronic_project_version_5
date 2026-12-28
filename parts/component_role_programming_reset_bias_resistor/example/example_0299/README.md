<!-- atlas-category:start -->
# Reset bias resistor · Qwiic GPS Titan X1

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0299 · d0db7f

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → ~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B17](../../../functional_block_programming_reset_bias/example/example_0158/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
