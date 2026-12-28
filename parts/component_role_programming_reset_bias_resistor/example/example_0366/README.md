<!-- atlas-category:start -->
# Reset bias resistor · SparkFun Timing GNSS Breakout - mosaic-T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0366 · fbd999

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/README.md) · [Board pattern](../../../board_pattern_gnss_timing/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10k | 1 → ~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B46](../../../functional_block_programming_reset_bias/example/example_0180/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
