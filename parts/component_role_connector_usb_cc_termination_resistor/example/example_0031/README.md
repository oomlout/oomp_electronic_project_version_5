<!-- atlas-category:start -->
# USB-C CC termination resistor · Spark Fun GNSS Timing ZED F9 T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0031 · 4afdf5

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 5.1k | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B1](../../../functional_block_connector_usb/example/example_0247/README.md) |
| R17 | 5.1k | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B1](../../../functional_block_connector_usb/example/example_0247/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
