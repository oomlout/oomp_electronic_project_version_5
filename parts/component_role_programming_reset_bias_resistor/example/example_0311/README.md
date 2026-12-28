<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Lo Ra Serial 433 MHz 1 W

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0311 · da55cc

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_433_mhz_1_w_current/README.md) · [Board pattern](../../../board_pattern_radio_serial/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_433_mhz_1_w_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10k | 1 → SAMD_~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B51](../../../functional_block_programming_reset_bias/example/example_0164/README.md) |
| R16 | 100k | 1 → D6/LORA_~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B17](../../../functional_block_analog_rail_bias/example/example_1944/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
