<!-- atlas-category:start -->
# Reset bias resistor · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0286 · c6430b

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 10k | 1 → ~{RA6M5_RESET}, 2 → 3.3V | Reset connected to 3.3V | [B68](../../../functional_block_programming_reset_bias/example/example_0153/README.md) |
| R16 | 10k | 1 → 3.3V, 2 → ~{DA14531_RST} | Reset connected to 3.3V | [B23](../../../functional_block_analog_rail_bias/example/example_1838/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
